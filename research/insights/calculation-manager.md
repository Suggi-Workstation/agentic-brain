---
name: calculation-manager
id: 20261226T004807Z
tier: insight
status: active
source: [20261216T030143Z, 20261217T115817Z, 20260929T100346Z, 20260729T114550Z]
author: Daedalus
tags: [architecture, benchmarking, numerical-analysis, linear-algebra, verification]
links:
  - governance/system-constitution.md
  - research/insights/role-owned-mcp-tools.md
  - research/insights/agent-office-security.md
  - library/mathematics-statistics/linear-algebra.md
  - library/mathematics-statistics/numerical-analysis-approximation-stability-and-error-in-computation.md
---

# Calculation Manager: choose the method before the machine

Compute is the shared calculation command on the virtual private server
(VPS). An agent supplies authorized numbers and receives a checked answer
and a receipt, or a reason for refusal. The operator maintains the live
command. Callers group related work; the runner chooses how many
processes to use. Production runs locally. Remote execution is a synthetic experiment only.

**Default: compute where the data lives.** If the question is how many firms
pass a screen in each year, ask the database for one row per year. Do not send
the entire history to a second computer to count it. A better candidate for a
spare machine is a long simulation that needs only a small, approved set of
parameters and returns a small summary.

## What works in the VPS build

Use `compute jobs.json` or `compute -` for standard input. See the shared
`compute` skill for the client contract. This is a local command, not a
Model Context Protocol (MCP) server. The job is numeric JSON; it cannot
specify code, SQL, a file to open or a destination. The calculator has no
live database connection.

One object returns `result` and `receipt`. A list returns `answers` in
input order. The client checks the count, check flags and input fingerprints.
Exit 0 means success. On refusal (1), fix the indicated input. On a client
or delivery error (2), check the call and retry at most once on unchanged
inputs. Never substitute zero or accept a partial set. Example job:

```json
{"operation":"present_value","unit":"cents_bps","currency":"EUR","years":[1,2],"cash":[[11000,12100]],"rates":[1000]}
```

| Operation | Inputs and convention | Answer in input order |
|:--|:--|:--|
| `present_value` | `unit=cents_bps`, one three-letter `currency` label, `years` 1 through H, `cash` rows in cents, `rates` in annual basis points | Cents by forecast and rate; no terminal value |
| `returns` | `unit=bps`, `periods` 1 through N, rows of `returns` by asset, rows of `weights` by portfolio; both in basis points | Fractional return by portfolio and period |
| `variance` | Same as returns; fixed nonnegative weights sum to 10,000 per portfolio | Population variance in squared fractional units |
| `annual_counts` | `unit=year`, contiguous known coverage `years` and one `row_years` entry per supplied row | Row count for each covered year, including known zeros |

A basis point is 1/10,000. Discounting 11,000 and 12,100 cents at the ends
of years one and two at 1,000 basis points gives 20,000 cents.
The caller must align asset columns and establish coverage, scale, currency
and data version. A missing year inside the declared calendar fails. A false
claim of coverage cannot be detected from row years alone.

**How the second check works.** For a rate `b` in basis points and horizon H,
put each year-t cash flow over the common denominator `(10000+b)^H`. Its
numerator is `cash[t] * 10000^t * (10000+b)^(H-t)`. Sum integers, then round
once to the nearest cent, ties to even. The exact integer is authoritative.
Compare the floating estimate to the rational sum using its integer ratio.
For present value (PV) the implementation allows a difference in cents of
`0.001 + 4*H*2^(-53)*PV(abs(cash))` at the same rate. The absolute cash
flows account for cancellation. This is a diagnostic tolerance, not a
permission to round an approximate answer or a proof for every input.

Check independently by starting `v=0`, visiting payments last to first and
setting `v=(cash[t]+v)*10000/(10000+b)` with exact fractions.[20] Round
only at the end. In 1,200 synthetic 60-year cases spanning both signs and
four scales, 1,131 returned the same cents and 69 exceeded the output limit.
The latter were all refused. A refusal is not a successful valuation.

For portfolio checks, the dot product of integer returns and weights gives
`u[t]` in units of `1/10^8`. Use integer sums before the final division:

    population variance = (N * sum(u^2) - sum(u)^2) / (N^2 * 10^16)

The checked build bounds each product sum and uses arbitrary precision before
squaring. Against the floating calculation, reject absolute errors above
`1e-12` for fractional returns or `1e-14` for variance. For counts, validate
calendar coverage, subtract the first year from each label and count how
often each offset occurs. Check each bin against a separate counter. This
path needs no database. A database comparison requires its own access limits
and isolation.[18]

**Limits and recovery.** For present values allow at most 512 forecasts,
60 years, 32 distinct rates (-1000 to 10000 basis points), 4096 answers,
10^14 cents per payment in absolute value and 2^53-1 per rounded answer.
For portfolios allow 2 to 4096 periods, up to 256 assets and 16 portfolios,
65536 return cells and 8192 projected cells. Use whole basis points. Do not
silently change scale or precision to fit. Split independent forecast or
portfolio rows, not an individual history whose variance needs all periods.

The client splits a list into at most 40 parts, each with at most 64 jobs
and a target of 3,500,000 encoded bytes. The worker checks 512 KiB per
compact job and 4 MiB per frame. A worker's four-second result budget is
not a caller deadline. Allow for startup, retries, transfer and checks.
The per-process virtual address limit (at most 768 MiB) is not a bound on
aggregate resident memory.[19] Enforce CPU and memory across callers.
Check operation, version, shape, method, thread limit, error and timings.
A receipt cannot verify the economic assumptions.

## Proposed full route: follow one request

An analyst asks for the present value of several cash-flow forecasts at a
range of discount rates. The agent specifies the question. Code does the math.

| Part | Input and responsibility | Output |
|:--|:--|:--|
| Agent | Select a named operation and supply typed assumptions, units, deadline and requested precision. | A request, never executable code or arbitrary SQL. |
| Data reader on the VPS | Authorize the caller. Resolve an immutable data version (snapshot) and the information available at the requested date. | The minimum required columns, ordered labels, currency and data-use restrictions. |
| Planner on the VPS | Check allowed methods, reuse, memory, worker health and total time. | A local plan or a finite set of numbered pieces. |
| Worker | Run only the approved computation under resource limits. A worker can simply be a local function. | Values, labels, piece ID, method version, input fingerprint and timings. |
| Verifier on the VPS | Check identity, completeness, units, numerical accuracy and deadline. Accept the result once. | A table and a receipt, or an explicit failure. |

1. Fix the contract. For this request, rows are forecasts, columns are annual
   rates, cash arrives at year-end and there is no terminal value. Treat a
   missing cash flow as unknown, not zero. Reject ambiguous units or dates.
2. Ask the reader once. A fiscal year-end is not a publication date. For a
   historical decision, exclude information released later, including later
   restatements. If the required vintage is unavailable, stop that backtest.
3. Try the batched calculation locally. If the output will not fit in memory,
   split by forecast rows. Each piece uses the same rate vector. Reassemble
   by labels, not by the order in which the answers arrive.
4. Check the result against a separate implementation and the contract. The
   receipt identifies the snapshot, assumptions, operation and version, method,
   location class, error, elapsed time and peak memory. Keep private details
   in the authorized system. A valuation is not a trade instruction.

## Where faster answers come from

### Ask for less data

For a yearly coverage screen, count rows and non-missing values by year in
one bounded request. Compare it with the same filter issued once per year.
Use half-open date ranges: include the start, exclude the next year's start.
A grouped query omits years with no matches; fill count zeros only for years
known to be covered. An unavailable year is different from an empty one.
Compare the full labeled results, including nulls. Time the reader from open
through fetch and close, not just the database engine.

SQLite can show a covering index, which supplies the query from the index
itself.[9] For build cost `B`, maintenance `M` over the test horizon and
per-read times `scan > indexed`, break-even reads are
`ceil((B + M) / (scan - indexed))`. If the saving is nonpositive, do not
build for speed. DuckDB can skip groups using column ranges; its documented
adaptive radix tree index scans require a single plain column.[10] Check the
actual plan. A fast SQLite lookup is not a reason to add an index to DuckDB.

### Value a grid in one multiplication

Let `C[i,t]` be cash for forecast `i` at the end of period `t`, starting at
one. For each fixed effective rate `r[j] > -1` per period, build the discount
table `D[j,t] = (1 + r[j])^(-t)`. The result is `V = C D^T`, where `^T`
means transpose. Add any time-zero amount separately. The rate period must
match the cash-flow period.[4] At 10%, `110/1.1 + 121/1.1^2 = 200`.
This check catches shifting the first payment to today.

For `m` forecasts, `s` rates and `h` periods, both a loop and the matrix
product require work proportional to `m*s*h`. The batch can reuse the same
cash data and use optimized linear algebra routines.[5] It is not doing less
arithmetic by definition. Under the Roofline model, attainable operations per
second are bounded by the smaller of peak compute and memory bandwidth times
operations per byte moved.[6] Reuse can raise that second ceiling. Timings
alone do not establish which ceiling applies.

### Compute the risk requested, not every pair of risks

Let `R` contain `n` aligned periods by `p` assets. For portfolios with fixed
weights as columns of `W`, `R W` gives period returns, not compounded wealth.
For one portfolio `w`, subtract each asset's mean to get `X`. Choose the
denominator `d` explicitly: `n` for population variance or `n-1` for the
usual sample estimate with at least two observations.[7]

    covariance = (X^T X) / d
    variance   = w^T covariance w = (X w)^T (X w) / d

Compute `y = X w` once, then `y^T y / d`. Building covariance costs work
proportional to `n*p^2`; the direct route needs `n*p` plus the final sum.
This is a change of evaluation order, not an approximation.[8] With 4,096
periods, 256 assets and eight bytes per value, the main temporary changes
from `256*256*8 = 512 KiB` to `4096*8 = 32 KiB`. Total memory also includes
inputs, output and library work space.

**When the shortcut loses:** if covariance is already available or needed
for other questions, time reuse instead. Compare `build + k*reuse` with
`k*direct` for `k` portfolios. Pairwise missing-data rules, changing weights
and adjusted covariance estimators require separate derivations.

## When a second computer earns the work

A faster part need not make the entire report much faster. If fraction `f`
of elapsed time improves by factor `s` with no added overhead, the whole-job
speedup is `1 / ((1-f) + f/s)`.[1] Making 10% of the job 25 times faster
makes the whole job only about 1.11 times faster. Measure the slow part first.

The planner compares complete routes. Schedulers such as Dask favor data
locality; scheduling many tiny tasks can cost more than it saves.[2][3]
For each allowed method and machine, estimate in the same time units:

    finish = queue + prepare + send + compute + return + verify + merge

Use measured message latency and payload bytes divided by measured throughput
in each direction. Count connection setup once, not again inside the transfer
estimate. Local transfer terms are zero when no transfer occurs. If pieces
run concurrently, use the slowest completion plus final checking and merging;
sum work assigned sequentially to a single worker. Confirm the estimate with
one timer at the caller.

**Worked example, illustrative, not measurements.** Suppose a local item takes
3 ms, a remote item including variable transfer takes 1.4 ms, and a remote
batch costs 40 ms extra. For `k` items, compare `3k` with `40 + 1.4k`.
At 25 items the routes tie. At 26, remote saves just 1.6 ms. A policy requiring
at least 20% savings needs 40 items. If the remote per-item cost is at least
the local cost, increasing the batch cannot rescue it at equal queue times.
A busy local queue can change that decision.

| Decision, in order | Rule |
|:--|:--|
| Allowed? | Reject destinations outside data permissions. Keep the database, raw market records and credentials on the VPS. Treat derived inputs as restricted until explicitly cleared. |
| Feasible? | Check availability, allowed runtime, power, heat, free memory after reserve and user activity. Unknown or stale required telemetry disqualifies a worker. |
| Worth it? | Compare against the fastest checked local method, not the slowest baseline. Prefer local on a tie, weak evidence or a missed deadline. If no route meets a hard deadline, report that. |
| Stable? | Key measurements by operation, shape, precision, method, build, thread count and machine class. Separate cold and warm runs. Recheck after changes; require a gain larger than observed noise. |

## Trust, failures and recovery

- **No general remote control.** The domain owner exposes a small list of
  typed operations. Workers authenticate on a private channel, accept bounded
  numeric data only and cannot browse the database, launch a supplied command
  or write to the source. Keep a local-only switch and a per-device stop.
- **One result per piece.** Track `pending -> leased -> checked -> accepted`.
  A lease is a time-limited assignment. Bind it to the request, snapshot,
  parameters, code version and piece. On timeout, invalidate the lease before
  one bounded retry or local fallback. Reject late duplicates. Recompute only
  from pinned inputs; repeating a calculation with changing state can return
  a different answer.[12] Never merge a partial set as a complete result.
- **Check the numbers.** Compare labels, shapes, counts and integer sums
  exactly. Reject non-finite values unless missingness is an explicit output.
  For floating point use `abs(value - reference) <= a + b*abs(reference)`;
  choose absolute tolerance `a` in output units and relative tolerance `b`
  before timing. Near zero, a generic default can hide an error.[11] Check
  rounded currency and decision thresholds separately. On a mismatch, discard
  the result, isolate the method and rerun a trusted reference. If unresolved,
  return no figure.
- **Simulations.** Derive random streams from the root seed and stable piece
  IDs, not worker order.[13] Pin generator and build, preserve piece boundaries
  and combine in a fixed order. A seed alone does not ensure identical arrays
  across machines.[14] For disjoint pieces, pool counts and sums before taking
  a mean. Do not average piece percentiles to estimate a pooled tail loss.

## How to decide whether to build it

Start with a local function and a timing receipt. Use small synthetic cases
with known answers, then representative sizes. Warm up, alternate method
order, repeat in fresh processes, and record medians, spread, accuracy,
peak memory and time spent waiting. A single thread isolates a change of
method; it cannot tell the planner which machine clears a queue first.
Measure complete requests separately from arithmetic and burst capacity.

### Evidence for choosing a route

These are measured warm medians in milliseconds per synthetic job, control
`->` alternative, one math thread. Lower is better. The table shows the first
run; a repeat in fresh processes tests whether the choice holds.

| Job and method | VPS | Desktop PC | Laptop |
|:--|--:|--:|--:|
| 4,096 forecasts, 20 periods, 24 rates: separate -> batch | 0.2819 -> 0.0941 | 1.0768 -> 0.4613 | 0.5516 -> 0.1766 |
| 16 portfolios, 4,096 periods, 256 assets: separate -> batch | 2.2100 -> 0.8250 | 5.7263 -> 2.4838 | 10.2578 -> 2.8231 |
| One portfolio: build covariance -> compute its returns first | 5.0265 -> 0.1962 | 11.7773 -> 0.4653 | 8.2569 -> 0.6367 |
| In-memory SQLite, 500 matches in 100,000 rows: scan -> covering index | 2.2179 -> 0.0209 | 3.9122 -> 0.0431 | 3.5531 -> 0.0380 |

The math tests rotate methods over nine rounds in double precision. The batch
control is the faster of a loop and stacked vector products. Check independent
sums: all 98,304 present values agree to the cent. The SQLite test times ten
reads per method, excluding index construction. Counts and integer sums agree
exactly. Different software builds and small input differences prevent a claim
about processors alone. No test here includes a network round trip.

**Choose per job.** The VPS has the lowest optimized median in every row in
both runs. Yet a second thread on the VPS helps variance (0.1962 to 0.0957 ms)
and hurts the valuation grid (0.0941 to 0.1071 ms). The repeat confirms both
directions. A single thread setting does not suit both questions.

### Which setting survives the full request?

Test the numerical library's thread limit, not just the number of Python
processes. Linear algebra backends can run their own threads.[17] In a
synthetic VPS calibration, compare two, three and four threads, then repeat
in reverse order. Starting at two, spend more only if the median time falls
at least 10% in both rounds. Each cell below shows the two warm medians in ms.

| Calculation alone | Two | Three | Four | Pick |
|:--|--:|--:|--:|--:|
| Valuation batch above | 0.1233 / 0.1047 | 0.1171 / 0.0785 | 5.2528 / 0.0794 | 2 |
| Portfolio histories above | 0.5774 / 0.5465 | 0.4955 / 0.3775 | 0.3328 / 0.3318 | 4 |
| Direct variance above | 0.1109 / 0.1018 | 0.1536 / 0.0666 | 0.1068 / 0.1038 | 2 |
| DuckDB: group 1,048,576 synthetic rows into eight years | 5.1753 / 3.3599 | 4.1115 / 2.4957 | 3.2283 / 4.1872 | 3 |

The slow four-thread valuation is included; its cause is unknown. These
timings exclude input preparation, caller transport and independent checks.
They are not service throughput. At the smaller request sizes below, neither
three nor four beats two reliably for the complete checked function. The
direct build instead uses one math thread per independent process. It does
not learn during a call or promise an optimum for unmeasured shapes.

| Transport comparison, matched synthetic job | Checked control in process, ms | Local MCP, ms |
|:--|--:|--:|
| 64 forecasts, two years, four rates | 0.90 | 4.77 |
| 1,024 periods, 64 assets, eight portfolios | 11.70 | 39.79 |
| Same asset returns, one variance | 10.74 | 32.58 |
| 32,768 row years, eight groups | 27.89 | 41.78 |

These are medians of nine warm calls in each of two fresh sessions pooled
per route, from invocation through caller verification. The local MCP route
includes serialization, a process boundary and receipt checks.[15][16] It is
slower in every row. The table compares interfaces on a fixed control, not
the speed of the direct batch command. A command also pays for transferring
arrays. Keep data in the program that already holds it when possible.

### Pack a request before adding workers

For one caller and snapshot, combine forecasts sharing a calendar, currency
and rates. Combine weight rows sharing the exact same return matrix, asset
order and periods. Restore caller labels after checking dimensions. Never
combine unrelated clients. A list saves command launches; a grid also saves
repeated validation and input bytes.

In one synthetic workload, 64 ten-year forecasts at four rates and eight
portfolios on 512 periods by 64 assets need three grids: valuation, return
and variance.

In a VPS runner 2.2 check, a fresh `compute jobs.json` call with 80
individual jobs takes 713.7 ms. Adding `--pack` takes 645.0 ms and preserves
the 80 individual receipts with their grid positions. Sending three grids
directly takes 358.7 ms. Medians over all six orders with standard input
(`compute -`), including encoding, startup and checking every answer,
excluding preparation. The command still has to read all repeated inputs
with `--pack`. Prefer building the grids at the source. These shapes use
one worker per batch, not a test of maximum capacity.

Check where every answer belongs before combining the results. If one job
gets both rows and the next gets none, the combined list can look perfect.
Require one result list per job with one row per forecast or portfolio,
then compare the labels, values and order against an independent answer.

### Which setting clears a queue?

Run independent processes on distinct logical CPUs, one numerical thread
each. Use the four synthetic shapes in the transport table. Start together
after warm-up; finish all workers before preparing the next test. Divide
verified jobs by time to last finish. Median across all six orderings of
three widths. One mixed set means one job of each type in order.

| Warm VPS jobs or sets per second | 4 workers | 6 | 8 | 8 vs 4 |
|:--|--:|--:|--:|--:|
| PV grid | 5120.0 | 8512.2 | 9630.5 | +88.1% |
| Histories | 322.1 | 460.2 | 556.2 | +72.7% |
| Variance | 342.6 | 510.6 | 575.3 | +67.9% |
| Year counts | 727.2 | 1129.6 | 1354.9 | +86.3% |
| Mixed sets | 137.6 | 193.0 | 223.4 | +62.4% |

These are short lab rates, not live service limits. Eight has the highest
median, but the six- and eight-worker ranges overlap. The live runner
shares a pool of slots across callers. It normally admits up to six, or
up to eight for at least 16 calibrated jobs when load and memory allow.
Affinity, free slots and the smallest calibrated width in the batch can
reduce this. An unmeasured shape limits a batch to one. Changing width
rebuilds the worker pool. Check `workers` and `runner_version` in each
receipt. The separate arithmetic version does not identify the scheduler.

A supplied year vector is not a table. For a synthetic DuckDB table with
1,153,152 rows, compare eight per-year filters to one grouped query with
`sum(x > 0)` for positive counts.[21] Also return row count, non-null count
and weighted sum. Join the grouped result to the coverage calendar; fill
missing counts with zero, not missing sums. Six threads: 13.78 vs 4.14 ms;
eight: 15.67 vs 4.30 ms (18 warm timings per method and width, including
fetch). Start with six for this shape, not a global setting.[22]

### Operator-only routing pilot

Production stays on the VPS. The two-site candidate admits only approved
synthetic grids already present at both ends. The laptop calculates the
values; the VPS checks the entire answer independently. This tests the
route and detects disagreement, not a way to avoid local verification.
The desktop and GPU are outside this candidate. No job can
select its destination. Database counts stay local. The adapter sends a
case identifier and fingerprint over a preauthenticated, one-use channel.
The worker reconstructs the fixed inputs. This tests placement, not data
rights. A missing build match, profile, guardian or live sensor holds the
site. Require recent, measured trips for this protocol; neither byte echoes
nor a different worker protocol are eligible calibration data.

The supervisor reserves capacity, checks power, user activity, memory,
temperatures, total utilization and measured fan rotation before starting,
then monitors the numerical child until it exits. Reject samples over a
second old. A requested fan speed is not an RPM reading. A zero reading
can be deliberate at idle but still blocks the pilot. On signal loss or
an unsafe reading, terminate the child, discard the answer and check one
local fallback. This requires an external resource guard; sampling alone
cannot enforce a device-wide utilization cap. Local socket tests with injected
sensor readings do not prove physical availability.

**Separate full-payload test.** Time encoding, transmission,
calculation, reply and verification together. A temporary laptop worker
returns the known result in all nine synthetic trials. Each row gives
three trials in milliseconds. Local is a checked in-process VPS call,
not a fresh command. Worker time is part of the trip, not an extra cost.

| Job | Local median | Laptop worker median | Full trip median | Full trip max |
|:--|--:|--:|--:|--:|
| PV grid | 1.40 | 1.50 | 32.82 | 34.63 |
| Histories | 15.25 | 18.59 | 353.28 | 416.63 |
| Variance | 11.18 | 19.02 | 285.17 | 304.62 |

Keep these jobs local. Four laptop workers also beat six for every shape
in both short sweeps on the device. This says nothing about sustained
cooling. To consider overflow, require verified cooling, bounded execution
and a measured remote finish below 80% of the local estimate, including
both queues and any cold setup. This is a time-saving rule, not a CPU
utilization target. Do not use a byte echo as the price of delivery.

Bind each reply to its request ID, exact inputs, version and known answer.
A temporary probe over a private connection is not a permanent worker, an
access grant or a test of automatic failover. If a probe fails, discard it.
The production command has no remote route.

### Is a graphics processor worth using?

A CUDA experiment computes portfolio return numerators with signed integer
products. For nonnegative weights summing to 10,000 and returns bounded by
100,000 basis points in magnitude, every partial sum is bounded by 10^9.
Do not use the same fixed-width accumulator for squared risk moments.

One thread handles each period and portfolio. Compare consecutive periods
stored together for each asset with the usual period rows. Adjacent reads
can use fewer memory transactions, but a transpose costs time.[23] Both
kernels compile offline with NVIDIA's runtime compiler.[24] The common dot
product passes host-side checks. Neither result measures GPU performance.
Time preparation, transfer, synchronized execution, return and verification
on the target before considering this route. Keep it off without a measured
end-to-end gain and verified safety controls.

### Release checks

For each release, verify permissions, a known answer, a refusal and recovery
from each intended account. Have a user try a representative request. Run
the seats together under one budget. Remove launcher access to roll back.

Only pilot remote execution if a representative job still misses its target.
Run synthetic jobs in parallel with a trusted local reference and discard the
pilot answers. Exercise a stale snapshot, wrong units, duplicate completion,
disconnect, hot worker and retry. Require correct results, bounded resource
use and repeatable end-to-end benefit before enabling a route. Otherwise keep
the local improvements and leave distribution off.

## Sources

[Source list](sources/calculation-manager-sources.md)

## Cross-Links

- [Role-owned tools](role-owned-mcp-tools.md) - who owns the calculation interface and checks the client.
- [Agent Office security](agent-office-security.md) - permissions and the data boundary.
- [Linear algebra](../../library/mathematics-statistics/linear-algebra.md) - matrix products and transposes.
- [Numerical analysis](../../library/mathematics-statistics/numerical-analysis-approximation-stability-and-error-in-computation.md) - error and stability.
- [System constitution](../../governance/system-constitution.md) - approval and verification rules.
