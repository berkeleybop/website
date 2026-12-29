---
layout: software
title: Mondo Disease Ontology
active: yes
description: "Harmonizes disease definitions from many different sources."
homepage: https://mondo.monarchinitiative.org/
source: https://github.com/monarch-initiative/mondo
logo: mondo-logo-smaller%20.jpeg
travis: 
docs:
twitter: 
funding: NIH U24HG014770
---

The Mondo Disease Ontology (Mondo) aims to harmonize disease definitions across the world.

Numerous sources for disease definitions and data models currently exist, which include HPO, OMIM, SNOMED CT, ICD, PhenoDB, MedDRA, MedGen, ORDO, DO, GARD, etc;
however, these sources partially overlap and sometimes conflict, making it difficult to know definitively how they relate to each other.
This has resulted in a proliferation of mappings between disease entries in different resources; however mappings are problematic: collectively, they are expensive to create and maintain.
Most importantly, the mappings lack completeness, accuracy, and precision; as a result, mapping calls are often inconsistent between resources.
The UMLS provides intermediate concepts through which other resources can be mapped, but these mappings suffer from the same challenges: they are not guaranteed to be one-to-one, especially in areas with evolving disease concepts such as rare disease.

In order to address the lack of a unified disease terminology that provides precise equivalences between disease concepts, we created Mondo, which provides a logic-based structure for unifying multiple disease resources.

Mondo’s development is coordinated with the Human Phenotype Ontology (HPO), which describes the individual phenotypic features that constitute a disease. Like the HPO, Mondo provides a hierarchical structure which can be used for classification or “rolling up” diseases to higher level groupings.
It provides mappings to other disease resources, but in contrast to other mappings between ontologies, we precisely annotate each mapping using strict semantics, so that we know when two disease names or identifiers are equivalent or one-to-one, in contrast to simply being closely related.

For more details, please visit https://github.com/monarch-initiative/mondo.

## Publications

- Vasilevsky N, Gehrke S, Mullen K, ... Haendel M, Mungall C, Toro S. Epilepsy disease classification: a community effort to enhance the Mondo Disease Ontology. Database (Oxford). 2026:baag004. http://dx.doi.org/10.1093/database/baag004 PMID: 41697974
- Vasilevsky NA, Toro S, Matentzoglu N, ... Harris NL, ... Moxon SAT, ... Mungall CJ, Haendel MA. Mondo: Integrating disease terminology across communities. Genetics. 2025 Oct 6;iyaf215. http://dx.doi.org/10.1093/genetics/iyaf215
