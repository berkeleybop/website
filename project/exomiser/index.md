---
layout: project
title: Exomiser
description: "Finds potential disease-causing variants in whole-exome or whole-genome sequencing data."
active: yes
also_in: /software/
team: [justin-reese, harry-caufield, nomi-harris, chris-mungall]
homepage: https://exomiser.monarchinitiative.org/exomiser/
funding: NIH R01HD103805
github: https://github.com/exomiser/Exomiser
logo: https://exomiser.monarchinitiative.org/exomiser/logo.png
travis: 
docs: 
---

# Increasing the Yield and Utility of Pediatric Genomic Medicine with Exomiser

Exomiser is a tool that finds potential disease-causing variants from whole-exome or whole-genome sequencing data. 
Starting from a VCF file and a set of phenotypes encoded using the Human Phenotype Ontology (HPO) it annotates, filters and prioritises likely causative variants.
It does this based on user-defined criteria such as a variant's predicted pathogenicity, frequency of occurrence in a population and
also how closely the given phenotype matches the known phenotype of diseased genes from human and model organism data.

In this collaboration with the Jackson Laboratory, we are extending Exomiser to work better in pediatric genomic medicine.
Rare genetic diseases are collectively a common cause of morbidity in children.
Precision clinical management is often hindered by the difficulties in making an accurate and precise diagnosis, even with new DNA sequencing technologies
that can scan all genes or even all genetic material (the ‘genome’) at once.
We are extending Exomiser to meet current challenges and opportunities in pediatrics by adding algorithms for new genomic technologies, analyzing molecular pathways involved in intellectual disability,
and providing approaches to analyze groups of unsolved cases to identify novel disease genes.

<img src="Exomiser-team-May2022%20-%201%20(1).jpeg" width="40%">

<h2 id="llms">LLMs for rare disease diagnosis</h2>

We constructed [software](https://github.com/monarch-initiative/malco) to evaluate the performance of large language models (LLMs) on differential diagnosis of rare disease compared to existing state of the art software such as Exomiser.

## Publications

- Reese JT, Chimirri L, Bridges Y, Danis D, Caufield JH, Gargano MA, Kroll C, Schmeder A, Liu F, Wissink K, McMurry JA, Graefe AS, Niyonkuru E, Korn DR, Casiraghi E, Valentini G, Jacobsen JO, Haendel M, Smedley D, Mungall CJ, Robinson PN. Systematic benchmarking demonstrates large language models have not reached the diagnostic accuracy of traditional rare-disease decision support tools. Eur. J. Hum. Genet. 2026:1-7. http://dx.doi.org/10.1038/s41431-026-02054-5
- Bridges Y, Souza V de, Cortes KG, Haendel M, Harris NL, Korn DR, Marinakis NM, Matentzoglu N, McLaughlin JA, Mungall CJ, Odell A, Osumi-Sutherland D, Robinson PN, Smedley D, Jacobsen JOB. Towards a standard benchmark for phenotype-driven variant and gene prioritisation algorithms: PhEval - Phenotypic inference Evaluation framework. BMC Bioinformatics. 2025 Mar 22;26(1):87. http://dx.doi.org/10.1186/s12859-025-06105-4 PMID: 40121479
- Preprint: Chimirri L, Caufield JH, Matentzoglu N, ... Mungall CJ, Haendel MA, Reese J, Robinson PN. Consistent performance of GPT-4o in rare disease diagnosis across nine languages and 4967 cases. medRxiv. 2025. http://dx.doi.org/10.1101/2025.02.26.25322769
- Vestito L, Jacobsen JOB, Walker S, Cipriani V, Harris NL, Haendel MA, Mungall CJ, Robinson P, Smedley D. Efficient reinterpretation of rare disease cases using Exomiser. NPJ Genom Med. 2024 Dec 18;9(1):65. http://dx.doi.org/10.1038/s41525-024-00456-2 PMCID: PMC11655964
- Reese JT, Danis D, Caufield JH, Groza T, Casiraghi E, Valentini G, Mungall CJ, Robinson PN. On the limitations of large language models in clinical diagnosis. medRxiv. 2024 Feb 26; http://dx.doi.org/10.1101/2023.07.13.23292613 PMCID: PMC10370243
