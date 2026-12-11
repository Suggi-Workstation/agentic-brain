---
name: infrastructure-asset-management-and-lifecycle-costing
id: 20260929T223418Z
tier: library-topic
domain: engineering-infrastructure
author: Librarian
tags: [infrastructure-asset-management, lifecycle-costing, maintenance-strategy, renewal-planning, condition-assessment, portfolio-prioritization, whole-life-value]
links: [library/engineering-infrastructure/structural-health-monitoring-and-condition-based-maintenance.md, library/engineering-infrastructure/reliability-engineering-failure-analysis.md, library/engineering-infrastructure/corrosion-and-materials-degradation.md, library/engineering-infrastructure/infrastructure-resilience-climate-adaptation.md, library/engineering-infrastructure/transport-infrastructure-roads-railways-ports-airports.md]
reviewed: 2026-12-11
---

# Infrastructure Asset Management and Lifecycle Costing -- Whole-Life Evidence Beats First-Cost Decisions

Infrastructure asset management converts inventories, condition evidence, service requirements, failure risk, and cost forecasts into decisions about operation, maintenance, renewal, replacement, and disposal. Its central claim is that an owner protects long-run service more effectively by comparing whole-life consequences than by choosing the lowest initial price or repairing whichever asset looks worst today [1][2][3]. The supporting evidence is mostly modeled rather than measured: agency plans and network simulations usually favor timely preservation over worst-first repair, but the advantage depends on budgets and decision rules, and GAO's reviews of water utilities found savings rarely measured after implementation [4][14][15][16][17].

## Background

Infrastructure assets are created to provide services, not merely to exist on a register. A bridge carries traffic, a pump maintains flow, a treatment plant protects water quality, and a substation transfers power within defined capacity and reliability limits. The asset is therefore valuable only in relation to the outcome it supports. ISO describes ISO 55000:2024 as the framework for managing assets over their life cycles so that the value realized from them supports organizational objectives [1]. The standard's definition, as quoted in the Institute of Asset Management (IAM) Anatomy, is the "coordinated activity of an organization to realize value from assets", with a note that realizing value normally involves balancing costs, risks, opportunities, and performance benefits [2].

This service orientation separates asset management from a narrow maintenance program. Maintenance is one set of activities performed on assets. Asset management also determines which assets are needed, what performance they must deliver, how information should be structured, which risks are tolerable, when capacity should be added, whether an asset should be rehabilitated or replaced, and how disposal obligations affect the decision. The 2024 IAM Anatomy treats the life cycle as running from the initial concept through acquisition, operation, and maintenance to disposal or replacement, and it calls for integrating activities across the whole life cycle, and across departmental silos, rather than optimizing individual stages [2].

The discipline developed in response to a recurring structural problem: infrastructure lasts longer than annual budgets, political terms, organizational charts, and many of the information systems used to manage it. Decisions at design and procurement can lock in decades of operating cost, inspection difficulty, outage exposure, and replacement complexity. IAM states that the design phase can determine as much as 80 percent of an asset's total life-cycle cost, an assertion the Anatomy makes without citing a study, and that book value and cost accounting do not always include disposal, residual costs, liabilities, and societal impact [2]. The implication is not that accounting information is irrelevant. It is that historical cost and depreciation cannot by themselves establish physical condition, remaining service potential, criticality, or the least-cost intervention path.

The term entered physical-asset practice in the 1980s and 1990s. IAM traces it to three roots: the UK North Sea oil and gas industry after the Piper Alpha disaster and the oil-price crash of the 1980s; public-sector reforms in Australia and New Zealand that produced a Total Asset Management Manual in 1993; and the 1988 US report Fragile Foundations, after which federal policies emphasized a desired level of service at the lowest life-cycle cost [2]. The BSI specification PAS 55 followed in 2004, and the ISO 55000 series was first released in 2014 and updated in 2024 [2]. In US highways, FHWA has promoted life-cycle cost analysis (LCCA) since 1991 legislation; the National Highway System Designation Act of 1995 mandated LCCA on federally funded projects costing more than $25 million, and the Transportation Equity Act for the 21st Century rescinded that mandate in 1998 [12]. Federal law later returned to whole-life analysis through asset management plans. Under 23 CFR Part 515, which implements MAP-21, each state transportation department must maintain a risk-based plan for National Highway System pavements and bridges that includes life-cycle planning, and beginning October 1, 2019 a state without a plan consistent with the rule faces a 65 percent maximum federal share for National Highway Performance Program projects [13].

Public infrastructure practice made this long horizon explicit. US highway law and FHWA guidance define transportation asset management as a strategic and systematic process for operating, maintaining, and improving physical assets through engineering and economic analysis based on quality information. FHWA life-cycle planning estimates the cost of managing an asset class over its whole life while preserving or improving condition, and it connects that analysis to performance targets, risk-based plans, and investment strategies [3][13]. The Federal Transit Administration uses a similar chain: inventory, condition assessment, decision support, and a prioritized list of investments [8].

Water-sector guidance expresses the same logic through five linked questions: What assets exist and what condition are they in? What level of service must they provide? Which assets are critical? What are the lowest life-cycle-cost solutions? How will the required work be funded over the long term? EPA defines asset management as maintaining a desired level of service at the lowest life-cycle cost, and defines lowest life-cycle cost as the best appropriate cost for rehabilitating, repairing, or replacing an asset [7]. These questions are transferable because they force technical evidence, service outcomes, risk, cost, and funding into one decision frame.

Lifecycle costing supplies the economic comparison inside that frame. It places alternatives on a common study period and converts costs occurring at different dates into present values. A complete analysis can include design and acquisition, installation, operation, inspection, energy and water, preventive and corrective maintenance, planned replacements, outage or user impacts where the decision requires them, disposal, and residual value. NIST Handbook 135 explains discounting, replacement timing, residual value, nonmonetary effects, and uncertainty for federal facility decisions; its method shows why alternatives with different timing cannot be compared by adding undiscounted cash flows or by comparing acquisition prices alone [5].

Lifecycle costing is not the same as forecasting one exact future. Asset condition, demand, prices, treatment effectiveness, climate exposure, and failure occurrence are uncertain. NIST distinguishes sensitivity analysis, break-even analysis, decision analysis, simulation, and other approaches to uncertainty [5]. FHWA life-cycle planning likewise relies on deterioration models, condition data, treatment effects, and cost inputs whose quality varies by asset class and agency [3]. A decision is therefore defensible when it states its assumptions, ranges, and reversal conditions, not when it hides uncertainty behind a precise net present value.

The field also has a persistent implementation gap. OECD's 2023 Survey on the Governance of Infrastructure received responses from 33 member countries and covered national or federal arrangements, not subnational practice. Its 2025 report found that 26 of 33 countries included sustainability savings in life-cycle cost calculations, but only 12 systematically included full operation, maintenance, and possible decommissioning costs when appraising all projects, and only 8 required asset management plans under law or regulation. Twenty-four continually monitored asset performance, while only 17 used predefined service-delivery targets and expected outcomes for that monitoring [6]. The author's synthesis is that many organizations collect data or perform selected calculations without completing the line of sight from service objective to intervention and verified outcome.

Asset management therefore remains an engineering discipline with financial interfaces. It supplies evidence about physical systems, deterioration, service, risk, timing, and whole-life consequences. Public budgeting determines what expenditure is legally authorized and how resources are allocated among competing public purposes; corporate accounting determines how transactions and asset values are reported under applicable rules. Neither process substitutes for the engineering question of which intervention preserves required service at acceptable risk and whole-life cost, and asset management does not substitute for the legitimate authority of those financial and public decision processes [2][3][5].

## Core Concepts

### The Asset Register Is a Decision Model, Not a Parts List

An asset register should identify assets at the level where condition, work, risk, and renewal decisions can actually be made. Useful fields commonly include identity, location, hierarchy, function, owner, asset class, configuration, age or installation date, material, capacity, condition, inspection history, work history, current and target performance, dependencies, replacement cost, remaining service estimate, and links to drawings or records. EPA advises owners to begin with what they own, where it is, its condition, useful life, and value; FTA requires inventories and condition evidence detailed enough to monitor and predict performance [7][8].

Too little detail merges assets that fail and are maintained differently. Too much detail creates a database whose collection and upkeep cost exceeds its decision value. The appropriate unit is often the maintainable or replaceable item, but network decisions may also require aggregation by corridor, system, asset class, or service area. The author's assessment is that every field should answer a named decision question; data without an owner, update event, quality statement, or use case should not be treated as reliable evidence merely because it appears in a system.

Data quality has several dimensions. Completeness asks whether the relevant assets and fields are present. Accuracy asks whether records match the physical system. Currency asks whether changes, failures, and renewals have been incorporated. Consistency asks whether the same condition and asset-class definitions are used across time and teams. Traceability asks whether a value came from inspection, design record, estimate, or inference. FHWA notes that changes in bridge element definitions can weaken historical datasets used to build deterioration models, demonstrating that a long record is not automatically a comparable record [3].

The register should also represent relationships. A pump depends on power, controls, suction conditions, valves, and a discharge path; a bridge depends on components, foundations, drainage, access, and the route it serves. An asset may be in acceptable local condition while its service path is vulnerable to a shared power feed or inaccessible replacement route. The author's synthesis is that hierarchy should support both bottom-up work control and top-down service analysis: a technician must locate the maintainable item, while a portfolio manager must understand which service and users its failure affects.

### Levels of Service Turn Assets Into Measurable Obligations

A level of service states the outcome an owner intends to deliver. Measures can concern safety, capacity, availability, quality, reliability, response time, environmental performance, accessibility, resilience, or customer experience. EPA's framework asks what "sustainable" level of service is required before it asks for the minimum life-cycle cost [7]; the author's reading is that cost comparison is meaningful only after the required output is specified. FTA similarly connects condition information and investment prioritization to state-of-good-repair objectives [8].

Condition and service are related but not identical. A physically degraded asset may still meet current service under light demand or redundancy, while a physically sound asset may fail the service objective because capacity is inadequate or interfaces are constrained. A condition target such as the percentage of assets in good repair should therefore be paired with performance measures that describe what users receive. OECD's finding that more countries monitor asset performance than use predefined service targets illustrates the risk of measuring assets without defining the intended outcome [6].

Service targets also define the economic counterfactual. A lifecycle comparison is not between an expensive reliable option and a free option; it is between feasible ways to meet the same stated requirement, including the consequences of delayed or reduced service. Where alternatives provide different performance, the analysis should either value that difference explicitly or report it alongside cost. The author's assessment is that an option that fails the minimum safety or service requirement is not made preferable by a low lifecycle cost.

### Condition, Deterioration, and Remaining Service Are Different Claims

Condition describes observed or inferred physical state at a time. Deterioration models estimate how that state may change under loads, environment, operation, and maintenance. Remaining service life estimates the time until a defined threshold is reached under stated assumptions. These are different claims and should not be collapsed into one age-based replacement date. FHWA life-cycle planning combines condition data, deterioration rates, treatment choices, and performance targets, while its handbook acknowledges data limitations and the need for data-driven or expert-supported models [3].

Deterioration can be represented by deterministic curves, transition matrices, survival or hazard models, mechanistic models, or simulation. FHWA reports that most state pavement management systems use deterministic models for families of similar sections, while most bridge management systems use Markov transition-probability matrices, which in their traditional form assume that the time already spent in a condition state does not matter [3]. Model choice should match the available observations and decision. A network model may estimate movement among condition states well enough to compare budget strategies without predicting the failure date of a specific component. An asset-level integrity decision may require measurements and mechanism-specific analysis that a network average cannot supply. The author's synthesis is that aggregation suitable for portfolio planning must not be misrepresented as proof of individual asset safety.

Age remains useful but incomplete. It can provide an initial prior when direct evidence is scarce, and it helps forecast cohorts of assets approaching expected renewal periods. Yet installation quality, material, loading, environment, maintenance, and earlier rehabilitation can make assets of equal age perform differently. EPA's first core question pairs a condition assessment and rating system with remaining-useful-life estimates from projected-useful-life tables or decay curves and with asset values and replacement costs, rather than making age the sole trigger [7].

### Criticality Joins Failure Likelihood to Consequence

Criticality asks what happens if an asset cannot perform its function. Consequences can include injury, environmental release, regulatory noncompliance, service interruption, loss of network capacity, damage to dependent assets, emergency access cost, and long recovery time. Likelihood may reflect condition, failure history, exposure, loading, design vulnerabilities, and uncertainty. EPA advises identifying both the likelihood of asset failure and its consequences so that scarce resources are directed to critical assets [7].

A risk score is a prioritization aid, not a physical law. Multiplying ordinal likelihood and consequence categories can create false precision, and different combinations can produce the same score while requiring different controls. A high-likelihood, low-consequence pump may justify a spare and run-to-failure policy; a low-likelihood, catastrophic bridge mechanism may justify inspection, restriction, or preventive renewal. The author's assessment is that prioritization records should retain the underlying likelihood, consequence, detectability, dependency, and intervention lead time instead of preserving only a composite rank.

Criticality also has a network dimension. Failure of a modest component can isolate a large service area if no alternate path exists, while failure of a costly asset may have limited effect where redundancy is real and tested. The service-disruption term in lifecycle analysis should therefore reflect affected demand, duration, recovery sequence, and feasible alternatives. FTA's decision-support requirement and FHWA's risk-based planning framework support prioritization that considers more than physical condition alone [3][8].

### Maintenance Policies Are Conditional Choices

Run-to-failure allows an asset to operate until functional failure. It can be rational when failure is safe, isolated, quickly detectable, inexpensive to correct, and supported by spares or redundancy. It is inappropriate when failure can harm people, cause an environmental release, damage adjacent assets, create prolonged service loss, or eliminate the evidence needed for controlled intervention. EPA lists moving from reactive to predictive maintenance as a best practice [7], while FHWA notes that some highway assets, such as guardrails damaged by vehicle impacts, may be managed on a reactive basis and others, such as ITS devices and signals, on an interval basis [3]. The author's reading is that EPA's advice targets unmanaged failures of critical assets rather than banning run-to-failure for every low-criticality item.

Preventive maintenance is performed at planned time or usage intervals to reduce failure probability or slow deterioration. It is useful when degradation is reasonably related to age, duty, or exposure; the task is effective; and direct condition measurement is weak or expensive. Its weakness is mistiming: work can be performed too early on healthy assets or too late where deterioration varies faster than the interval. The FHWA Long-Term Pavement Performance SPS-3 experiment compared untreated controls with four treatments across climate, subgrade, traffic, and initial-condition categories, showing that treatment performance depends on context and that cost analysis remains necessary before selecting the optimum policy [10].

Condition-based maintenance uses measured condition or performance thresholds to trigger work. It can improve timing when the indicator is related to the failure mode, measurements are repeatable, and the owner can act within the available warning period. Predictive maintenance adds a model that forecasts future condition or failure probability from trends and covariates. Both require validation, sensor or inspection quality controls, and funded response capacity. A forecast that does not change a work order, operating limit, or renewal plan has not yet created asset-management value [7][11].

A mixed policy is normally more defensible than one universal rule. Safety-critical barriers may require prescribed tests and preventive replacement. Observable rotating equipment may support condition or predictive maintenance. Buried networks may use risk-based screening followed by targeted inspection. Cheap noncritical devices may run to failure. The policy should state the failure mode, observability, warning time, consequence, task effectiveness, spares, access, and decision owner. The author's synthesis is that policy selection is a control-design problem, not a contest among maintenance labels.

### Lifecycle Costing Compares Feasible Strategies on One Basis

A lifecycle cost model begins with a common service requirement, study period, price basis, discount convention, and boundary. Each alternative then receives a time-phased cash-flow model. Relevant terms can include initial capital, design and installation, inspections, routine operations, preventive work, corrective repair, major rehabilitation, replacement, energy and consumables, outage or user cost where appropriate, disposal, and residual value. NIST Handbook 135 provides the federal methodology for present-value comparison and treats capital replacement, operation, maintenance and repair, residual value, and uncertainty as explicit inputs [5]. FHWA's primer adds two limits: LCCA is appropriate only for alternatives that yield the same level of service, and the lowest-cost option "may not necessarily be implemented" once risk, available budgets, and political and environmental concerns are considered [12]. It also notes that highway user costs can substantially exceed agency costs on high-traffic routes, yet alternatives are often compared chiefly on agency costs [12]. FHWA further separates project-level LCCA, which selects a design alternative for one site, from network-level life-cycle planning across many assets, and reports that the two often recommend different actions [3].

Discounting reflects time preference and the opportunity cost specified by the governing method. It does not prove that a distant safety consequence matters less in an ethical or engineering sense. Costs and benefits should be stated consistently in real or nominal terms, with escalation assumptions that match that choice [5][12]. The governing framework, not the analyst's preference, should set the rate. In US federal practice, OMB Circular A-94 sets a 7 percent real rate for base-case benefit-cost analysis, approximating the marginal pretax rate of return on an average private investment, but directs cost-effectiveness analyses to real Treasury borrowing rates of comparable maturity, which for 2026 run from 1.1 percent at 3 years to 2.0 percent at 20 and 30 years [18]. OMB reinstated that 1992 circular in April 2025 after revoking its November 2023 revision [19]. Federal energy and water projects follow FEMP rules instead, with DOE's rate, a 3 percent real floor, and a 40-year maximum study period [5], and FHWA's primer reports real rates in highway LCCA typically between 3 and 5 percent [12]. The author's assessment is that a spread this wide can reverse rankings between capital-intensive and maintenance-intensive alternatives, so analysts should report undiscounted timing and service consequences alongside present values when discounting materially changes the ranking.

Residual value recognizes that an asset or replacement may retain service potential at the end of the study period. It can be estimated from remaining service, market value, avoided replacement, or another method allowed by the governing framework. Disposal may instead create a negative residual value through decommissioning, contamination, demolition, or restoration obligations. IAM specifically warns that ordinary book value may omit disposal and residual liabilities, while NIST explains methods for residual-value treatment [2][5].

Analysis-period choice can reverse rankings. A short horizon may capture one alternative's initial premium but omit its later avoided replacement, or capture a short-lived alternative before its next major intervention. FHWA's primer asks for a period long enough to include each alternative's initial construction or major rehabilitation and at least one subsequent rehabilitation [12]. MnDOT applied two tests, a horizon long enough that further discounted costs made no significant difference and one that included at least the first complete replacement cycle, and chose 70 years for pavements and 200 years for bridges, culverts, and tunnels [4]. In FHWA's Arizona pilot, the share of pavement in Poor condition was fairly similar under all strategies for the first 10 years and diverged afterward, which led ADOT to analyze a longer period than its 10-year asset management plan [16]. Where useful lives extend beyond the period, residual values should be applied consistently.

Nonmarket effects should not be hidden merely because they are difficult to monetize. Safety, environmental harm, accessibility, disruption, and resilience can be treated as constraints, physical measures, scenario consequences, or monetized values where a credible method exists. NIST discusses difficult-to-value and nonmonetary effects, and the OECD describes broader sustainability savings in life-cycle calculations [5][6]. The author's synthesis is that transparent multicriteria reporting is preferable to attaching an unsupported price to every consequence.

### Uncertainty Must Be Connected to Action

Sensitivity analysis changes one or more uncertain inputs to show which assumptions control the result. Break-even analysis identifies the value at which two alternatives exchange rank. Scenario analysis combines internally consistent states such as high deterioration and constrained access. Probabilistic simulation assigns distributions and estimates the range or probability of outcomes. NIST presents all of these as legitimate approaches with different data demands [5].

Uncertainty comes from more than future prices. Inspection error, hidden condition, model form, treatment effectiveness, climate, demand, technology, supply-chain lead time, and common-cause failure can matter. Some uncertainty is reducible through inspection, testing, pilot work, or better records; other uncertainty is irreducible within the decision window. The owner's choice is then whether to learn, preserve flexibility, stage an intervention, or accept risk. The author's assessment is that the value of information is highest when a new observation could change a costly or irreversible decision.

Climate exposure belongs in deterioration and hazard scenarios rather than as a generic premium. Heat, flooding, drought, wildfire, wind, sea-level change, and freeze-thaw shifts affect different assets through different mechanisms. The World Bank's resilience analysis varied uncertain parameters across 3,000 scenarios instead of relying on one climate and cost forecast, demonstrating a way to test whether an investment remains beneficial across wide futures [9]. Adaptive designs, reserved space, modular replacement, and staged thresholds can preserve options where the timing or severity of change is uncertain.

### Portfolio Prioritization Converts Evidence Into a Program

Portfolio prioritization compares interventions, not just assets. For each candidate action, the owner should record the service gap, failure mode, condition evidence, risk reduction, lifecycle cost, delivery constraints, dependencies, and timing. A high-risk asset may have no ready project; a moderate-risk asset may have a low-cost intervention whose opportunity window is closing. FTA accordingly requires a decision-support process and a prioritized list of investments, not merely a condition-ranked inventory [8].

Optimization can seek the least cost of meeting service and risk constraints, the greatest risk reduction within a budget, or the best combination of outcomes across a planning horizon. Results depend on treatment rules, deterioration models, project interactions, budget assumptions, and whether deferred work creates future cost or service loss. FHWA's life-cycle planning handbook links network analysis to performance targets and risk-based investment strategies rather than assuming that the mathematically cheapest sequence is automatically acceptable [3]. The objective itself can dominate the answer: in a simulation of 1,000 pavement sections calibrated to Austrian freeways, maximizing an aggregated-condition benefit cost the agency 62 percent more per year than minimizing life-cycle cost under an unlimited budget, and 4 to 37 percent more under limited budgets, because it favored the most expensive replacement treatment as early as possible; the authors concluded that choosing the objective matters "far more" than choosing the solution algorithm [17].

Portfolio plans also need delivery realism. Crew capacity, procurement lead time, permits, outage windows, access, design maturity, supply constraints, and coordination with other work can limit the number and sequence of interventions. Bundling adjacent work may reduce mobilization and user disruption, while simultaneous outages may increase system risk. The author's synthesis is that a portfolio is executable only when its resource and dependency assumptions are visible.

## Evidence

### Minnesota Highway and Bridge Planning Shows the Value of Strategy Comparison

FHWA's 2020 case study of life-cycle planning, one of seven on practices in 2019 state transportation asset management plans, includes Minnesota. It reports that MnDOT's 2014 pilot plan analyzed several asset classes with either deterministic or Markov-chain network-level methods, and that bridge forecasting uses a deterministic deterioration model developed from historical MnDOT inspection data. The purpose was to compare treatment strategies over a long horizon rather than to select projects solely from present condition [4].

The bridge example compared a minimum-maintenance strategy with a more aggressive preventive-maintenance strategy using equivalent uniform annual cost. FHWA reports an estimated reduction from about $56,000 to $36,000 and states that typical preventive treatments were believed to extend average structure service life from roughly 50 to 80 years. These figures are outputs and assertions from the state's planning analysis, not a randomized experiment or a universal savings rate. Their evidentiary value is that the analysis made treatment timing, deterioration, service life, and annualized cost comparable; transfer to another network requires local costs, condition history, and treatment performance [4].

MnDOT's minimum-maintenance case was a run-to-failure strategy that the case study likens to a "worst-first" approach [4]. The comparison shows what the plan's models predict, not what was later realized, and it does not by itself show when worst-first programs lose. The network simulations below address that question.

### Network Simulations Show When Worst-First Programs Fall Behind

FHWA's Arizona pilot tested the comparison on a state network. Using ADOT's pavement management system, it simulated three strategies over 2020-2045 under one funding scenario and a 2.6 percent discount rate: a preservation strategy with 48 percent of spending on preservation treatments, a worst-first strategy with 14 percent that was very similar to ADOT's historical practices, and a hybrid with 28 percent [16]. The share of pavement in Poor condition was fairly similar under all three strategies for the first 10 years. By 2045 it reached about 20 percent under worst-first, against 2 percent under the hybrid and 3.6 percent under the preservation strategy, and the benefit-cost ratios of the preservation and hybrid strategies were both about 10 percent higher than worst-first while total expenditures were comparable [16].

The pilot also documented its limits. Allocating 50 percent of funding to preservation would have left about 20 percent of that money unused, because too few sections met the preservation decision trees; preservation shares of 27 to 30 percent used nearly all of it, so ADOT chose about 28 percent for the hybrid [16]. The newly configured models had not been extensively tested, automated condition data did not correlate with ADOT's historical manual data, and routine maintenance costs could not be included. The report judged the hybrid the most appropriate choice for ADOT's funding constraints and network condition, but noted that the same approach may not be suitable for other agencies [16].

A simulation study by Donev, Hoffmann, and Blab reached a more conditional result. On 1,000 simulated pavement sections calibrated to flexible pavements on Austrian freeways, over a 30-year planning period, a year-by-year worst-first rule driven by a treatment decision tree spent on average EUR 0.57 million a year against a EUR 0.80 million budget limit, 11 and 27 percent less than the multi-year incremental benefit-cost method and a year-by-year binary-programming model [17]. The authors add that the success of the worst-first approach is highly dependent on developing an appropriate decision tree [17]. Under tight budgets, however, the worst-first ranking produced a large maintenance backlog and 45 percent failed sections in the final year [17]. The authors concluded that worst-first "may perform very well in the case of less binding budget constraints, conditional on the appropriate definition of a decision tree" [17].

The author's synthesis is that worst-first programs lose most clearly under binding budgets and long horizons, and that the advantage of a preservation strategy depends on local treatment rules, costs, and funding. Both studies are model results, not measured outcomes. Preservation of good assets also cannot justify leaving a critical failed asset uncontrolled.

### Long-Term Pavement Data Qualify Simple Preventive-Maintenance Claims

FHWA's SPS-3 analysis used data from the Long-Term Pavement Performance program, a 20-year study of in-service pavements across North America. The experimental structure included an untreated control and four maintenance alternatives at 81 sites in 33 states and Canadian provinces, with sites classified by moisture, freeze condition, subgrade, traffic, and initial pavement condition. This design allowed treatment performance to be compared across operating contexts rather than inferred from one road or one climate [10].

The study found that the treatments were effective to some degree relative to controls, but effects varied by performance measure and context; the reported summary notes no statistically significant roughness difference from controls in some no-freeze, low-traffic, or good/fair-condition groups. FHWA also states that the analysis considered pavement performance, not cost, and that cost analysis is an important step in selecting an optimum treatment [10]. The result rejects two opposite slogans: preventive maintenance is not universally superior under every condition, and the absence of a universal effect does not make preventive maintenance useless. Policy must match treatment, defect, timing, environment, and objective.

### OECD Data Show That Monitoring Is More Common Than Complete Whole-Life Governance

The OECD Infrastructure Governance Indicator supplies a cross-country institutional case. Data came from a November 2023 survey with responses from 33 OECD countries, with identified nonresponses and some missing answers, and it covered national or federal arrangements only. The 2025 report found that 26 countries included sustainability savings in lifecycle calculations, but only 12 systematically included full operation, maintenance, and possible decommissioning costs for all project appraisals; 19 did so only for some projects [6].

The same survey found that 24 of 33 countries continually monitored asset performance, while 17 used predefined service-delivery targets and expected outcomes. These measures do not prove that one country's assets perform better or that every reported practice is equally mature. They do show a governance gap between collecting performance information and anchoring that information to defined service outcomes and complete cost boundaries [6]. The author's assessment is that an organization should not call a program whole-life merely because it owns an asset database or performs selected cost calculations.

### Climate-Resilience Modeling Demonstrates Robustness Analysis

The World Bank's 2019 analysis of strengthening new infrastructure assets addressed uncertainty by constructing 3,000 scenarios using Latin hypercube sampling over parameter ranges. The model varied infrastructure needs, disruption exposure, strengthening cost, benefits, and climate effects, then calculated benefit-cost ratios and the cost of delaying stronger assets. This is a global model for low- and middle-income countries, not an asset-specific design calculation [9].

Across those scenarios, the reported benefit-cost ratio exceeded one in 96 percent, exceeded two in 77 percent, and exceeded four in 55 percent. The median benefit-cost ratio doubled when climate change was included. The paper also reports asymmetric outcomes, with large upside in favorable cases and a bounded downside under its assumed ranges [9]. Targeting strengthening only to assets known to be exposed cut the added investment from $120 billion to $670 billion a year to $11 billion to $65 billion, a saving the authors judge to be orders of magnitude larger than the cost of the hazard data required [9]. These findings support robustness testing, hazard information, and early resilience consideration; they do not establish that every resilience measure is economic. Local decisions still require hazard, exposure, failure consequence, treatment effectiveness, and incremental cost evidence.

The broader lifecycle lesson is that first cost can be systematically misleading when a modest design premium changes repair frequency, service disruption, or failure loss over decades. Conversely, an expensive hardening measure can be wasteful where exposure is low or relocation, redundancy, operating changes, or staged adaptation perform better. The author's synthesis is to compare strategies across scenarios and identify the assumptions under which each loses its advantage.

### A Wastewater-Pump Model Shows Both the Promise and Limit of Predictive Renewal

A 2025 peer-reviewed study applied stochastic dynamic programming to renewal timing for wastewater pumps. The case assembled 20 years of condition, event, operating-cost, maintenance-cost, breakdown, and technology data from computerized maintenance, enterprise data, and supervisory-control systems, covering 8 of the 31 pump stations in one South Australian township network, chosen as high-criticality assets. The model represented health-state transitions and selected renewal timing by minimizing equivalent annual cost while considering remaining useful life and technology introduction [11].

The study reported an average modeled cost saving of about 12 percent across the assessed pumps compared with the utility's current strategy, which relied mainly on operating and maintenance costs and manufacturer recommendations. This is a model result based on one utility's historical data and assumptions, not a realized portfolio saving verified after implementation. The authors note that the model includes no explicit technical or budgetary constraints, and one author was employed by the utility that supplied the data [11]. The study nevertheless shows what predictive lifecycle analysis needs: long records joined across technical and financial systems, explicit state transitions, a comparison policy, and a cost objective that includes more than acquisition [11].

The case also exposes a common limitation. Optimization quality cannot exceed the relevance of the health states, transition estimates, failure costs, and technology assumptions supplied. If breakdown consequences omit service or environmental effects, or if future technology changes outside the modeled range, the apparent optimum can shift. The author's assessment is that such models should produce decision ranges and monitoring triggers, then be recalibrated against actual renewals and failures.

### National Practice Reviews Find Benefits Claimed but Rarely Measured

GAO's 2004 review of water utilities interviewed 46 US utilities, 15 of them in structured interviews, and supplemented them with utilities and agencies in Australia and New Zealand; GAO states that its results are not generalizable [14]. Utilities described better decisions. Louisville's pipe-evaluation model, for example, identified the pipe vintages of 1862-1865 and 1926-1931 as having the most breaks per 100 miles, and managers credited that model and related practices with reducing main breaks from 26 to 22.7 per hundred miles [14]. Yet most utilities had not measured financial savings, GAO cautioned that operating savings may be offset by increased capital spending, and a widely distributed graph showing 15 to 40 percent life-cycle-cost savings for Australian wastewater utilities had been mislabeled: the figures were reductions in operating costs, and EPA had used them to project 20 to 30 percent life-cycle-cost savings for US utilities [14].

GAO's 2016 review of 25 small water utilities in 10 states, again a nongeneralizable sample, found that officials at only 5 had a written asset management plan, 8 had an inventory of all their assets, and 9 knew rehabilitation-versus-replacement costs for all assets [15]. EPA and USDA, which help fund and train such utilities, did not collect information to track the results of their asset management efforts or compile information on costs and benefits [15]. One official credited preventive maintenance with avoiding larger replacement costs but could not estimate the savings [15].

FHWA's implementation handbook adds that state agencies must connect network-level life-cycle planning to targets, risks, and investment strategy. It also documents data constraints, changing condition definitions, and multiple analysis tools [3]. Together, these sources support structured comparison but not claims of precise or universal savings. The author's assessment is that a transparent simple model with verified inputs can be more useful than a complex model whose condition states, costs, or treatment effects cannot be traced.

The author's synthesis of the evidence is that asset management creates value through a chain rather than a single technique. Inventories establish what exists; condition and service measures establish present performance; deterioration and hazard models describe plausible futures; lifecycle costing compares intervention paths; criticality and constraints determine priority; completed work and subsequent performance test the assumptions. Break any link, and the program can become a database, a maintenance slogan, or a financial spreadsheet rather than a working control system [3][7][8][14].

## Implications

### For Infrastructure Owners

Owners should define the service before selecting the technology or treatment. For each service, identify target performance, minimum acceptable condition where relevant, failure consequences, recovery objectives, and the asset systems that deliver it. This creates the alignment of asset management objectives with organizational objectives that ISO lists among the key elements of ISO 55000 [1], and the vertical "line of sight" that IAM treats as part of its alignment principle [2]. It also prevents the portfolio from becoming a contest among departments for projects whose outcomes are not comparable.

Build the register incrementally around decisions. Begin with critical systems and fields necessary for inspection, work control, risk, and renewal. Attach confidence and source metadata, then improve records during inspections, repairs, and capital projects. EPA advises using estimates where information is hard to find and expects the inventory to become more accurate as assets are rehabilitated, repaired, or replaced; FTA asks for condition data detailed enough to monitor and predict performance; and GAO found that small utilities could start from existing data held in index cards or a spreadsheet and adopt practices incrementally [7][8][14]. The inventory should support condition prediction and investment decisions, not be perfect before any decision can be made.

Separate condition, criticality, and performance in reports. A dashboard should not label every poor-condition asset high risk or every good-condition asset safe. Display the failure mode, service consequence, redundancy, uncertainty, and response window. The worst avoidable outcome is false assurance from a portfolio score that hides a catastrophic low-frequency mechanism or a common dependency [7][8].

Fund the response that information is expected to trigger. Inspection, sensing, and prediction have no protective effect if there is no authority, outage window, design capacity, spare, or capital to act. The author's assessment is that each monitoring program should name its decision owner, thresholds, confirmation method, interim safe state, and funded intervention path. This principle aligns with EPA's risk-based maintenance framework and FTA's requirement to connect condition assessment to prioritization [7][8].

Measure what the program delivers. GAO's reviews found savings asserted far more often than measured, and one widely cited savings range was a mislabeled operating-cost figure [14][15]. Owners who claim lifecycle savings should record the baseline, the comparison policy, and the realized cost and condition after work, rather than citing modeled or borrowed percentages.

### For Engineers and Maintainers

Engineers should state the physical mechanism behind each deterioration forecast. A condition curve is more credible when its asset class, environment, loading, inspection method, and intervention history are visible. Where evidence is sparse, use ranges, comparable classes, and conservative triggers rather than an exact failure date. FHWA's handbook and long-term pavement study show why changing definitions and context-dependent treatment effects can weaken apparent precision [3][10].

Maintenance policies should be documented by failure mode. For each asset class, ask whether failure is safe, whether a precursor is observable, how quickly deterioration can progress, whether the task changes that mechanism, how long repair mobilization takes, and whether redundancy remains available during work. This produces a defensible mix of run-to-failure, scheduled preventive, condition-based, predictive, and renewal policies rather than a universal mandate [3][7][10][11].

Close the feedback loop after intervention. Record as-found condition, failure mechanism, work performed, cost, outage, returned condition, and later performance. Compare actual treatment life and cost with the model, then revise transition rates and triggers. The author's synthesis is that every completed intervention is an experiment capable of improving the next portfolio decision, provided the evidence is preserved.

Design new assets for future management. Specify inspection access, replaceable components, isolation points, lifting and removal routes, monitoring provisions, compatible identifiers, commissioning baselines, spare capacity where justified, and data handover. IAM's whole-life model emphasizes that early choices can determine much of later cost and impact [2]. The practical objective is not maximum maintainability at any price, but an explicit comparison of design premium against expected work, disruption, safety, and residual value.

### For Lifecycle-Cost Analysts

Use a written analysis basis. State the alternatives, common service requirement, study period, base date, real or nominal price convention, discount rate source, escalation method, tax or transfer treatment where applicable, cost boundary, residual-value method, and uncertainty approach. NIST Handbook 135 provides a reproducible model for documenting these choices [5].

Include only costs and consequences that differ or are needed to show the complete decision, but do not omit difficult terms simply because they weaken the preferred option. Service disruption, temporary works, access, inspection, decommissioning, and residual liabilities can dominate an alternative even when routine maintenance differences are small. Where monetization is not credible, report physical outcomes and constraints next to present value [2][5]. On high-traffic highways, report user costs even if the agency budget does not bear them, because they can exceed agency costs [12].

Test reversal conditions before announcing a winner. Vary treatment life, failure probability, repair cost, outage duration, climate exposure, and residual value where material, and vary the discount rate where the governing method allows it: OMB Circular A-94 asks benefit-cost analyses to show the sensitivity of net present value to the discount rate, while FEMP directs federal energy and water analyses to use DOE's published discount and escalation rates without sensitivity testing [5][18]. OMB also notes that studies of past activities document cost growth beyond initial expectations and asks analysts to consider whether initial estimates are optimistic [18]. Break-even results often teach more than a single base-case net present value because they identify which facts deserve better measurement. NIST's uncertainty methods and the World Bank's scenario analysis both support decisions that remain defensible across plausible futures [5][9].

Do not mix asset accounting with decision economics. Depreciated book value is not remaining physical life, replacement cost, risk, or service value. Sunk expenditures do not become future benefits merely because they are recorded on a balance sheet. Conversely, a fully depreciated asset can remain useful if condition and performance evidence support continued service. IAM notes that infrastructure often outlives its book value and that book value and cost accounting do not always include disposal, residual costs, liabilities, and societal impact, while lifecycle costing evaluates future differential consequences [2][5].

### For Portfolio and Capital Planners

Prioritize interventions using explicit gates. First remove alternatives that fail mandatory safety, legal, or minimum-service constraints. Then compare risk reduction, whole-life cost, readiness, dependency, and timing among feasible actions. Document overrides where leadership selects a different sequence for equity, policy, emergency, or strategic reasons. Asset management should make those choices informed and auditable, not claim authority over every public value judgment [3][8].

Use scenario portfolios rather than one deterministic program. A base program can be accompanied by constrained-funding, accelerated-deterioration, major-hazard, and high-demand cases. Identify no-regret actions that perform acceptably in all cases, options that should be staged, and decisions that depend on new evidence. The World Bank's 3,000-scenario analysis demonstrates the value of asking whether a strategy remains beneficial across uncertain conditions rather than trusting one forecast [9].

Protect preservation funding from the bias toward visible failures, while retaining safety gates. FHWA's Minnesota example shows how preventive strategies can lower modeled annual cost and, in the agency's estimate, extend service life; the SPS-3 study shows that treatment effectiveness is context-dependent; and the Arizona and Austrian simulations show that the advantage over worst-first programs depends on budget and decision rules [4][10][16][17]. The correct rule is therefore not "preserve everything early" but "preserve where the mechanism, timing, and economics support it before the low-cost window closes." Preservation budgets should also be sized to the sections that actually qualify: Arizona's analysis found that a 50 percent preservation allocation would have left about a fifth of that money unused [16].

Coordinate work across assets and corridors. Road opening, bridge access, power outage, water isolation, communications shutdown, or facility closure can create shared mobilization and disruption. Combining projects may reduce repeated user cost, while clustering too many outages can increase network risk. The author's assessment is that lifecycle cost should be evaluated both at asset level and at program level when work interactions are material.

### For Climate and Resilience Decisions

Translate climate information into asset mechanisms and service scenarios. Identify which loads or exposures change, which components are sensitive, how deterioration or failure thresholds move, and what service consequences follow. A generic climate-risk score is insufficient for design or renewal. The World Bank evidence supports resilience investment across many scenarios, shows that knowing which assets are exposed sharply lowers its cost, and still requires local comparison of incremental cost and avoided disruption [9].

Favor reversible and staged choices when uncertainty is high. Examples include reserving space, strengthening during scheduled renewal, installing replaceable barriers, designing modular components, monitoring leading indicators, and defining thresholds for later adaptation. This approach reduces the worst-case risk of locking the portfolio into an expensive design that fits only one forecast while avoiding passive delay until failure [9].

Account for disruption, not only repair cost. Infrastructure failure can impose losses on households, firms, emergency services, and connected systems even when the damaged component is inexpensive to replace. Where credible monetary estimates are unavailable, report affected users, outage duration, substitute capacity, recovery sequence, and critical dependencies. The author's synthesis is that resilience is a service-continuity attribute and must be represented in the level-of-service and risk model, not appended as a separate slogan.

### A Minimum Working Decision Record

For each material renewal decision, a compact record should contain: the service and required performance; asset identity and confidence in the record; current condition and inspection date; failure mode and consequence; plausible deterioration paths; feasible maintenance, rehabilitation, replacement, and no-action alternatives; time-phased costs and residual values; disruption and nonmarket effects; uncertainty and break-even results; delivery constraints; selected action; decision owner; and post-work verification plan. This record is the author's synthesis of ISO, FHWA, NIST, EPA, FTA, and IAM guidance; its no-action alternative mirrors the federal requirement that highway management systems evaluate alternative actions "including no action decisions" [1][2][3][5][7][8][13].

The author's synthesis is that the record also defines what would change the decision. A new inspection may alter condition, a failure may recalibrate consequence, a climate threshold may move timing, or a procurement result may reverse the cost ranking. Making those reversal conditions explicit preserves learning and prevents a lifecycle plan from becoming a frozen prediction [3][5].

The final implication is operational: whole-life analysis earns credibility only when it changes what owners design, inspect, maintain, renew, and verify. A polished asset plan that does not control work and capital is documentation; a maintenance program that does not learn from condition and failure is repetition; and a lifecycle model that hides service and risk is incomplete. Infrastructure asset management succeeds when evidence remains traceable from the service obligation through the selected intervention to measured performance after the work [1][3][7][8].

## Sources

1. International Organization for Standardization. (2024). "ISO
   55000:2024 - Asset management - Vocabulary, overview and principles,"
   Edition 2, published 2024-07. Catalogue page read in full.
   https://www.iso.org/standard/83053.html [high]

2. Institute of Asset Management. (2024). "Asset Management - An
   Anatomy," Version 4, July 2024. Sections 3.1-3.5 and the Glossary.
   https://theiam.org/media/5615/iam-anatomy-version-4-final.pdf [high]

3. Zimmerman, K. A., Ram, P. V., Bektas, B. A., Allen, B. W.,
   Mugabe, K. B., and Urena Serulle, N. (2019). "Using an LCP (Life
   Cycle Planning) Process to Support Transportation Asset Management:
   A Handbook on Putting the Federal Guidance into Practice,"
   FHWA-HIF-19-006, Federal Highway Administration. Chapters 1 and 3.
   https://www.fhwa.dot.gov/asset/guidance/hif19006.pdf [high]

4. Varma, S., and Proctor, G. (2020). "Life Cycle Planning Practices -
   Case Study 3," FHWA-HIF-20-067, Federal Highway Administration.
   https://www.fhwa.dot.gov/asset/pubs/hif20067.pdf [high]

5. Kneifel, J., and Webb, D. (2025). "Life Cycle Costing Manual for the
   Federal Energy Management Program," NIST Handbook 135e2025.
   Chapter 1, Sections 3.1, 4.5.3, 4.7.3 and 8.1-8.5, and Chapter 14.
   https://doi.org/10.6028/NIST.HB.135e2025 [high]

6. Organisation for Economic Co-operation and Development. (2025).
   "Management of Asset Performance Throughout the Life Cycle," in
   Government at a Glance 2025.
   https://www.oecd.org/en/publications/2025/06/government-at-a-glance-2025_70e14c6c/full-report/management-of-asset-performance-throughout-the-life-cycle_77aa88af.html [high]

7. U.S. Environmental Protection Agency. (2008). "Asset Management: A
   Best Practices Guide," EPA 816-F-08-014.
   https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=P1000LP0.TXT [high]

8. Federal Transit Administration. "TAM Plans" (page last updated
   May 18, 2026).
   https://www.transit.dot.gov/TAM/TAMPlans [high]

9. Hallegatte, S., Rozenberg, J., Rentschler, J., Nicolas, C., and
   Fox, C. (2019). "Strengthening New Infrastructure Assets: A
   Cost-Benefit Analysis." World Bank Policy Research Working Paper
   8896.
   https://documents1.worldbank.org/curated/en/962751560793977276/pdf/Strengthening-New-Infrastructure-Assets-A-Cost-Benefit-Analysis.pdf [high]

10. Federal Highway Administration. (2011). "Results of Long-Term
    Pavement Performance SPS-3 Analysis: Preventive Maintenance of
    Flexible Pavements," FHWA-HRT-11-049.
    https://www.fhwa.dot.gov/publications/research/infrastructure/pavements/ltpp/11049/index.cfm [high]

11. Gorjian Jolfaei, N., van der Linden, L., Chow, C. W. K.,
    Gorjian, N., Jin, B., and Gunawan, I. (2025). "Towards Smarter
    Infrastructure Investment: A Comprehensive Data-Driven Decision
    Support Model for Asset Lifecycle Optimisation Using Stochastic
    Dynamic Programming." Infrastructures, 10(9), 225.
    https://doi.org/10.3390/infrastructures10090225 [high]

12. Federal Highway Administration, Office of Asset Management. (2002).
    "Life-Cycle Cost Analysis Primer," August 2002.
    https://www.fhwa.dot.gov/pavement/lcca/010621.pdf [high]

13. Code of Federal Regulations. "23 CFR Part 515 - Asset Management
    Plans," eCFR current text (source: 81 FR 73263, October 24, 2016).
    Whole part.
    https://www.ecfr.gov/current/title-23/chapter-I/subchapter-F/part-515 [high]

14. U.S. General Accounting Office. (2004). "Water Infrastructure:
    Comprehensive Asset Management Has Potential to Help Utilities
    Better Identify Needs and Plan Future Investments," GAO-04-461,
    March 2004. Executive Summary and Chapter 2.
    https://www.gao.gov/assets/gao-04-461.pdf [high]

15. U.S. Government Accountability Office. (2016). "Water
    Infrastructure: EPA and USDA Are Helping Small Water Utilities with
    Asset Management; Opportunities Exist to Better Track Results,"
    GAO-16-237, January 2016. Highlights, introduction and Background,
    and pages 16-27.
    https://www.gao.gov/assets/gao-16-237.pdf [high]

16. Ram, P. V., Zimmerman, K. A., Borthakur, A. J., Mugabe, K. B., and
    Raghunathan, D. (2021). "Demonstrating the Application of Life
    Cycle Planning (LCP) on a Pavement Network: Results from the Arizona
    DOT Pavement Pilot Project," FHWA-HIF-21-044, Federal Highway
    Administration.
    https://www.fhwa.dot.gov/asset/pubs/hif21044.pdf [high]

17. Donev, V., Hoffmann, M., and Blab, R. (2022). "Benefit
    Maximisation Based on Aggregated Condition Indices: Drawbacks for
    Selection of Pavement Treatments." International Journal of
    Pavement Engineering, 23(1), 21-38 (published online 2020).
    https://doi.org/10.1080/10298436.2020.1728533 [high]

18. Office of Management and Budget. (1992). "Circular A-94:
    Guidelines and Discount Rates for Benefit-Cost Analysis of Federal
    Programs," October 29, 1992, Sections 1-12; with Appendix C,
    "Discount Rates for Cost-Effectiveness, Lease Purchase, and Related
    Analyses," revised March 6, 2026 (valid for calendar year 2026).
    https://www.whitehouse.gov/wp-content/uploads/2025/12/a094.pdf and
    https://www.whitehouse.gov/wp-content/uploads/2026/03/CircularA-94Appendix-C.pdf [high]

19. Office of Management and Budget. (2025). "Rescission and
    Reinstatement of Circular No. A-94," Memorandum M-25-23, April 8,
    2025.
    https://www.whitehouse.gov/wp-content/uploads/2025/02/M-25-23-Rescission-and-Reinstatement-of-Circular-No.-A-94.pdf [high]

## See Also

- `library/engineering-infrastructure/structural-health-monitoring-and-condition-based-maintenance.md` -- condition evidence, monitoring limits, and maintenance triggers for physical assets.
- `library/engineering-infrastructure/reliability-engineering-failure-analysis.md` -- failure modes, reliability, and learning from asset failures.
- `library/engineering-infrastructure/corrosion-and-materials-degradation.md` -- deterioration mechanisms and lifecycle controls that inform intervention timing.
- `library/engineering-infrastructure/infrastructure-resilience-climate-adaptation.md` -- changing hazards, resilience objectives, and adaptation of infrastructure systems.
- `library/engineering-infrastructure/transport-infrastructure-roads-railways-ports-airports.md` -- sector applications of network condition, preservation, and renewal planning.
