<!--
  X Article for the Cofferdam account, from the blog post cofferdam.xyz/blog/cobra (cofferdam-pages,
  content/blog/cobra.mdx; a draft, not yet published). Not yet on X; it goes out after the post is live
  (workspace decision 0094).
  Cover: 00-cover.png (render.py; 3000x1200, X's 5:2), the blog post's cover.webp; 00-cover-pt-br.png is the Portuguese post's cover on the site only.
  publish.py turns this file and launch-post.md into paste.html, a page to copy from for X's editor.

  House rule (the founder, 2026-11-22): purely technical and informational. It explains the pattern, not our
  deployment: no costs, hostnames, resource names, limits, dates, incidents or status of our own stack.

  Differences from the blog post, because X's editor has no table: the files table and the search-layer table are lists. Otherwise the text is the
  post's: change both together. "In short" is the post's `summary` frontmatter, word for word.
-->

# COBRA: Brazil's jobs and skills in Brazilian Portuguese, open

## In short

- To match people to work, software needs to know which job or skill a phrase means, and the lists that exist in Portuguese either follow Portugal's usage or lag behind today's job titles.
- COBRA gives the occupations and skills of ESCO, the European classification, names in Brazilian Portuguese: nearly all of its 3,039 occupations and 13,939 skills, plus the other titles job ads and CVs use.
- The names were written by an AI model from the classification's own text and kept only where automatic checks and a second AI model agree, plus titles that current Brazilian job ads use; people on our team read a sample of them.
- Used to search current Brazilian job-ad titles, COBRA's names find the right group of jobs more often than the classification's own names alone, mostly because they already hold many of those titles word for word.
- It is free to use under CC BY 4.0, and the rest of the article explains how it was built and how to use it.

Brazilians describe their work in words most classifications do not list. "Encanador" is a plumber everywhere in Brazil, but ESCO, the European classification of occupations and skills, says "canalizador", as Portugal does. A model trained on ESCO's Portuguese meets Brazilian job ads and CVs speaking a different language.

[COBRA](https://github.com/cofferdamxyz/cobra), Cofferdam Occupations Brazil, closes that gap. It keeps every concept of [ESCO](https://esco.ec.europa.eu/) (its URI, its ISCO-08 group, its relations between occupations and skills) and adds names in Brazilian Portuguese, written by Cofferdam. Version 0.3.0 is open under CC BY 4.0, on [GitHub](https://github.com/cofferdamxyz/cobra) and on [Hugging Face](https://huggingface.co/datasets/cofferdamxyz/cobra).

The design rule: ESCO's concepts, Brazil's words, and every label earned.

## Why not Brazil's own classification

Brazil has a national classification of occupations, CBO 2002, kept by the Ministry of Labour and Employment, and we measured it carefully before deciding against building on it directly:

- **Its codes are its own.** CBO 2002 follows the major groups of ISCO-88, the international standard's previous version, with unit groups of its own: when we placed its occupations in today's ISCO-08, only 56% kept the same major group, and most of its families spread over more than one unit group.
- **It lags the job market.** Of about twenty current tech job titles we looked for, it had two. Data engineers, machine-learning engineers, DevOps and product managers were not there.
- **It is not ESCO.** ESCO is open, multilingual, and tied to ISCO-08 and other countries' classifications. A Brazilian layer that keeps its concepts plugs into whatever is built on them.

So COBRA uses CBO only as a reference: to see which jobs Brazil names and to measure how well COBRA's names land. It carries a CBO 2002 code as a cross-reference column for 2,571 of the 3,039 occupations, and no CBO title, synonym or description.

## What is in it

- **occupations_ptBR.csv** (3,039 rows): ESCO's occupation columns, plus the Brazilian preferred label, alternatives, the label's source and the CBO 2002 code
- **skills_ptBR.csv** (13,939 rows): ESCO's skill columns, plus the Brazilian columns
- **labels_ptBR.csv** (45,057 rows): one Brazilian label per row, with its role, its source and who decided it
- **skillGroups_ptBR.csv** (640 rows): ESCO's skill groups with Brazilian names
- **Relations and ISCO-08 groups:** ESCO's relations as they are; ISCO-08 groups with IBGE's Brazilian names

2,920 occupations and 13,666 skills have a Brazilian preferred label. The rest keep ESCO's European Portuguese label, marked as such, never a guessed one.

## How the labels were made

1. **Generated from the classification's own text.** An open model (Gemma 4 26B-A4B) read each concept's ESCO text in three languages, its description, its ISCO-08 group and its neighbours, plus, for occupations, IBGE's Brazilian name of the unit group. It wrote a preferred label, the feminine form and alternatives. It never saw a CBO title or a job ad.
2. **Checked by rule.** A label is held when it is another concept's label anywhere in ESCO, when two concepts claim it, when it is a group title, when it joins two labels in one, or when an embedding model finds it nearer another concept than its own, against bars set by ESCO's own labels.
3. **Reviewed by a second model.** Occupation labels that pass the checks are reviewed by GPT Astra 6.3; skill labels by an open model (Qwen3 32B), with GPT Astra 6.3 deciding where they disagree. A label is kept only when the checks and the review agree, and every row says how it was decided.
4. **A formal register, with the market's words beside it.** Preferred labels use the words Brazilian Portuguese writes as its own. Where the market says it in English, a formal title leads and the market term stays as an alternative: "Instalador de sistemas de chuveiros automáticos de incêndio", with "Instalador de sprinklers" beside it.
5. **The titles ads and CVs use.** A second pass asked for the other ways ads and CVs name each occupation: "Auxiliar de ...", "Encarregado de ...", short forms. 8,560 of them passed the same checks and reviews.
6. **Titles from the market.** Titles that current Brazilian job ads use, seen in at least three postings, became alternative labels where three model families named the same occupation, the checks passed and a strict review kept them: 59 titles. Only the title goes in, never an ad's text, employer, place or link.

No label is edited by hand. A correction goes through the same process and ships in the next version.

## How good it is

People on our team read a stratified sample of 400 labels from the working version, under a strict formal register: 8.1% of the Brazilian labels were wrong (95% interval 5.7% to 11.3%), against 40% of the European Portuguese fallbacks. Skill alternatives were wrong most often, about one in five; the other kinds of label between 4% and 7%. A second read of the same rows by an AI model (Claude Fable 5.2) found 4.4% wrong under common Brazilian usage.

The team then read 300 of the labels added later. Skill-group names and second attempts at skills fared best; the market titles fared worst, with 28 of 60 wrong. Every label the team found wrong or unsure was corrected to the formal label it gave, or removed, and the market titles were cleaned by rule and given a strict formal review, which kept 59 of 263.

We also measured COBRA where it matters, as a search layer. Its occupation labels were added to the index of our retriever, beside ESCO's, and tested on 395 current Brazilian job-ad titles. The titles were found by searching current Brazilian job postings, through [Firecrawl](https://www.firecrawl.dev/)'s job search, with COBRA's labels and with the ads' own most frequent titles, the same way as the market titles but never one of them, so their wording is the employers'; three model families chose the occupation each one names. The right ISCO-08 unit group came first for:

- **ESCO's labels alone:** 58.7%
- **With COBRA's labels:** **65.1%** (+6.3 points, 95% interval +1.5 to +11.1)
- **With CBO's own titles, added the same way:** 62.3%

Read that table with care: much of COBRA's gain is holding the test's own words. 121 of the 395 titles are COBRA labels word for word, partly by construction, since the search phrases came from COBRA's labels; 111 are CBO titles and 85 ESCO labels. On the 274 titles that are not COBRA labels, COBRA's labels reach 54.4% against 52.6% with ESCO's alone and 53.6% with CBO's titles: +1.8 points (-4.0 to +7.7), no significant gain. CBO's titles show the same pattern: 72.3% on the 148 test titles that are a CBO title, and 56.3% on the rest, below ESCO alone (62.8%). A label set helps most where it holds the words people use, which is what COBRA's market titles and alternatives are for; how far it reaches beyond the words it holds is not yet measured. The model that reads the options afterwards, System One, moves within noise (50.1% to 51.9% right): there its caution, not its vocabulary, is the limit. [Its own post](/blog/system-one) covers that model and the competition it was built for.

## Using it

The files are CSV, in ESCO's own shape, so code that reads ESCO reads COBRA. The Brazilian columns sit beside ESCO's:

- `preferredLabelPtBR`, the Brazilian name, "masculine/feminine" where the two forms differ, as ESCO writes its Portuguese;
- `altLabelsPtBR`, the alternatives, one per line;
- `labelSourcePtBR`, where the name comes from (generated, ESCO's fallback, or IBGE's name for a group);
- `cbo2002Code` and `cbo2002Relation`, the occupation's CBO 2002 code and how it was linked.

## About the name

COBRA honours the Brazilian Expeditionary Force, the FEB. In 1943 Brazilians said a snake would sooner smoke a pipe than the FEB go to war. The FEB went, and its soldiers, the *pracinhas*, took the smoking snake as their symbol and "A cobra vai fumar!" ("The snake will smoke!") as their motto. COBRA's logo takes the colours and the smoking snake of the FEB's patch in recognition of the pracinhas. It is not the military insignia and has no tie to the Brazilian Army.

## Known limits

- Descriptions keep ESCO's European Portuguese text; only the names are Brazilian.
- Where ESCO classifies a concept its own way, COBRA follows ESCO.
- It is not an official classification: the European Commission, the ILO, IBGE and Brazil's Ministry of Labour and Employment have not reviewed or endorsed it.

Found an error? [Open an issue](https://github.com/cofferdamxyz/cobra/issues) with the concept's URI and the label.

COBRA is built on ESCO v1.2.1 by the European Commission and uses IBGE's names for the ISCO-08 groups; ISCO-08 codes and group titles © 2012 International Labour Organization. The full credits are in its [NOTICE](https://github.com/cofferdamxyz/cobra/blob/main/NOTICE).
