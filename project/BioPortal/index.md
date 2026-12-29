---
layout: project
title: BioPortal
description: "The world’s most comprehensive repository of biomedical ontologies."
active: no
team: [harry-caufield, nomi-harris, seth-carbon, chris-mungall]
homepage: https://bioportal.bioontology.org/
funding: NIH U24GM143402
github: https://github.com/ncbo/bioportal_web_ui
logo: bioportal-logo.png
docs: https://www.bioontology.org/wiki/BioPortal_Help
---

BioPortal is the world’s most comprehensive repository of biomedical ontologies. It was launched in 2005 by the National Center for Biomedical Ontology, and as of March 2025 it included 1,549 ontologies (1,182 of them public), with more than 15 million terms and over 100 million mappings between terms in different ontologies.

<figure><img src="/project/BioPortal/bioportal-overview.jpg" width="692" height="272" alt="People contribute ontologies to BioPortal, and other people use BioPortal to search them and to explore connected knowledge"><figcaption>Graphical abstract from <a href="https://doi.org/10.1093/nar/gkaf402">Vendetti et al., Nucleic Acids Research</a>, <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>.</figcaption></figure>

BioPortal is free and open to everyone. On its website, people can:

- browse the ontology library, and search for terms across ontologies
- browse mappings between terms
- see which ontologies are most popular, and get recommendations for the ones most relevant to their needs
- annotate text with ontology terms
- submit an ontology
- request changes to an ontology

Software can also use BioPortal through its API, which handles more than 100 million requests each month.

## Our work on BioPortal

Our group worked with the BioPortal team at Stanford University to improve and extend BioPortal. The additions included:

- **A BioPortal knowledge graph.** [KG-Bioportal](https://github.com/ncbo/kg-bioportal) translates BioPortal ontologies into a common graph format with a single data model, the [Biolink Model](/software/biolink-model/). Selected ontologies can then be merged as needed, to answer questions that require information from more than one source. The graphs can also be combined with other resources built using [KG-Hub](/project/kg-hub/) practices.
- **A simpler way to request ontology changes.** Users fill in a short form describing the change they want, such as a new synonym or a corrected definition. BioPortal turns the form into a GitHub issue for the ontology’s curators, and if they approve it, the edit is made automatically. The requests are expressed in the Knowledge Graph Change Language (KGCL), which was created for this purpose.

This description is adapted from Vendetti et al. (2025), listed below.

## Publications

- Caufield JH, Harris NL, Mungall CJ, Vendetti J, Dorf MV, Skrenchuk A, Musen MA. KG-bioportal: Graph-native access to biomedical ontologies for network and systems biology. Biocomputing 2027. World Scientific Publishing Co.; 2026. p. 809–822. http://dx.doi.org/10.1142/9789819843022_0059
- Vendetti J, Harris NL, Dorf MV, Skrenchuk A, Caufield JH, Gonçalves RS, Graybeal JB, Hegde H, Redmond T, Mungall CJ, Musen MA. BioPortal: an open community resource for sharing, searching, and utilizing biomedical ontologies. Nucleic Acids Res. 2025 July 7;53(W1):W84–W94. http://dx.doi.org/10.1093/nar/gkaf402 PMCID: PMC12230712
- Hegde H, Vendetti J, Goutte-Gattat D, Caufield JH, Graybeal JB, Harris NL, Karam N, Kindermann C, Matentzoglu N, Overton JA, Musen MA, Mungall CJ. A change language for ontologies and knowledge graphs. Database (Oxford). 2025 Jan 22;2025. https://doi.org/10.1093/database/baae133 PMCID: PMC11753292
