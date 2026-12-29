---
layout: default
title: Introduction
homepage: true
---

The Berkeley Bioinformatics Open-source Projects (BBOP) group, located at the Lawrence Berkeley National Laboratory, is a team of scientific researchers and software engineers dedicated to developing and applying computational technologies to problems in biology and biomedicine.
The group's principal investigator is [Chris Mungall](/people/chris-mungall/).
Members of the group contribute to a number of large collaborative projects, including the [Gene Ontology](/project/gene-ontology), [Monarch Initiative](/project/monarch/), [NCATS Biomedical Data Translator](/project/ncats-translator), and [Alliance of Genome Resources](/project/agr).
We also work on several projects funded by the U.S. Department of Energy: [DOE BRIDGE](/project/doe-bridge), [BERIL](/project/BERIL), [LAMBDA](/project/lambda), and [OPAL](/project/opal).

Our group focuses on interoperable data, open science, applications of AI/ML approaches to scientific discovery,
and the development, use, and integration of ontologies into biological data analysis.
Chris Mungall and his team have led or co-led the development of widely used ontologies and standards, including [LinkML](/project/linkml/), [Mondo](/ontology/mondo/), [Uberon](/ontology/uberon/), and the [Biolink Model](/software/biolink-model/).
Much of our current work combines large language models and agentic AI with ontologies and other structured knowledge, and tests these methods against established tools.
We invite you to learn more about our [projects](/project/), [people](/people/), and [practices](/best_practice).

<figure class="group"><a href="/people/"><picture><source media="(max-width: 46rem)" srcset="/images/bbop-group-tall.jpg" width="957" height="1716"><img src="/images/bbop-group-wide.jpg" width="2406" height="681" alt="Chris Mungall, Nomi Harris, Harry Caufield, Justin Reese, Sierra Moxon, Mark Miller, Sujay Patil, Seth Carbon, Patrick Kalita, and Marcin Joachimiak"></picture></a><figcaption>The BBOP group</figcaption></figure>

<div class="columns">
<section>
<h2>Current projects</h2>
<ul class="boxes">
{%- assign projects = site.pages | where: "layout", "project" | sort_natural: "title" -%}
{%- for p in projects -%}{%- if p.active and p.home != false and p.url contains "/project/" and p.title != "TITLE" -%}
<li><a href="{{ p.url }}">{{ p.title }}</a><span>{{ p.description }}</span></li>
{%- endif -%}{%- endfor -%}
</ul>
<p><a class="more" href="/project/">See all projects</a></p>
</section>
<section>
<h2>Recent papers</h2>
{% capture pubs %}{% include_relative publications_selected.md %}{% endcapture -%}
{%- include recent_papers.html count=6 -%}
<h2>Highly cited papers</h2>
<ul class="plain papers">
{%- for p in site.data.highly_cited -%}
<li><a href="{{ p.link }}">{{ p.title }}</a> <span class="muted">{{ p.source }}</span></li>
{%- endfor -%}
</ul>
<p><a class="more" href="/publications_selected">See more publications</a></p>
</section>
</div>
