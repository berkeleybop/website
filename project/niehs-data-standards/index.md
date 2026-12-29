---
layout: project
title: NIEHS Data Standards
description: "Common standards for describing and integrating environmental health data."
active: yes
team: [sierra-moxon, harry-caufield, chris-mungall]
homepage: 
funding: NIH R24ES036127
github: https://github.com/EHS-Data-Standards
logo: 
travis: 
docs:
---

# Data Standards to Support Integrated Source to Outcome Modeling

Environmental health sciences (EHS) covers many fields that study how chemicals in the environment affect human health, from how chemicals are released and spread, to how people are exposed, to the biological effects and health outcomes that follow. This project develops data standards and terminologies that connect these fields, so that people and computer models can combine data along the whole path from source to outcome and better inform public health decisions.

The project is led by [RTI International](https://www.rti.org/) and funded by the National Institute of Environmental Health Sciences (NIEHS). It has three main parts:

- working with the EHS community to identify what standards are needed
- expanding existing standards and terminologies to better describe exposures and biological processes
- building a workflow that tests how much the improved standards help in predicting health outcomes

## Our role

Our group works with RTI on the data models behind the project:

- [SOMA](https://ehs-data-standards.github.io/soma/) (Schema for Outcomes, Measurements, and Assays) represents measurements and experimental protocols in environmental health research, and links them to the key events that lead to a health outcome. It is built with [LinkML](/project/linkml/) and has been applied first to respiratory health.
- The [LinkML schema for Adverse Outcome Pathways](https://ehs-data-standards.github.io/linkml-aop/) describes the chains of biological events that lead from an exposure to a harmful effect.
- The [Biolink Model](/software/biolink-model/) is used to integrate standards across the different fields.

## Publications

- Ceger P, Taylor Moxon S, Altemeier W, Balmes J, Bell S, Clapp P, Hamilton C, Caufield JH, Harris N, Huber E, Morishita M, Mungall C, Peden D, Rebuli M, Riter K, Hines D. Standards Supporting Integration of Respiratory Outcomes Across the Complexity of Environmental Health Science. 2026. https://doi.org/10.5281/zenodo.24289436
- Hines D, Bian J, Ceger P, Deziel NC, Harris N, He X, Hu H, Cummins MR, Moxon S, Mungall CJ, Niu S, Tao C, Toro S, Burger A, O'Connor MJ, Musen MA, Vasiliou V, Cheung KH, Hamilton CM, Gouripeddi R. Accelerating environmental health sciences through data and metadata standards to support FAIR principles. Sci. Rev. 1(1):23. 2026. http://dx.doi.org/10.1038/s44573-026-00023-z
- Mortensen H, Hench V, Nymark P, Lynn S, Hogberg H, Feshuk M, Thessen A, Hines D, Moxon S, Fecho K, Tucker N, Tropsha A, Balhoff J, Fostel J, Caufield H, Filipovska J, Davis AP, Malinowska J, Kumar V, Martens M, Bledsoe HC, Chappell G, Hall S, Shatz M, Schmitt C. The Environmental Health Language Collaborative (EHLC) Adverse Outcome Pathway (AOP) Standards Workshop Report. F1000Research. 15:323. 2026. https://f1000research.com/articles/15-323
