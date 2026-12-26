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

Compute is a shared calculation tool for investment agents on a virtual
private server (VPS). Its job is to return a checked answer and a receipt,
or explain why it cannot. The direct Python interface and the batch command
work in development. Operator installation and verification by each intended
caller remain open. Only synthetic probes qualify for the routing pilot.

**Default: compute where the data lives.** If the question is how many firms
pass a screen in each year, ask the database for one row per year. Do not send
the entire history to a second computer to count it. A better candidate for a
spare machine is a long simulation that needs only a small, approved set of
parameters and returns a small summary.

## What works in the VPS build

Use the direct interface, not a Model Context Protocol (MCP) server. The
operator supplies the same reviewed build to each authorized caller. In an
isolated Python worker, import `routing` and call `routing.dispatch(job)`.
For other programs, use `python -IB direct.py` from the reviewed build with
its Python environment. Send one compact JSON object or list of independent
objects per line on standard input. Read one line on standard output. Close
input to stop. The caller cannot supply SQL, code, paths or a destination.
There is no live database connection or automatic remote enrollment.

A single request returns `result` and `receipt`. A batch returns `answers`
in input order, `lanes` (worker processes) and `batch_ms`. Reject the whole
frame on an error, never substitute zero. The library raises an exception on
refusal; the command returns an `error` instead. For example:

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
once to the nearest cent, ties to even. Compare the binary candidate as its
exact integer ratio by cross-multiplication. Reject different rounded cents
or error over 0.001 cent. Rounding both sides to floating point first can
hide a discrepancy.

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

**Limits and recovery.** The command accepts one frame at a time, at most 60
per rolling minute per session. Allow 1 to 64 jobs, 512 KiB per compact job
and 4 MiB per frame. The four-second result budget includes pool startup but
not output delivery. A timeout discards the pool. Bad framing ends input.
Each command process has a 768 MiB virtual address ceiling or a tighter
inherited limit, distinct from resident memory.[19] The operator enforces an
aggregate CPU and memory budget across callers, an outer deadline and process
isolation. A library call relies on its host for all such limits. Check a local receipt's
input fingerprint, operation, version, shape, method, thread limit, error and
timings. They establish what was calculated, not whether an assumption is true.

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

### Which machine clears a queue?

These are checked jobs per second, not individual outputs. Repeat a prepared
synthetic job in independent processes. Count completed jobs, divide by the
wall time until the last worker finishes, take the lower of two trials in
opposite sweep orders and round down. One job has the dimensions above.
Every timed answer passes the arithmetic checks and matches an expected
output. All systems agree on input and result fingerprints.

| Job | VPS, 1 worker | VPS, 4 | Laptop, 4 | Laptop, 6 | PC, 1 only |
|:--|--:|--:|--:|--:|--:|
| Present values | 1731 | 6785 | 4591 | 3596 | 799 |
| Return histories | 99 | 350 | 212 | 162 | 40 |
| Single variance | 104 | 417 | 230 | 178 | 47 |
| Counts by year | 213 | 711 | 509 | 362 | 99 |

These short, warm trials exclude startup, delivery and fetching. A faster
process can begin warming its next job before the last process finishes in
these samples; use an end barrier for recalibration. The VPS sweep covers
one through four workers, its test allocation. The laptop sweep covers two,
four and six. Four wins both times on each. Six means more logical CPUs,
not more physical cores. The PC lacks a reliable temperature reading, so
its single-worker reference is not a capacity measurement. Do not rank its
maximum or multiply the one-worker number by its CPU count.

The command takes the smallest of four limits: jobs in the batch, available
CPU affinity, four processes and the smallest calibrated width among the
jobs. An unmeasured shape limits a batch to one; group like jobs. Changing
width restarts the pool. This policy maximizes neither sustained speed nor
energy efficiency by assumption. Repeat the sweep after a build or host change.

For supplied years, a separate two-CPU server test compares a checked
in-memory grouped query with the checked histogram. Time per job falls from
30.45 to 5.34 ms and from 31.01 to 5.61 ms on repeat. The command takes
13.36 and 13.58 ms per item in four-job batches. This comparison says
nothing about reading a live table. Group there before moving rows.

### Operator-only routing pilot

Without an operator-supplied channel, jobs stay on the VPS. `profiles.json`
contains measured shapes, widths, rates and exact synthetic input and output
fingerprints. No real job qualifies for export. The pilot excludes annual
counts and the PC. A laptop needs a ready, warm channel, an idle signal,
mains power, a spare slot, at least 2,500 MiB free, a temperature of 1 to
58 C and telemetry at most 30 seconds old. Missing signals keep the job local.

Estimate service milliseconds as `1000 * width / jobs_per_second`, not
`1000 / jobs_per_second`: each worker contributes only part of the total.
Add queue time on each side and charge the laptop the slowest observed warm
byte round trip, rounded up. For the valuation, history and variance probes
these charges are 31, 207 and 35 ms. The byte probes travel over real links;
they omit arithmetic, receipt bytes and setup. They are not upper bounds.
Choose the laptop only if its estimate is below 80% of the local estimate.
This is a time-saving rule, not a target for CPU utilization.

The pilot binds one job to one request ID. It checks metadata and the known
answer and falls back locally once on a bad reply or timeout. Connected local
sockets exercise this protocol. A live remote calculation service is not
established by that test. Measure the complete path and enforce continuous
device guards before considering a real route.

### First deployment decision

Before release, verify permissions, a known answer, a refusal and recovery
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
