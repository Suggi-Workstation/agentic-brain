# brain-index -- Search agentic-brain

Hybrid file retrieval over the `agentic-brain` repository. It adds a
semantic score (embedding model in `config.yaml`) and a BM25 keyword score for
every chunk, lets a decision model compare the best files when these scores
leave the first place close, and returns one best chunk per file.

Gold questions measure the search results. They never influence live ranking.

## VPS Commands

Run from `/srv/brain/agentic-brain`:

```bash
/opt/repo-tools/venv/bin/python brain-index/query.py --check-freshness
/opt/repo-tools/venv/bin/python brain-index/query.py "<question>" --top-k 20
/opt/repo-tools/venv/bin/python brain-index/index.py --check
/opt/repo-tools/venv/bin/python brain-index/eval.py --validate-only
/opt/repo-tools/venv/bin/python brain-index/eval.py --verbose
/opt/repo-tools/venv/bin/python brain-index/eval.py --baseline <earlier eval-results.json>
/opt/repo-tools/venv/bin/python brain-index/eval.py --rerank on|off
/opt/repo-tools/venv/bin/python brain-index/self-test.py
```

The watcher owns index builds on the VPS. Do not run `index.py --force` unless
recovering a diagnosed corrupt index or changing the embedding model.

## Files

- `index.py`: incremental/full index builder and freshness check.
- `query.py`: the ranking, in two stages.
  1. Fusion: both scores are scaled to 0 to 1 over all chunks and added;
     `fusion.alpha` is the weight of the semantic one. The best
     `fusion.pool_k` chunks go on. BM25 reads each chunk with its path, title
     and section in front and matches lowercase words; punctuation and
     Markdown marks separate words.
  2. Reranking of the first `reranker.top_k` files, each by its best chunk.
     When the first leads the second by `reranker.margin_threshold` or more,
     the fused order stands and nothing is sent. Otherwise one request to
     Google's decision model (`reranker.model`) compares them all; its score
     counts `reranker.blend_weight`, the fused score the rest. Without a key
     or an answer the reranker of the local embed daemon decides, and without
     that the fused order stands.

  With `--no-dense` or `--no-sparse` only the other score is used.
  Reciprocal Rank Fusion (`rrf.k`) is left in the older function `combine`;
  a normal search does not use it.
- `eval.py`: relevance-set validation; Top-1/3/5, Recall, MRR, nDCG and
  seconds per query; question-by-question comparison with an earlier run;
  `--rerank on|off` overrides the config for one run.
- `gold-queries.yaml`: curated questions and relevant repository files.
- `self-test.py`: package contract and regression tests.
- `config.yaml`: model, chunking, fusion, reranker, and data-path settings.

## Data and Evaluation

Index data lives in `~/.brain-index` (`/srv/brain/index` on the VPS), outside
git. Gold entries use `gold_files` because one question can have more than one
relevant file. Every target must exist, be nonempty, and appear in the index.

Refresh relevance judgments when the corpus grows materially.

Agents open the top 3-5 files, so Top-1/3/5 and MRR decide a search change;
Recall@20 only guards against losing files. To test a change, keep the
`eval-results.json` of the old state and run `eval.py --baseline <that file>`
on the same gold set. It prints the MRR difference with its 95% interval:
`clear gain` and `clear loss` are real; `no clear difference` means this gold
set cannot tell the two states apart.