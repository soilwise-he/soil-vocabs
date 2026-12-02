## WRB RSG plus Qualifiers and Specifiers

The SoilVoc WRB module includes all four editions. The 1998 edition has 30 Reference Soil Groups (RSGs), and the 2006, 2014 and 2022 editions have 32 each. Each edition has its own concepts for RSGs, qualifiers and specifiers. [WRB module](wrb.ttl)

### WRB classification model

SoilVoc uses **six WRB relationships**. Three link a Reference Soil Group to a qualifier listed for it. The other three describe how qualifiers and specifiers combine to form names such as **Endostagnic**. The diagram uses WRB 2014 as the worked example and shows both browsing paths for WRB 2022. [WRB editions](https://wrb.isric.org/documents.html)

Dotted arrows point from a concept to its `skos:broader` parent. Each edition-specific list has two parents, so readers can browse by edition or by type of term. For example, `QualifiersWRB2022` belongs under both `SoilClassificationWRB2022` and `WRBQualifiers`. Solid arrows show the relationships asserted in the 2014 example.

```mermaid
flowchart BT
    SoilClassification["Soil classification"]
    SoilClassificationWRB["Soil classification WRB"]
    SoilClassificationWRB1998["WRB 1998"]
    SoilClassificationWRB2006["WRB 2006"]
    SoilClassificationWRB2014["WRB 2014"]
    SoilClassificationWRB2022["WRB 2022"]
    WRBReferenceSoilGroups["WRB reference soil groups"]
    WRBQualifiers["WRB qualifiers"]
    WRBSpecifiers["WRB specifiers"]
    RSG2014["Reference soil groups 2014"]
    QualifiersWRB2014["Qualifiers 2014"]
    SpecifiersWRB2014["Specifiers 2014"]
    QualifiersWRB2022["Qualifiers 2022"]

    SoilClassificationWRB -.-> SoilClassification
    SoilClassificationWRB1998 -.-> SoilClassificationWRB
    SoilClassificationWRB2006 -.-> SoilClassificationWRB
    SoilClassificationWRB2014 -.-> SoilClassificationWRB
    SoilClassificationWRB2022 -.-> SoilClassificationWRB
    WRBReferenceSoilGroups -.-> SoilClassificationWRB
    WRBQualifiers -.-> SoilClassificationWRB
    WRBSpecifiers -.-> SoilClassificationWRB

    RSG2014 -.-> SoilClassificationWRB2014
    RSG2014 -.-> WRBReferenceSoilGroups
    QualifiersWRB2014 -.-> SoilClassificationWRB2014
    QualifiersWRB2014 -.-> WRBQualifiers
    SpecifiersWRB2014 -.-> SoilClassificationWRB2014
    SpecifiersWRB2014 -.-> WRBSpecifiers
    QualifiersWRB2022 -.->|skos:broader| SoilClassificationWRB2022
    QualifiersWRB2022 -.->|skos:broader| WRBQualifiers

    subgraph example["WRB 2014 worked example"]
        LuvisolsWRB2014["Luvisols"]
        AnthrosolsWRB2014["Anthrosols"]
        StagnicWRB2014["Stagnic"]
        EndostagnicWRB2014["Endostagnic"]
        EndoWRB2014["Endo-"]
        LuvisolsWRB2014 -->|calwrb:hasPrincipalQualifier| StagnicWRB2014
        AnthrosolsWRB2014 -->|calwrb:hasSupplementaryQualifier| StagnicWRB2014
        StagnicWRB2014 -->|eusoilvoc:permitsSpecifier| EndoWRB2014
        EndostagnicWRB2014 -->|eusoilvoc:baseQualifier| StagnicWRB2014
        EndostagnicWRB2014 -->|eusoilvoc:usesSpecifier| EndoWRB2014
    end
    LuvisolsWRB2014 -.-> RSG2014
    AnthrosolsWRB2014 -.-> RSG2014
    StagnicWRB2014 -.-> QualifiersWRB2014
    EndostagnicWRB2014 -.-> QualifiersWRB2014
    EndoWRB2014 -.-> SpecifiersWRB2014
```

The same 2014 qualifier, **Stagnic**, is principal for **Luvisols** and supplementary for **Anthrosols**. It permits the specifier **Endo-**. The resulting subqualifier, **Endostagnic**, links back to both terms.

#### Which qualifiers are listed for an RSG?

`eusoilvoc:hasQualifier` means that the WRB edition lists a qualifier for that group. SoilVoc uses it directly for **1998**, which has one ranked list per group. For **2006**, SoilVoc uses the Caliper principal link for prefix qualifiers and the supplementary link for suffix qualifiers. **2014 and 2022** explicitly distinguish principal and supplementary qualifiers.

```mermaid
flowchart LR
    principal["calwrb:hasPrincipalQualifier"]
    supplementary["calwrb:hasSupplementaryQualifier"]
    listed["eusoilvoc:hasQualifier"]
    principal -->|rdfs:subPropertyOf| listed
    supplementary -->|rdfs:subPropertyOf| listed
```

With RDFS inference, a query for `eusoilvoc:hasQualifier` retrieves the listed qualifiers across all four editions. For example, the principal link from **Luvisols WRB 2014** to **Stagnic WRB 2014** also answers that query.

### 1998

In *Chromi-Calcic Vertisol*, **Chromic** appears before the group name. When **Mazic** also applies, it takes priority over Chromic and the name becomes *Mazi-Calcic Vertisol (Chromic)*. Up to two applicable qualifiers precede the group name, with the highest-priority one closest to it. Additional qualifiers follow in parentheses. [1998 naming rules and worked example](https://www.fao.org/4/w8594e/w8594e0c.htm)

The triple `eusoilvoc:VertisolsWRB1998 eusoilvoc:hasQualifier eusoilvoc:ChromicWRB1998` records that **Chromic** is on the **Vertisols** list. SoilVoc represents all 541 group–qualifier memberships this way. Table 4 supplies the priority order. [1998 priority lists](https://www.fao.org/4/w8594e/w8594e0e.htm)

Chapter 4 also uses **prefix** for elements attached to a qualifier itself. Appendix 2 calls these **specifiers**. SoilVoc keeps the 1998 forms, including **Bathi-** and **Orthi-**, and uses the same three composition relationships as in later editions. For example, **Epicalcic** combines **Epi-** with **Calcic**. The general wording for **Epi-** gives an unclear depth range, so its SoilVoc definition cites the Vertisol example, which explicitly puts the calcic horizon within 50 cm of the surface. [Formative elements](https://wrb.isric.org/files/WRB_1998_FAO_Report_84.pdf#page=85) · [Epicalcic example](https://wrb.isric.org/files/WRB_1998_FAO_Report_84.pdf#page=74) · [Specifier codes](https://wrb.isric.org/files/WRB_1998_FAO_Report_84.pdf#page=104)

All 30 RSG records cite their entries in the key. Five also have standalone definitions drawn from the discussion in Chapter 1. The 180 qualifier records cover 170 names with definition entries, six additional names in Table 4, three further forms in worked examples, and **Orthic** in Appendix 2. [1998 group descriptions](https://wrb.isric.org/files/WRB_1998_FAO_Report_84.pdf#page=12) · [Qualifier inventory](https://www.fao.org/4/w8594e/w8594e0d.htm) · [English Appendix 2](https://www.fao.org/4/w8594e/w8594e0h.htm)

The French translation confirms **Aridic** for Leptosols (printed *Aricic* in the English table), **Hypogypsic** for Gypsisols (printed *Hypogyspic*), four codes beginning with lowercase `l`, and the codes `ptn` for **Endopetric** and `szh` for **Hypersalic**. The affected records cite the corresponding pages. [French Table 4](https://www.fao.org/fileadmin/templates/nr/images/resources/pdf_documents/wsrr84f.pdf#page=89) · [French Appendix 2](https://www.fao.org/fileadmin/templates/nr/images/resources/pdf_documents/wsrr84f.pdf#page=100)

### 2006

The second edition calls its two lists **prefix qualifiers** and **suffix qualifiers**. Prefix qualifiers describe typical features of an RSG or a transition to another RSG and appear before the group name. Suffix qualifiers follow the group name in parentheses. SoilVoc records the prefix column with `calwrb:hasPrincipalQualifier` and the suffix column with `calwrb:hasSupplementaryQualifier`. Each link follows the key for that edition. For example, **Stagnic** is a prefix for **Anthrosols** in 2006 and supplementary for **Anthrosols** in 2014. The manual gives the ordering rules for constructing a full soil name. [2006 naming rules, first update 2007](https://www.fao.org/fileadmin/templates/nr/images/resources/pdf_documents/wrb2007_red.pdf#page=18) · [Anthrosols in 2006](https://www.fao.org/fileadmin/templates/nr/images/resources/pdf_documents/wrb2007_red.pdf#page=64) · [Anthrosols in 2014](https://www.fao.org/4/i3794en/I3794en.pdf#page=96)

A **specifier** modifies a qualifier. For example, **Epihyperdystric** uses **Epi-** with **Hyperdystric**, which itself uses **Hyper-** with **Dystric**. Individual `permitsSpecifier` links record combinations attested in the manual. The entry for **Thapto-** also records the general rule for qualifying a buried layer. [Specifier definitions and examples](https://www.fao.org/fileadmin/templates/nr/images/resources/pdf_documents/wrb2007_red.pdf#page=119) · [Buried-layer rule](https://www.fao.org/fileadmin/templates/nr/images/resources/pdf_documents/wrb2007_red.pdf#page=20)

The key lists **Pisolithic** for Plinthosols. It has its own entry with the key as its source. SoilVoc omits the ambiguous notations for two qualifiers. The codes printed for **Nudiargic** are also assigned to Natric or Endogleyic, and the manual prints `stn` for both **Epistagnic** and **Endostagnic**. [Plinthosols key](https://www.fao.org/fileadmin/templates/nr/images/resources/pdf_documents/wrb2007_red.pdf#page=69) · [Nudiargic](https://www.fao.org/fileadmin/templates/nr/images/resources/pdf_documents/wrb2007_red.pdf#page=115) · [Stagnic forms](https://www.fao.org/fileadmin/templates/nr/images/resources/pdf_documents/wrb2007_red.pdf#page=117) · [Annex 2 codes](https://www.fao.org/fileadmin/templates/nr/images/resources/pdf_documents/wrb2007_red.pdf#page=127)

### 2014

The AGROVOC English definition records for all 32 groups cite the 2014 edition, updated in 2015. The manual spells the group **Nitisols**, while AGROVOC labels its record **Nitosols**.

[Source](https://www.fao.org/4/i3794en/I3794en.pdf)

### 2022

[Source](https://wrb.isric.org/files/WRB_fourth_edition_2022-12-18_errata_correction_2024-09-24.pdf)

The identification key in the 2022 manual (corrected in 2024) assigns RSGs in sequence. For standalone definitions, SoilVoc uses the WRB Working Group’s descriptions of the 32 groups in the fourth edition. [WRB reference soil group descriptions](https://wrb.isric.org/soilgroups/)
