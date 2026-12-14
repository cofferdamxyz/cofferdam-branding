<!--
  X Article for the Cofferdam account, from the blog post cofferdam.xyz/blog/system-one (cofferdam-pages,
  content/blog/system-one.mdx; a draft, not yet published). Not yet on X; it goes out after the post is live
  (workspace decision 0094).
  Cover: 00-cover.png (render.py; 3000x1200, X's 5:2), the blog post's cover.webp.
  publish.py turns this file and launch-post.md into paste.html, a page to copy from for X's editor.

  House rule (the founder, 2026-11-22): purely technical and informational. It explains the pattern, not our
  deployment: no costs, hostnames, resource names, limits, dates, incidents or status of our own stack.

  Differences from the blog post, because X's editor has no table: the results table is a list. Otherwise the text is the
  post's: change both together. "In short" is the post's `summary` frontmatter, word for word.
-->

# System One: a phone-sized model that names jobs and skills in people's own words

## In short

- People describe their work in their own words, and a hiring system has to know which job or skill those words mean before it can match anyone.
- We trained two small models to do that step in English, Spanish and Portuguese, one small enough to run on a phone, so the step can run on a worker's own phone.
- On questions about jobs and skills held out of its training, the small model goes from 56% to 74% right, and it learns to say how sure it is.
- It still struggles with job titles worded far from the classification it learned, and the rest of the article says where and why.

People describe their work in their own words: "motoboy", "encanador", "Chief Mate", "soldar con TIG". Before a hiring system can match anyone to anything, it has to know which occupation or skill those words name in a shared classification. That step is small, it runs on every phrase of every profile and every job ad, and when it goes wrong, nothing after it can be right.

We post-trained two small Gemma models with [Halo](https://github.com/whitecircle/halo) for the White Circle Halo competition to do that step against [ESCO](https://esco.ec.europa.eu/), the European classification of 3,039 occupations and 13,939 skills. The full write-up, with every number and how to reproduce it, is on the [Hugging Face Space](https://huggingface.co/spaces/cofferdamxyz/cofferdam-system-one), where the two models also run as a demo.

The design rule: a small model that knows when it does not know.

## Two models, one question

- **The retriever**, EmbeddingGemma 2 fine-tuned on ESCO, finds the five closest concepts to a phrase.
- **System One**, Gemma 4 E2B fine-tuned with Halo, reads them as a multiple-choice question and puts its probability on one option, or on "none of these".

System One is small for a reason: where it runs. A worker's CV stays on their phone, and the model that reads it should too. Because it answers with a probability for every option, the app can act on a confident answer and pass an unsure one to a larger model.

The answer is read from the next-token probabilities of the option letters, the way LiteRT-LM's Decision API reads an on-device model. So the probabilities matter as much as the accuracy.

## How we kept the test honest

We wrote the evaluation before training, with one rule: a model must not be scored on a concept it was trained on. The unit of the split is a concept, never a row, and it is the same in every language and every task:

- whole ISCO-08 minor groups are held out (a family of jobs the model never saw);
- whole ESCO subtrees inside seen families are held out (a job it never saw);
- every row that mentions a held-out concept anywhere, even as a wrong option, is kept out of training.

Seniority is the one exception: the occupations with an O*NET Job Zone are too few to hold out, so most of its 137 test questions are on occupations seen in other tasks. The test set was read once, after every choice was made on validation. All the data is built from public classifications (ESCO v1.2.1, O*NET 31.0 and ISCO-08), with no personal data, résumé or job ad in any row.

## Results

On 37,145 held-out questions, System One answers 73.9% right against 55.8% for the same model untuned, read the same way:

- **Which concept does this phrase name:** 0.607 untuned, **0.847** System One
- **Does this occupation need this skill:** 0.488, **0.771**
- **How does a profile's occupation fit a job title:** 0.641, **0.806**
- **Which O*NET Job Zone (seniority):** 0.343, **0.664**
- **How much of a requirement does it need:** 0.581, **0.634**

The bigger change is in the confidence. Untuned, the model is badly overconfident: the temperature that calibrates it is 5 to 10. After training it is near 1. Taking its most confident answers first, the share of questions it can answer at 95% accuracy rises from at most 1% to between 22% and 73%, depending on the question. That is what would let a phone answer most questions itself and pass the rest on. The entry measures this; it does not build the hand-off yet.

The retriever gains where it was weakest, on skills: recall@1 0.892 to 0.941 on 4,573 held-out skill phrases. On occupations it does not move (0.837 to 0.847), because their test titles are mostly ones the stock model already places well.

## On the phone

System One reads text only, so we removed its vision and audio towers, with identical answers on validation. We converted it to LiteRT-LM's 4-bit format and asked the validation questions through the Decision API, the way a phone asks them. Accuracy stays within four points of the full-precision model, and ahead of the untuned one on every question. The confidence moves more, so the threshold that hands a question on has to be fitted on the phone's own file, not carried over.

## Where it fails

- **Real titles worded unlike the classification.** On 25,896 official job titles from Colombia's and Portugal's national classifications, scored by ISCO-08 unit group, System One declines half the time and is right less often than the untuned model (0.288 against 0.445). When it does answer, it is wrong little more than a third as often, and its "none" is informative: on the titles it declines, the untuned model is right only 32% of the time.
- **Reading whole CVs.** Asked to read a CV into fields, System One finds 41% of the jobs where the stock model finds 98%: it learned to answer with one letter. On a phone it would run beside the stock model, for these questions only.
- **A probe of 44 hard phrases** we wrote ourselves found the same pattern: the errors came more often from the classification and the wording of its labels than from the size of the model. ESCO has no second engineer officer, files a Spanish engine rank under deck officer, and calls the flight engineer "Segundo oficial" in Portuguese.

## What we learned

- **Column order is part of the data.** Our first retriever run trained on triplets whose keys were sorted, so the negative came before the positive, and the trainer reads columns by position. It learned to prefer the wrong answer: recall@1 fell from 0.880 to 0.148. The fix was one line, and a test now holds the order.
- **Batching can change an answer.** Reading log-probabilities in left-padded batches moved snap accuracy on validation from 0.852 to 0.822. Batching only questions of the same token length, so nothing is padded, gave the same accuracy as one question at a time.
- **Read the confidence, not just the answer.** The untuned model's accuracy looks usable on some questions; its probabilities are not. Calibration is most of what makes a small model useful on a phone.

## The data comes next

The probe and the official titles point the same way: the next gains are in the data, not the model. The first piece is public. [COBRA](/blog/cobra) gives ESCO's occupations and skills Brazilian Portuguese names, including the titles job ads and CVs use, and the demo's retriever already searches it. It has its own post.

## Try it

- The demo and the write-up: [huggingface.co/spaces/cofferdamxyz/cofferdam-system-one](https://huggingface.co/spaces/cofferdamxyz/cofferdam-system-one)
- The results at a glance: [cofferdam-system-one.lovable.app](https://cofferdam-system-one.lovable.app)
- The models: [`cofferdamxyz/cofferdam-e2b-system-one`](https://huggingface.co/cofferdamxyz/cofferdam-e2b-system-one) and [`cofferdamxyz/cofferdam-embeddinggemma-2-occupations`](https://huggingface.co/cofferdamxyz/cofferdam-embeddinggemma-2-occupations), from Google's Gemma models (Apache-2.0)
- The code: [`occupations/` in our competition repository](https://github.com/CofferdamDev/halo/tree/work/occupations), where one command scores a model on all 37,145 test questions
- How we built it: the coding-agent sessions behind the entry, cleaned of private data, at [`cofferdamxyz/cofferdam-system-one-trajectories`](https://huggingface.co/datasets/cofferdamxyz/cofferdam-system-one-trajectories)

This post uses the ESCO classification of the European Commission and information from the O*NET 31.0 Database by the U.S. Department of Labor, Employment and Training Administration (USDOL/ETA), used under the CC BY 4.0 license; O*NET® is a trademark of USDOL/ETA. ISCO-08 codes and group titles © 2012 International Labour Organization.
