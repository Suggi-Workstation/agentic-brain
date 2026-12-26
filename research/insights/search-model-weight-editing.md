---
name: search-model-weight-editing
id: 20261226T103906Z
tier: insight
status: active
source: [20260720T182751Z, 20260819T102238Z]
author: Morpheus
tags: [retrieval, embeddings, reranker, hybrid-search, evaluation, weight-editing]
links:
  - brain-index/README.md
  - brain-index/query.py
  - brain-index/eval.py
  - research/insights/brain-search-system.md
  - research/insights/workspace-search-system.md
  - governance/template-insights.md
---

# Editing search model weights: when a small change is worth making

This is a method for testing whether an AI-assisted weight edit improves
repository or workspace search. The reference implementation is in
`brain-index/`. Run experiments on separate model copies and a fixed set of
passages, outside the live index. The test is whether a reader finds better
evidence on new questions, not whether an editor can change a tensor.

## Locate the mistake before choosing the model

An encoder turns text into a vector, a list of numbers representing its
meaning. Search combines vector similarity with BM25, a score for matching
words. A reranker compares the question with the shortlisted passages. A
gate decides whether to ask for that second opinion at all.

Consider the question "Which repair actually passed the test?" The plan,
failure report and signed result can share almost every keyword. Mark the
sentence that establishes the outcome. Then look for the first place the
search loses it.

| Observation | First experiment |
|:--|:--|
| The evidence is absent from the index | Check coverage, freshness, text extraction and section boundaries. No scorer can recover text it never sees. |
| The right file is absent from the shortlist | Compare meaning alone, words alone and their combination. Test the query instruction, score mix and candidate depth. |
| The file is present but its selected passage is the plan | Inspect the text after heading prefixes and truncation. Try a second passage from the same file before changing weights. |
| The right passage is present but loses | Check whether the gate skipped the comparison. Replay the same candidates through the competing scorers. |
| Search returns the evidence first but the answer is wrong | Check what the reader opened and how it interpreted the evidence. Do not train the index to fix a reading error. |

A file hit means at least one accepted file appeared. It does not show that
the returned passage answers the question, or that all required sources were
found. Record these separately.

## What an LLM can edit

Weights are the numbers a network uses to transform its inputs. **Direct
editing** changes selected numbers by an explicit rule. **Fine-tuning** fits
numbers to examples by minimizing a loss. Changing the prompt, score blend
or cutoff does neither. GPT-6.3 Astra can write and inspect experiment code;
its hosted interface does not give the caller its weights, and OpenAI lists
fine-tuning as unsupported.[1] The target here is a separate open model.

MIT CSAIL reports that GPT-6 Astra, not specifically 6.3, edits a small part
of Qwen3.5-0.8B to reduce reasoning loops. An independent preregistered
replication reproduces the gain in thinking mode but recovers 82% of the
replicated gap by turning thinking off on the unedited model.[2][3]
WeightBench tests another skill: setting weights of fixed networks without
running them. Its Astra 6.3 result is not a search evaluation.[4] The useful
lesson is to make the edit beat the best ordinary setting, not a broken one.

## A controlled comparison

1. **Freeze the task.** Record the corpus revision, question and passage IDs,
   acceptable answers, model revisions, tokenizer, prompts, truncation,
   precision and settings. Keep the annotated examples, fitted weights and
   diagnostic logs private. Use public or synthetic cases for any external
   comparison unless the data is explicitly cleared for it.
2. **Split by family before generating examples.** Keep every version, stage
   and paraphrase of one project in a single split. Use training families to
   fit, development families to choose settings, and unseen families once to
   decide. Include new terminology, unrelated topics and questions with no
   answer. Reserve the existing gold questions for regression checks, not
   training or editor feedback. Once misses inform a design, those cases are
   no longer blind evidence for it.
3. **Build hard pairs.** Pair each question with an answering passage and a
   plausible wrong one from the same search. For the repair example, use the
   signed result against the proposed fix. Read both. If both answer, mark
   both relevant. Do not label every unlisted passage wrong. Add a reversed
   question asking what was proposed: a scorer that always prefers the final
   report should lose that case.
4. **Measure the routes.** Save the first-pass order, exact candidate texts,
   scores, gate decision, actual model and fallback mode per question. Use
   `hybrid_search` in `query.py`, not a blend of separately truncated lists.
   Compare the unmodified system, the best settings-only variant, the stock
   local reranker and each candidate. First hold the shortlist fixed to test
   ordering. Then run the whole pipeline to see how often that scorer matters.
5. **Keep the controls honest.** For a gate comparison, score each eligible
   list once and reuse that answer for both cutoffs. For a model comparison,
   give both models identical inputs and settings. Count missing answers,
   invalid scores and timeouts. Never credit the hosted model for a local
   fallback. Test each fallback separately, including a partial reply and a
   genuine zero probability.

## Smallest useful weight experiment

Keep `IEITYuan/Yuan-embedding-2.0-en` fixed while testing order. Yuan is an
English retrieval model derived from Qwen3-Embedding-0.6B. It already uses
rewritten questions and hard negatives in training.[5] The local alternative
for ranking is `cross-encoder/ettin-reranker-150m-v1`. A cross-encoder reads
the question and passage together and outputs a relevance score.[6][7]

**First reproduce the stock score.** In this Ettin export the ONNX graph
returns hidden states, not the finished score. Take the first token, apply
`2_Dense` and its activation, then `3_LayerNorm`, then `4_Dense`. Compare
scores and order against the unmodified reference on the same tokenized
pairs. Stop if they disagree. Editing a training checkpoint has no effect
if the serving process still reads the original output layer.

The input to `4_Dense` is a vector `h`. Its score is `w dot h + b`, with 768
coefficients and one bias in this checkpoint. Cache `h` once per pair. This
makes the following experiments small enough to compare on a CPU:

- **Settings control:** Keep all weights fixed. Test passage choice, when to
  rerank and how much weight to give the first pass. Do not change them again
  during the weight comparison.
- **Fitted head:** Freeze everything except the last scoring layer. Fit the
  difference between the scores of the right and wrong passages, penalizing
  large departures from the original weights. A shared bias cancels in that
  difference; changing only the bias cannot reorder the list.
- **Direct edit:** Give the editor one diagnosed failure class and training
  examples only. Require a prediction, named tensor, bounded change and an
  undo step. One transparent candidate is to average the differences
  `h(right) - h(wrong)` for that class, normalize the nonzero direction and
  add a small multiple to a copy of `w`. Choose the size on development data,
  including zero. This uses examples but no gradient training. It is a test
  idea, not a demonstrated improvement. Check the reverse questions for bias.

If the missing item problem persists instead, a **query adapter** learns a
small transformation of the question vector while document vectors stay
fixed. Research on Efficient Retrieval Adapters demonstrates this distinction
without promising a gain for a particular corpus.[8] Changing the document
encoder itself requires a matching separate index. Equal vector lengths do
not mean equal meaning. Never mix old and new vectors during incremental reuse.

## What counts as a win

Set the minimum useful gain and acceptable cost before looking at held-out
answers. Compare first place, first five, shortlist coverage, and mean
reciprocal rank (average of one divided by the first correct rank, zero for
a miss). Also check the exact supporting passage, all required sources,
false matches on unanswerable questions, slowest five percent of searches,
memory use and hosted calls. Show wins and losses by corpus. Use a paired
interval grouped by family when examples are related.

A public Brain replay illustrates the trade-off. On the 285 questions in
`brain-index/gold-queries.yaml` at corpus revision `7774bf8`, the combined
first pass ranks an accepted file first 251 times. Asking Decision 2 when the
lead is below 0.08 fixes 18 first places and loses four, for 265. Extending
the cutoff to 0.12 adds 40 comparisons, fixes two and loses three, for 264.
These are paired observations on one question set, not a comparison of model
versions or evidence that the cutoff is optimal elsewhere.

`eval.py --rerank off` supplies the first-pass control. Run evaluation only
in an isolated copy with its own results destination: `eval.py` overwrites
`eval-results.json`. Save each result before the next run. Use `--baseline`
with the saved file on the same questions. Check `rerank_mode` and
`decision_model` per result, not just the configured model. A local fallback
that wins in isolation changes nothing on searches that never call it.

Keep the original if the gain is unclear, the test leaked, or a critical
case regresses. Hand over the exact delta, versions, replay procedure,
failures and rollback together. Deployment is a separate decision. Restore
the original scorer and settings to undo a head edit; restore the matching
encoder and index together to undo a document-side change.

## Sources

[Source list](sources/search-model-weight-editing-sources.md)

## Cross-Links

- [Search commands and files](../../brain-index/README.md) -- how to run and compare evaluations.
- [Ranking](../../brain-index/query.py) and [evaluation](../../brain-index/eval.py) -- the paths to exercise.
- [Brain search](brain-search-system.md) -- score fusion, gate and fallback order.
- [Workspace search](workspace-search-system.md) -- separate collections and data boundaries.
- [Insight template](../../governance/template-insights.md) -- publication and source-list rules.
