---
layout: project
title: LinkML
description: "An open framework for describing, validating, and sharing data."
active: yes
also_in: /software/
team: [chris-mungall, sierra-moxon, nomi-harris, mark-a-miller, patrick-kalita]
homepage: https://linkml.io/
github: https://github.com/linkml/linkml
docs: https://linkml.io/linkml
logo: https://avatars.githubusercontent.com/u/79337873
funding: Wellcome Trust 313291/Z/24/Z
---

LinkML (Linked Data Modeling Language) is an open framework that simplifies authoring, validating, and sharing data. Much scientific data is stored in formats such as free-text notes and nonstandardized spreadsheets, which makes it hard to integrate, validate, and reuse. LinkML gives researchers an approachable way to describe the structure and meaning of their data, so that it can be standardized at the source.

<figure><img src="/project/linkml/linkml-framework.jpg" width="800" height="431" alt="The four parts of LinkML: a modeling language that defines schemas from classes, slots, and enumerations; schema tools for domain experts, data scientists, and software engineers; optional ontology integration; and tools that validate data and generate other formats such as JSON, Python, and OWL"><figcaption>The LinkML framework. Figure 2 from <a href="https://doi.org/10.1093/gigascience/giaf152">Moxon et al., GigaScience</a>, <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>.</figcaption></figure>

## What it does

- **Describes data of many shapes.** Schemas are typically written in YAML, and range from flat lists to complex, interrelated models with inheritance. Schemas can import and build on each other.
- **Connects data to ontologies.** Parts of a schema can be mapped to ontology terms, and ontologies can supply the allowed values for a field.
- **Validates data** against a schema.
- **Works with existing technologies.** LinkML schemas can be converted to other formats, including JSON Schema, SQL, Python, OWL, and RDF.
- **Serves people with different levels of expertise.** For example, with Schemasheets, schemas can be written in a spreadsheet.

## Who uses it

LinkML is used in fields including biology, biomedicine, chemistry, microbiome research, finance, and electrical engineering. It is also used to develop and maintain the [Biolink Model](/software/biolink-model/). Projects that use it include the [Alliance of Genome Resources](/project/agr/), [NCATS Biomedical Data Translator](/project/ncats-translator/), [Bridge2AI](/project/Bridge2AI/), and the [Monarch Initiative](/project/monarch/). [OntoGPT](/project/ontogpt/) uses LinkML schemas to guide the extraction of structured information from text.

There is a [LinkML group on LinkedIn](https://www.linkedin.com/groups/14303246/).

## Publications

- Cavalleri E, Rastegar Mojarad A, Caufield JH, Reese J, Mungall CJ, Mesiti M. Schema-driven structured information extraction from biomedical literature via large language models. Proceedings of the 35th ACM International Conference on Information and Knowledge Management (CIKM '26). 2026:432-442. http://dx.doi.org/10.1145/3799682.3840835
- Duncan WD, Mungall CJ, Guralnick RP. A pragmatist approach to bridging tables and ontologies through LinkML and punning. J. Biomed. Semantics. 2026. http://dx.doi.org/10.1186/s13326-026-00359-4 PMID: 42337582
- Preprint: Cavalleri E, Perlasca P, Caufield JH, Reese J, Mungall CJ, Mesiti M. SchemaLink: An Intelligent Web Editor for LinkML Schema Curation. arXiv [cs.DB]. 2026. http://dx.doi.org/10.48550/arXiv.2608.12529
- Moxon SAT, Solbrig H, Harris NL, Kalita P, Miller MA, Patil S, Schaper K, Bizon C, Caufield JH, Cuesta SC, Cox C, Dekervel F, Dooley DM, Duncan WD, Fliss T, Gehrke S, Graefe ASL, Hegde H, Ireland AJ, Jacobsen JOB, Krishnamurthy M, Kroll C, Linke D, Ly R, Matentzoglu N, Overton JA, Saunders JL, Unni DR, Vaidya G, Vierdag WAM, Ruebel O, Chute CG, Brush MH, Haendel MA, Mungall CJ. LinkML: An open data modeling framework. Gigascience. 2025. [https://dx.doi.org/10.1093/gigascience/giaf152](https://dx.doi.org/10.1093/gigascience/giaf152)
