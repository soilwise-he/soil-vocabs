"""Cache external mapping-target descriptions for display, never for SoilVoc enrichment.

Close-match targets keep their original labels and definitions. Other SKOS mapping
targets, such as exact matches, keep only their original labels, when the source has one.
The written cache holds the English subset the viewer shows.
"""

import argparse
from collections import defaultdict
from datetime import datetime, timezone
from hashlib import sha256
from html import unescape
from html.parser import HTMLParser
import json
import logging
import os
from pathlib import Path
import re
from tempfile import NamedTemporaryFile
import time
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

from rdflib import Graph, Literal, URIRef
from rdflib.namespace import DCTERMS, RDF, RDFS, SKOS

ROOT = Path(__file__).resolve().parents[2]
ISO_PREFIX = "https://data.geoscience.earth/ncl/ISO11074v2025/"
GEMET_SOURCE = URIRef("http://www.eionet.europa.eu/gemet/2004/06/gemet-schema.rdf#source")
TEXT_PREDICATES = (RDF.value, URIRef("https://schema.org/text"), URIRef("http://schema.org/text"))
MAPPING_PREDICATES = (SKOS.exactMatch, SKOS.closeMatch, SKOS.broadMatch, SKOS.narrowMatch, SKOS.relatedMatch)
# The first seven match DEFINITION_SOURCES in soil_vocabs.ipynb. INSPIRE code lists are
# preview-only: the notebook imports no definitions from them. Other mappings remain RDF links.
SOURCES = {
    "agrovoc": {"prefix": "http://aims.fao.org/aos/agrovoc/", "endpoint": "https://agrovoc.fao.org/sparql"},
    "nalt": {"prefix": "https://lod.nal.usda.gov/nalt/", "endpoint": "https://lod.nal.usda.gov/rest/v1/nalt/data"},
    "inrae": {"prefix": "http://opendata.inrae.fr/thesaurusINRAE/", "endpoint": "https://consultation.vocabulaires-ouverts.inrae.fr/rest/v1/thesaurus-inrae/data"},
    "iso11074": {"prefix": ISO_PREFIX},
    "gemet": {"prefix": "http://www.eionet.europa.eu/gemet/concept/", "endpoint": "https://sparql.agroportal.eu/sparql"},
    "shkg": {"prefix": "https://soilwise-he.github.io/soil-health#", "path": "ontovocabs/shkg/soil_health_KG.ttl"},
    "benchmarks": {
        "prefix": "https://soilhealthbenchmarks.eu/glossary/",
        "path": "ontovocabs/shb/soil_health_benchmarks.ttl",
        "definition_predicates": (
            SKOS.definition, URIRef("https://soilwise-he.github.io/soil-health#policyDefinition"),
            URIRef("https://soilwise-he.github.io/soil-health#scientificDefinition"),
        ),
    },
    # Each INSPIRE registry item URI serves its own SKOS record as RDF/XML.
    "inspire": {"prefix": "http://inspire.ec.europa.eu/codelist/"},
}


# Keep the ISO wording rules aligned with the definition importer in soil_vocabs.ipynb.
_ISO_TAG = (r"</?(?:a|abbr|b|blockquote|br|div|em|i|li|ol|p|span|strong|sub|sup|table|td|th|tr|ul|script|style)"
        r"(?=\s*(?:/?>|[\w:-]+\s*=))")
_ISO_MARKUP = re.compile(_ISO_TAG, re.IGNORECASE)
_ISO_BOUNDARIES = frozenset("blockquote br div li ol p table td th tr ul".split())
_ISO_ENTITY = re.compile(r"&(?:#[0-9]+|#[xX][0-9a-fA-F]+|[A-Za-z][A-Za-z0-9]+);")
_ISO_DELIMITERS = re.compile(rf"{_ISO_TAG}|{_ISO_ENTITY.pattern}|[<&]", re.IGNORECASE)
_ISO_ESCAPES = {"<": "&lt;", "&": "&amp;"}


class _ISOReferenceText(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts = []
        self.hidden = None

    def handle_starttag(self, tag, attrs):
        if not self.hidden and tag in {"script", "style"}:
            self.hidden = tag
        elif not self.hidden and tag in _ISO_BOUNDARIES:
            self.parts.append(" ")

    def handle_endtag(self, tag):
        if tag == self.hidden:
            self.hidden = None
        elif not self.hidden and tag in _ISO_BOUNDARIES:
            self.parts.append(" ")

    def handle_data(self, data):
        if not self.hidden:
            self.parts.append(data)


def iso_definition_text(text):
    """Keep inline wording, term numbers and scientific comparisons; discard formatting."""
    if not _ISO_MARKUP.search(text):
        # An entity alone does not make a literal containing '<' or '>' an HTML fragment.
        return _ISO_ENTITY.sub(lambda m: unescape(m[0]).replace("\xa0", " "), text) if "&" in text else text
    parser = _ISOReferenceText()
    # In a mixed fragment HTMLParser would otherwise read "x<y and z>w" as a tag.
    parser.feed(_ISO_DELIMITERS.sub(lambda m: _ISO_ESCAPES.get(m[0], m[0]), text))
    parser.close()
    return " ".join("".join(parser.parts).split())


def request(url, params=None, *, post=False, accept="text/turtle"):
    encoded = urlencode(params or {})
    req = Request(
        url + ("?" + encoded if encoded and not post else ""),
        data=encoded.encode() if post else None,
        headers={"Accept": accept, "User-Agent": "SoilVoc-close-match-preview/1.0"},
    )
    for attempt in range(3):
        try:
            with urlopen(req, timeout=30) as response:
                return response.read()
        except (HTTPError, URLError, TimeoutError) as exc:
            transient = not isinstance(exc, HTTPError) or exc.code in (408, 429) or exc.code >= 500
            if not transient or attempt == 2:
                raise
            time.sleep(2 ** (attempt + 1))


def literal(value):
    return {"text": str(value), "language": value.language or ""}


def citation(value):
    if isinstance(value, URIRef):
        return {"uri": str(value)}
    if isinstance(value, Literal):
        return literal(value)
    raise ValueError("Structured citation needs review; refusing to discard it")


def unique(values):
    return [json.loads(key) for key in sorted({json.dumps(value, ensure_ascii=False, sort_keys=True) for value in values})]


def original_labels(graph, uri):
    if not any(graph.triples((uri, None, None))):
        raise ValueError(f"Source record missing: {uri}")
    for predicate in (SKOS.prefLabel, RDFS.label):
        labels = unique(literal(value) for value in graph.objects(uri, predicate) if isinstance(value, Literal))
        if labels:
            return labels
    raise ValueError(f"No original preferred label found: {uri}")


def extract_record(graph, uri, source, provenance):
    labels = original_labels(graph, uri)
    definitions = []
    predicates = SOURCES.get(source, {}).get("definition_predicates", (SKOS.definition,))
    for node in {node for predicate in predicates for node in graph.objects(uri, predicate)}:
        citations = {uri}
        if isinstance(node, Literal):
            texts = [node]
        else:
            texts = [value for predicate in TEXT_PREDICATES for value in graph.objects(node, predicate)]
            citations.update(graph.objects(node, DCTERMS.source))
            if not texts:
                raise ValueError(f"Unresolved definition node for {uri}: {node}")
        if source == "gemet":
            citations.update(graph.objects(uri, GEMET_SOURCE))
        for value in texts:
            if isinstance(value, Literal):
                entry = literal(value)
                if source == "iso11074":
                    entry["text"] = iso_definition_text(entry["text"])
                if entry["text"].strip():
                    definitions.append({**entry, "sources": unique(citation(c) for c in citations)})
    return {"source": source, "prefLabels": labels, "definitions": unique(definitions), "provenance": provenance}


def extract_labels(graph, uri, source, provenance):
    """Label-only record for exact and other mapping targets; their definitions are not shown."""
    return {"source": source, "prefLabels": original_labels(graph, uri), "provenance": provenance}


def keep(records, uri, build, skipped):
    """Close-match records must resolve. Label lookups note a missing record and continue."""
    try:
        records[str(uri)] = build()
    except (ValueError, HTTPError) as exc:
        if skipped is None or (isinstance(exc, HTTPError) and exc.code not in (404, 410)):
            raise
        skipped.append((str(uri), f"HTTP {exc.code}" if isinstance(exc, HTTPError) else str(exc).split(":")[0]))


def inspire_graph(payload):
    """Parse an INSPIRE registry RDF/XML record.

    Its dct:created and dct:issued values are not valid xsd:date literals. RDFLib keeps
    them as text but logs a traceback for each, so the rdflib.term logger is muted while
    an INSPIRE record is parsed.
    """
    logger = logging.getLogger("rdflib.term")
    previous = logger.disabled
    logger.disabled = True
    try:
        return Graph().parse(data=payload, format="xml")
    finally:
        logger.disabled = previous


def gemet_graph(endpoint):
    prefix = "http://data.bioontology.org/ontologies/GEMET/submissions/"
    query = f"""
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>
SELECT ?graph ?version WHERE {{
  GRAPH ?graph {{ <http://www.eionet.europa.eu/gemet/gemetThesaurus>
    <http://www.w3.org/2000/01/rdf-schema#label> ?version . }}
  FILTER(STRSTARTS(STR(?graph), {Literal(prefix).n3()}))
  BIND(xsd:integer(STRAFTER(STR(?graph), {Literal(prefix).n3()})) AS ?submission)
  FILTER(BOUND(?submission))
}} ORDER BY DESC(?submission) LIMIT 1
"""
    result = json.loads(request(endpoint, {"query": query, "format": "application/sparql-results+json"},
                                post=True, accept="application/sparql-results+json"))["results"]["bindings"]
    if len(result) != 1:
        raise ValueError("No GEMET submission found")
    uri = result[0]["graph"]["value"]
    if not uri.startswith(prefix) or not uri[len(prefix):].isdigit():
        raise ValueError("Unexpected GEMET submission graph")
    return uri, result[0]["version"]["value"]


def fetch_batch(source, targets, *, extract=extract_record, skipped=None):
    config = SOURCES[source]
    provenance = {"endpoint": config["endpoint"]}
    selected_graph = None
    if source == "gemet":
        selected_graph, version = gemet_graph(config["endpoint"])
        provenance.update(graph=selected_graph, version=version)
    records = {}
    for start in range(0, len(targets), 50):
        batch = targets[start:start + 50]
        values = " ".join(uri.n3() for uri in batch)
        predicates = " ".join(p.n3() for p in (*TEXT_PREDICATES, DCTERMS.source))
        body = f"""
  ?concept a skos:Concept .
  OPTIONAL {{ ?concept skos:prefLabel ?label . }}
  OPTIONAL {{ ?concept {GEMET_SOURCE.n3()} ?source . }}
  OPTIONAL {{ ?concept skos:definition ?definition .
    OPTIONAL {{ VALUES ?predicate {{ {predicates} }} ?definition ?predicate ?value . }}
  }}
"""
        if selected_graph:
            body = f"GRAPH {URIRef(selected_graph).n3()} {{ {body} }}"
        query = f"""
PREFIX skos: <http://www.w3.org/2004/02/skos/core#>
CONSTRUCT {{
  ?concept a skos:Concept ; skos:prefLabel ?label ; skos:definition ?definition ; {GEMET_SOURCE.n3()} ?source .
  ?definition ?predicate ?value .
}} WHERE {{ VALUES ?concept {{ {values} }} {body} }}
"""
        payload = request(config["endpoint"], {"query": query, "format": "text/turtle"}, post=source == "gemet")
        graph = Graph().parse(data=payload, format="turtle")
        for uri in batch:
            keep(records, uri, lambda uri=uri: extract(graph, uri, source, provenance), skipped)
    return records


def fetch_source(source, targets, *, extract=extract_record, skipped=None):
    """Fetch records for one source. With `skipped`, missing records are noted instead of failing."""
    if source in ("agrovoc", "gemet"):
        return fetch_batch(source, targets, extract=extract, skipped=skipped)
    config = SOURCES[source]
    local_graph = None
    if "path" in config:
        payload = (ROOT / config["path"]).read_bytes()
        local_graph = Graph().parse(data=payload, format="turtle")
        provenance = {"file": config["path"], "sha256": sha256(payload).hexdigest()}

    def build(uri):
        if local_graph is not None:
            return extract(local_graph, uri, source, provenance)
        if source == "inspire":
            graph = inspire_graph(request(str(uri), accept="application/rdf+xml"))
            return extract(graph, uri, source, {"endpoint": str(uri)})
        url = str(uri) if source == "iso11074" else config["endpoint"]
        params = {"_format": "ttl", "status": "valid"} if source == "iso11074" else {"uri": str(uri), "format": "text/turtle"}
        graph = Graph().parse(data=request(url, params), format="turtle")
        return extract(graph, uri, source, {"endpoint": url})

    records = {}
    for index, uri in enumerate(targets, 1):
        keep(records, uri, lambda uri=uri: build(uri), skipped)
        if index % 25 == 0:
            print(f"{source}: {index}/{len(targets)}", flush=True)
        if local_graph is None:
            time.sleep(0.15)
    return records


def fetch_labels(source, targets):
    """Best-effort labels for exact and other mapping targets; the viewer shows the URI otherwise."""
    skipped = []
    return fetch_source(source, targets, extract=extract_labels, skipped=skipped), skipped


def source_for(uri):
    return next((name for name, config in SOURCES.items() if str(uri).startswith(config["prefix"])), None)


def mapping_targets(graph, predicates=MAPPING_PREDICATES):
    return sorted({target for predicate in predicates for concept, target in graph.subject_objects(predicate)
                   if isinstance(target, URIRef) and (concept, RDF.type, SKOS.Concept) in graph}, key=str)


def close_match_targets(graph):
    return mapping_targets(graph, (SKOS.closeMatch,))


def preferred(values, any_language=True):
    """English first, then untagged text; only labels may fall back to their original language."""
    for accept in (lambda tag: tag == "en", lambda tag: tag.split("-")[0] == "en", lambda tag: not tag):
        chosen = [value for value in values if accept(value["language"].lower())]
        if chosen:
            return chosen
    return values if any_language else []


def display_record(record):
    """The cache keeps what the English viewer shows: no definitions in other languages."""
    trimmed = {**record, "prefLabels": preferred(record["prefLabels"])}
    if "definitions" in record:
        trimmed["definitions"] = preferred(record["definitions"], any_language=False)
    return trimmed


def generate(input_path, output_path):
    # Never allow the add-on writer to replace a vocabulary/source file.
    if output_path.suffix.lower() != ".json" or output_path.resolve() == input_path.resolve():
        raise ValueError("Output must be a separate .json file")
    payload = input_path.read_bytes()
    graph = Graph().parse(data=payload, format="turtle")
    close = set(close_match_targets(graph))
    batches, label_batches, skipped = defaultdict(list), defaultdict(list), defaultdict(list)
    for uri in mapping_targets(graph):
        source = source_for(uri)
        if source is None:
            skipped["unsupported"].append((str(uri), "No configured source"))
        elif uri in close:
            batches[source].append(uri)
        else:
            label_batches[source].append(uri)
    records = {}
    for source, uris in batches.items():
        records.update(fetch_source(source, uris))
        print(f"{source}: cached {len(uris)} original close-match records", flush=True)
    for source, uris in label_batches.items():
        found, missing = fetch_labels(source, uris)
        records.update(found)
        skipped[source].extend(missing)
        print(f"{source}: cached labels for {len(found)} of {len(uris)} other mapping targets", flush=True)
    for source, entries in sorted(skipped.items()):
        reasons = defaultdict(list)
        for uri, reason in entries:
            reasons[reason].append(uri)
        for reason, uris in sorted(reasons.items()):
            print(f"Shown as URIs: {source}, {reason}: {len(uris)} (e.g. {', '.join(uris[:3])})", flush=True)
    document = {
        "schemaVersion": 1,
        "retrievedAt": datetime.now(timezone.utc).isoformat(),
        "vocabularySha256": sha256(payload).hexdigest(),
        "records": {uri: display_record(record) for uri, record in sorted(records.items())},
    }
    temporary = None
    try:
        with NamedTemporaryFile(mode="w", encoding="utf-8", dir=output_path.parent, delete=False) as handle:
            temporary = Path(handle.name)
            json.dump(document, handle, ensure_ascii=False, indent=2)
            handle.write("\n")
        os.replace(temporary, output_path)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)
    print(f"Wrote {len(records)} external previews to {output_path}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=ROOT / "viewer/data/SoilVoc.ttl")
    parser.add_argument("--output", type=Path, default=ROOT / "viewer/data/close-matches.json")
    args = parser.parse_args()
    generate(args.input, args.output)
