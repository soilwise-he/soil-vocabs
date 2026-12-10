# SoilVoc changelog

Important changes to SoilVoc, newest first. Small corrections are left out; the [commit history](https://github.com/soilwise-he/soil-vocabs/commits/main/SoilVoc.ttl) has every change.

## 2026-12-10 — WRB definitions quoted from their sources

SoilVoc now has definitions for 931 WRB qualifiers and subqualifiers, quoted from the WRB manuals. All 126 WRB groups now have a definition, and every WRB definition quotes its source word for word.

- Each edition's chapter of qualifier definitions supplies the texts: 170 for 1998, 217 for 2006, 258 for 2014 and 286 for 2022, e.g. [Abruptic WRB 2022](https://w3id.org/eusoilvoc#AbrupticWRB2022). [Where the qualifier definitions come from](https://github.com/soilwise-he/soil-vocabs/blob/main/ontovocabs/wrb/README.md#where-do-qualifier-definitions-come-from)
- The definitions of the 32 WRB 2022 groups now quote the WRB Working Group's [soil group pages](https://wrb.isric.org/soilgroups/) instead of summarising them, e.g. [Acrisols WRB 2022](https://w3id.org/eusoilvoc#AcrisolsWRB2022).
- [Fluvisols WRB 2014](https://w3id.org/eusoilvoc#FluvisolsWRB2014) and [Nitisols WRB 2014](https://w3id.org/eusoilvoc#NitisolsWRB2014) now have definitions, quoted from Annex 1 of the 2014 manual. The other 30 groups of 2014 keep their AGROVOC definitions.
- The definitions of the 32 WRB 2006 groups now quote the opening paragraph of each group's description in Chapter 4 of the 2007 update, e.g. [Acrisols WRB 2006](https://w3id.org/eusoilvoc#AcrisolsWRB2006).
- All 30 WRB 1998 groups now have definitions, quoted from the opening paragraph of each group's chapter in FAO's [Lecture notes on the major soils of the world](https://www.fao.org/4/y1899e/y1899e00.htm) (2001), e.g. [Acrisols WRB 1998](https://w3id.org/eusoilvoc#AcrisolsWRB1998). Five of them replace definitions written in SoilVoc's own words.
- The definitions of 27 specifiers now quote their manuals instead of SoilVoc's own wording: all ten of 1998 and of 2006, Ano-, Kato- and Panto- of 2014, and these three and Poly- of 2022, e.g. [Thapto- WRB 2006](https://w3id.org/eusoilvoc#ThaptoWRB2006).
- Removed the definitions written in SoilVoc's own words for the other 14 specifiers: Amphi-, Bathy-, Endo-, Epi-, Proto-, Supra- and Thapto- of 2014 and 2022. Their manuals have no single entry to quote.

## 2026-12-04 — FAO and USDA soil horizons

Soil horizons are now kept apart for each system, as soil classifications already are: [soil horizons FAO](https://w3id.org/eusoilvoc#SoilHorizonsFAO) and [soil horizons USDA](https://w3id.org/eusoilvoc#SoilHorizonsUSDA) are new groups under *soil horizons*.

- Added the 10 FAO master horizons and layers (A, B, C, E, H, I, L, O, R and W) from the [INSPIRE FAO horizon master code list](http://inspire.ec.europa.eu/codelist/FAOHorizonMasterValue), with their codes and INSPIRE definitions, e.g. *A horizons FAO* and *R layers FAO*. INSPIRE takes them from the FAO *Guidelines for soil description* (2006).
- The eight horizons that came from AGROVOC in the 15 October expansion originate in USDA NALT. They are now USDA concepts with new URIs: A, B, C and E horizons, organic horizons, diagnostic horizons, spodic horizons and hardpans, e.g. *A horizons* → *A horizons USDA*. The old labels remain alternative labels.
- *Spodic horizons USDA* no longer has AGROVOC's WRB definition, and its AGROVOC link is now a close match.

## 2026-12-04 — Soil Monitoring Law measurement and estimation procedures

SoilVoc now links 36 observable properties to 22 procedures for measuring or estimating soil descriptors under [Annex II, Part B of the EU Soil Monitoring Law](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX%3A32025L2360#page=45).

- Added 21 new procedure concepts and reused the [GloSIS pedotransfer procedure for saturated hydraulic conductivity](https://w3id.org/eusoilvoc#hydraulicConductivityProcedure-KSat_calcul-ptf).
- The procedures include 14 ISO standards, such as [ISO 10390](https://w3id.org/eusoilvoc#ISO10390) for soil pH and [ISO 11277](https://w3id.org/eusoilvoc#ISO11277) for soil texture, as well as methods for estimating [soil erosion rate](https://w3id.org/eusoilvoc#SoilErosionRate).

## 2026-12-03 — Four WRB editions and two FAO–UNESCO soil legends

Soil group URIs and preferred labels in the WRB and FAO modules now identify the classification system and edition. For example, *Acrisols WRB 2022* and *Acrisols FAO 1988* are distinct concepts that both retain *Acrisols* as an alternative label.

- The **World Reference Base for Soil Resources (WRB)** module covers the 1998, 2006 (updated 2007), 2014 (updated 2015) and 2022 (corrected 2024) editions. It lists 30 Reference Soil Groups for 1998 and 32 for each later edition. Each edition records which qualifiers apply to each group and how specifiers modify qualifiers. [WRB classification model](ontovocabs/wrb/README.md)
- The **FAO–UNESCO Soil Map of the World** module covers all 106 soil units across 26 major groups in the 1974 Legend and all 153 units across 28 major groupings in the 1988 Revised Legend. Both editions include the published group and unit codes. In 1974, Lithosols (`I`), Rendzinas (`E`) and Rankers (`U`) are undivided groups that also count as soil units. [1974 legend, pp. 12–13](https://www.fao.org/4/as360e/as360e.pdf#page=19) · [FAO classification module](ontovocabs/fao/fao.ttl)

## 2026-11-20 — Carbon farming (CRCF), MARVIC and MRV4SOC terms

Added 27 concepts from the EU Carbon Removals and Carbon Farming Regulation and 7 terms used by the MARVIC and MRV4SOC projects. SoilVoc now has 1,606 concepts.

- New top concept *Carbon Removals and Carbon Farming Regulation* with 23 concepts under it, e.g. carbon removal, carbon farming, certification body, certificate of compliance, permanent carbon removal unit and reversal. Agricultural soil emissions, biogenic carbon pool and geological storage of CO₂ went into existing branches. Definitions come from [Regulation (EU) 2024/3012](https://eur-lex.europa.eu/eli/reg/2024/3012/oj).
- New concepts for MARVIC and MRV4SOC: cropland, grassland, forest land, wetlands, peatlands, pedoclimatic area and below-ground biomass.
- First links to EuroVoc, the UN Thesaurus, the UNESCO Thesaurus, the STW Thesaurus for Economics, GND and TheSoz, for *peat*, *land use* and *wetlands*.
- Requested in [issue 75](https://github.com/soilwise-he/soil-vocabs/issues/75) and [issue 76](https://github.com/soilwise-he/soil-vocabs/issues/76).

## 2026-11-05 — Soil Monitoring Law terms

Added 108 concepts from the EU Soil Monitoring Law, 69 of them observable properties for its soil descriptors and indicators. SoilVoc now has 1,572 concepts.

- New terms from [Directive (EU) 2025/2360](https://eur-lex.europa.eu/eli/dir/2025/2360/oj), e.g. contaminant, contaminated site, potentially contaminated site, de-sealing, net sealing, managed soils, natural land and public concerned.
- New observable properties, e.g. soil arsenic concentration, soil cadmium concentration, mean annual soil sealing area and mean annual net sealing share of Member State area.
- 6 November: soil properties, soil processes, soil functions, soil threats and six more "soil …" top concepts moved under *soil*, leaving 8 top concepts instead of 18.
- 6 November: three URIs now match their labels: SOCLoss → SoilOrganicCarbonLoss, SoilNLoss → SoilNitrogenLoss, SoilPLoss → SoilPhosphorusLoss.

## 2026-11-04 — Soil Health BENCHMARKS links and consistent spelling

SoilVoc now links to the Soil Health BENCHMARKS glossary, and its labels consistently use British spelling.

- 18 exact matches and 1 close match to the [Soil Health BENCHMARKS glossary](https://soilhealthbenchmarks.eu/glossary/).
- Corrected the misspellings *diametre* and *evapouration* (5 concepts) and changed 5 US spellings to British, e.g. soil mineralization → soil mineralisation and disking → discing. These 10 concepts have new URIs; the US spellings stay as alternative labels.
- Merged the duplicate *soil salinization* into *soil salinisation*.

## 2026-10-15 — Soil classification and soil types from AGROVOC, USDA NALT and FAO

The largest expansion so far: 417 new concepts selected from AGROVOC, USDA NALT and the FAO-UNESCO soil classification. SoilVoc grew from 1,048 to 1,464 concepts.

- Soil classification: the 32 WRB reference soil groups, the 26 FAO-UNESCO (1974) major soil groups and the 12 USDA soil orders, kept apart for each system even where names are the same.
- Soil types by parent material, landform, ecosystem, climate, land use and chemistry (e.g. granite soils, dune soils, forest soils, arid soils, paddy soils, acid sulphate soils), plus soil horizons, tillage and drainage practices, erosion types, clay minerals and soil pollutants.
- Alternative labels went from 172 to 426 and definitions from 782 to 999.
- Links to other vocabularies went from 1,424 to 2,372, mainly to AGROVOC and USDA NALT. On 26 October, 134 more close matches followed, mostly to the INRAE Thesaurus and GEMET.
- Renamed, with new URIs: peat decompostion → peat decomposition, salinisation → soil salinisation, soil contaminants → soil pollutants. Removed: microorganisms.

## 2026-09-21 — Soil physics definitions and more observable properties

Added about 330 definitions and marked 135 more GloSIS soil properties as observable properties.

- Definitions went from 452 to 782. Most of the new ones (300) come from the textbook *Principles of Soil Physics* (Lal and Shukla, 2004); the rest come from the Soil Property and Process Ontology and GloSIS.
- Observable properties went from 57 to 192.

## 2026-03-24 — Persistent W3ID identifiers

SoilVoc concepts moved to the persistent namespace `https://w3id.org/eusoilvoc#`. This version, with 1,048 concepts, was published as release v0.1.0 on 23 April 2026.

- Concept URIs changed from `https://soilwise-he.github.io/soil-health#…` (briefly `https://soilwise-he.github.io/soil-vocabs#…` from 10 March) to `https://w3id.org/eusoilvoc#…`. Local names stayed the same, e.g. `…#Soil`.
- Concepts shared with the Soil Health Knowledge Graph now link to it: 121 exact and 10 close matches.
- Removed 13 concepts: electric conductivity, rooting depth, soil nitrogen contents, soil organic carbon contents, soil phosphorus contents, soil textural classes, stone contents, water runoff, acidifiers, soil anion contents, soil cation contents, derived soil properties and observable soil properties.
- 26 March: soil nutrients moved under soil chemical properties.
- 14 April: definitions are stored with `rdf:value` instead of `schema:text`.

## 2026-03-05 — Observable properties and procedures

Soil properties and the procedures that measure them are now typed with the SOSA ontology, so data users can tell what is observed from how it is measured.

- 57 GloSIS soil properties are typed `sosa:ObservableProperty` and 249 GloSIS procedures are typed `sosa:Procedure`.

## 2026-01-25 — Links to AGROVOC, INRAE, ISO 11074 and GEMET

SoilVoc concepts were linked to matching concepts in four widely used vocabularies.

- 298 exact matches: AGROVOC 120, INRAE Thesaurus 96, GEMET 66, ISO 11074 16.
- 23 close matches: AGROVOC 17, INRAE Thesaurus 6.

## 2026-01-22 — One soil-focused hierarchy

Between December 2025 and January 2026, SoilVoc was reorganised into a single hierarchy centred on soil. Concepts from the Soil Health Knowledge Graph were added, general terms removed, duplicates merged and labels harmonised. SoilVoc then had 1,061 concepts.

- Top concepts went from 81 to 18, e.g. soil, soil properties, soil processes, soil functions, soil threats, soil health, ecosystem services and land cover.
- 72 new concepts, many from the Soil Health Knowledge Graph, e.g. provisioning, regulating and cultural services, habitat provision capacity, nutrient buffering capacity and soil biodiversity loss.
- 78 concepts removed: duplicates, the upper-level classes of the Soil Property and Process Ontology (e.g. property, process, substance), and general physics and weather terms (e.g. air density, atmospheric pressure, shearing stress, water boiling point, wind velocity).
- 124 concepts renamed with new URIs, mostly to plural labels, e.g. earthworm → earthworms, coarse fragment → coarse fragments.
- 329 concepts moved in the hierarchy, and 181 alternative labels added.
- Definitions can have several sources, each cited. 57 soil properties link to the procedures that measure them (`sosa:hasProcedure`).

## 2025-11-27 — GloSIS soil properties and procedures

Added 475 concepts, 432 of them from GloSIS (Global Soil Information System), including 249 measurement procedures. SoilVoc grew from 592 to 1,067 concepts.

- GloSIS concepts by module: procedures 249, layer and horizon 67, code lists 52, site and plot 39, common 19, surface 5, profile 1.
- The first 441 definitions, all from GloSIS.
- Labels switched to British spelling, e.g. soil color → soil colour, fertilizer use → fertiliser use.

## 2025-10-23 — First version

The first SoilVoc, with 592 concepts from the Soil Property and Process Ontology (SPP).
