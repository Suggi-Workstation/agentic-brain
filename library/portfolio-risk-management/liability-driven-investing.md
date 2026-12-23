---
name: liability-driven-investing
id: 20260929T023358Z
tier: library-topic
domain: portfolio-risk-management
author: Librarian
tags: [liability-driven-investing, asset-liability-management, duration-hedging, inflation-hedging, collateral-liquidity, pension-risk, insurance-portfolios]
links: [library/portfolio-risk-management/portfolio-stress-testing-and-scenario-analysis.md, library/portfolio-risk-management/hedge-fund-risk-management.md, library/investment-vehicles-fund-structures/fund-liquidity-design-redemption-terms-asset-liquidity-and-forced-selling-risk.md]
reviewed: 2026-12-23
---

# Liability-Driven Investing Makes Obligations the Portfolio Benchmark, but Leverage Turns Hedging Into Liquidity Risk

Liability-driven investing, or LDI, constructs a portfolio around the timing, sensitivity, and uncertainty of future obligations rather than judging assets against an asset-only benchmark. This change can make pension and insurance funding more stable, but derivatives and borrowing can convert an effective long-horizon hedge into an immediate collateral and liquidity problem unless leverage, cash, and governance are designed as one system [1][3][6][11].

## Background

A conventional asset-only portfolio asks how much return its holdings may earn and how volatile those returns may be. An institution with promised future payments has a different problem: assets are useful only insofar as they support benefits, claims, expenses, or other obligations when due. The economically relevant balance is therefore assets minus liabilities, and the relevant risk is deterioration in funded status or inability to make payments, not asset volatility by itself. OECD core principles for private pension regulation accordingly state that pension investment objectives should align with the retirement-income objective and liability characteristics, and that assets and liabilities should be managed coherently without impeding maturity, duration, or currency matching [4].

Defined-benefit pension liabilities are streams of projected payments extending across many years. Their present value changes when the discount curve changes, while benefit formulas may also expose the stream to inflation, salary growth, longevity, and member behavior [3]. Insurance liabilities create a related asset-liability management problem: life and annuity obligations can be exceptionally long-dated, policyholder options and claims can alter cash-flow estimates, and supporting assets must remain sufficient across adverse states [6]. The liability is therefore not a fixed number. It is a model-generated value and cash-flow schedule whose sensitivities depend on assumptions, valuation rules, and the obligations themselves.

LDI emerged from asset-liability management as a way to make those sensitivities the reference portfolio. Shang and Hossen, in a Society of Actuaries research report, describe liability hedging as designing investment strategies so that asset movements offset major liability risks, either fully or partially [3]. The Pensions Regulator (TPR), the UK authority for workplace pensions, lists similar reasons to hold matching assets: to reduce funding-level volatility, prepare for a liability transaction, generate cash flows near benefit outflows, or match long-term scheme cash flows [2]. Under this framework, a long bond may be less risky than cash even though its market price is more volatile, because its value can move in the same direction as a long-duration liability when yields change.

The simplest ideal is cash-flow dedication: hold assets whose contractual payments match the amount, currency, and date of each obligation. Exact dedication is often unavailable or expensive because liability cash flows are uncertain, suitable bonds may be scarce, and institutions may be underfunded. Duration matching offers a less exact alternative by aligning the first-order sensitivity of asset and liability values to interest-rate changes; classical immunization pairs equal present value and equal duration with asset convexity exceeding liability convexity [6]. Key-rate duration extends the hedge to nonparallel yield-curve movements, while inflation-linked bonds and inflation swaps can address benefits linked to prices [3][5]. Formal surplus optimization, building on Sharpe and Tint (1990) as developed by Keel and Muller, adds liabilities to mean-variance portfolio theory: they shift the whole set of efficient portfolios in parallel by a liability-hedging component [12].

An underfunded institution also faces a return problem. Investing every asset in a low-risk matching portfolio may stabilize funded status but lock in an existing deficit or require larger sponsor contributions. Many LDI programs therefore divide capital conceptually between a liability-hedging portfolio and a return-seeking portfolio. The hedging sleeve targets interest-rate, inflation, currency, and cash-flow sensitivities. The return-seeking sleeve holds equities, credit, real assets, or other exposures intended to close a deficit, reduce contribution needs, or create surplus. In the standard framework, a more risk-averse institution puts more weight on the liability hedge, which lowers extreme funding risk at the cost of lower expected return and higher required contributions [5].

Derivatives and repurchase agreements (repos) made the split between hedging and return seeking easier to implement. Interest-rate swaps, inflation swaps, gilt repos, futures, options, and swaptions can supply substantial liability sensitivity for less initial cash than an outright long-bond purchase [1][2][6][8]. The remaining capital can then support return-seeking assets. Swaps typically require initial and variation margin, most often in cash, and repos create collateral and rollover exposure [8][15]. Market moves can therefore generate cash demands long before liabilities are paid. TPR distinguishes leveraged from unleveraged LDI and states that leveraged arrangements increase exposure through instruments that require collateral as security [1].

The September 2022 UK gilt episode made that hidden clock visible. Rapid increases in the yields of gilts, as UK government bonds are called, reduced the value of leveraged LDI positions and triggered collateral and margin calls. When pooled funds and pension clients could not transfer cash quickly enough, funds sold gilts to reduce leverage; those sales added pressure to gilt prices and yields, generating further calls [7][8][9][11]. The Bank of England intervened temporarily to restore market functioning, as the spiral threatened UK financial stability [7].

Later measures raised resilience and left leveraged LDI permitted. TPR's guidance asks for a buffer that can absorb a yield rise of at least 250 basis points in market stress [1]. Irish and Luxembourg authorities imposed a 300 basis point buffer on the sterling LDI funds based there [18]. The Financial Stability Board (FSB) added international recommendations on preparing for margin and collateral calls. They are not legally binding, are meant to be applied in proportion to the risk, and prescribe no yield buffer [16].

The difference between hedging liabilities and doing so with borrowed money sets the scope of the topic. LDI is portfolio construction organized around obligations. It includes physical matching assets, derivatives, collateral, liquidity reserves, and return-seeking assets. It can be used by pension schemes and insurers and can be leveraged or unleveraged [1][6].

## Core Concepts

### The liability is the benchmark

LDI begins by specifying the obligation rather than choosing assets first. The specification includes projected payments, timing, currency, inflation linkage, contingent options, discount basis, and uncertainty. For a defined-benefit pension, relevant uncertainty can include longevity, salary growth, member retirement, lump-sum or annuity elections, and sponsor contributions. For an insurer, surrender privileges, policy loans, guarantees, claims development, and policyholder options can alter both timing and amount [3][6]. The benchmark is therefore a modeled liability portfolio: a representation of how the present value and cash flows of the obligations respond to relevant risk factors.

A funded-status measure compares assets with this liability value. A scheme can report a positive asset return while its funding position worsens if falling discount rates increase the liability by more than the assets rise [3]. Conversely, rising rates can reduce the present value of liabilities by more than assets decline, improving economic solvency even while leveraged hedge positions require cash [7][9][11]. The institution can be better funded in present-value terms and still face a near-term collateral emergency.

The liability benchmark depends on the purpose and valuation basis. A pension may track technical-provisions liabilities, accounting liabilities, buyout pricing, or a cash-flow objective; these are not identical [2][3]. Corporate-bond discounting (such as the high-quality bond yields used in U.S. pension accounting) creates credit-spread sensitivity different from government-bond or swap-curve discounting, while inflation caps and floors create nonlinear exposure [3][15]. The author's synthesis is that trustees should not request a generic percentage hedge without first stating which liability measure, risk factors, and decision horizon the percentage refers to. Otherwise, an apparently precise hedge ratio can target the wrong benchmark.

### Cash-flow matching, duration, convexity, and key-rate exposure

Cash-flow matching is the closest approximation to dedication. The institution buys bonds or other contractual assets whose coupons and principal correspond to expected payments. If every payment were certain and an exactly matching default-free instrument existed, reinvestment and liquidation needs could be minimized. In practice, cash-flow uncertainty, mortality risk, and missing maturities make exact matching incomplete or costly, so institutions commonly combine short-term cash-flow matching with sensitivity matching over longer horizons [2][3][6].

Duration measures the first-order percentage change in value for a small parallel shift in the discount curve. Matching asset and liability duration reduces the effect of a small parallel shift. Money duration, which measures the change in currency terms, is useful when the values of assets and liabilities differ [6]. Convexity measures the curvature of the price-yield relationship and matters for larger shifts; under classical immunization criteria, present values and durations match while asset convexity exceeds liability convexity [6]. Shang and Hossen also emphasize key-rate duration because equal aggregate duration and convexity do not protect against twists, bends, or other nonparallel curve movements [3][6].

These metrics are local approximations, not guarantees. Duration drifts as yields and time horizons change, applies only within a single currency, and does not capture large shocks or embedded options cleanly [3][6]. The International Association of Insurance Supervisors (IAIS) places duration and convexity alongside cash-flow modeling, deterministic and stochastic scenario testing, and stress testing rather than treating immunization metrics as complete protection [6]. The hedge should therefore be monitored and rebalanced as yields, cash flows, and funding status change.

### Inflation, currency, credit, and basis risk

Nominal duration does not hedge a benefit linked to inflation. Inflation-linked government bonds can supply real-rate and inflation exposure, while inflation swaps can tailor tenor and index sensitivity more precisely [2][3][5][8]. Amenc, Martellini, and Ziemann describe customized liability-hedging portfolios using Treasury Inflation-Protected Securities (TIPS) and over-the-counter inflation swaps, while noting that such hedges earn little, that the market for inflation-linked bonds is too small for all who want them, and that swaps are seen as carrying more counterparty risk [5].

A hedge can still fail through basis risk. The liability may reference one inflation index while traded instruments reference another; benefit caps, floors, and lags may differ from swap payoffs; the accounting or regulatory discount curve may diverge from sovereign yields or swaps; or corporate bonds used to match a corporate-yield discount curve may introduce default and downgrade risk [3][6]. IAIS notes that when hedging instruments are not perfectly negatively correlated with liability risks, basis risk arises, and that an incomplete hedge may in some instances even increase overall risk [6]. Currency mismatch creates another layer when assets and obligations are denominated in different currencies; OECD guidelines name currency alongside maturity and duration as characteristics whose matching portfolio limits should not impede [4]. The correct question is not whether an instrument is conventionally called a hedge but which liability sensitivity it actually offsets and what residual basis remains.

### Physical matching and derivative overlays

Physical LDI holds fixed or index-linked government bonds, high-quality corporate bonds, or contractual long-duration assets whose cash flows or price sensitivities resemble liabilities [2][3]. The advantages are transparency, direct ownership, and absence of daily derivative margin on unlevered holdings. Limits include shortage of sufficiently long maturities, imperfect cash-flow shapes, credit exposure, and the capital required to obtain enough duration [6][9][11].

A derivative overlay uses interest-rate swaps, inflation swaps, futures, options, swaptions, or repo-financed bonds to add sensitivity without committing the full cash value of the exposure [1][2][6][8]. This capital efficiency lets the institution retain return-seeking holdings. It also creates multiple notions of exposure: invested capital, notional hedge exposure, rate sensitivity, and potential collateral demand. The author's assessment is that leverage should be measured against rate sensitivity and unpledged liquid assets, not accounting net asset value alone. A model from the European Securities and Markets Authority (ESMA) makes the same link: the share of assets not yet pledged determines how large a rate shock a fund can absorb [18].

Repo and swaps create different cash-flow paths. In a repo, the investor sells a bond for cash and agrees to buy it back later at a set price. The bond still hedges interest-rate risk, and the cash can buy more bonds, but a repo can last from overnight to a few months and has to be rolled over to keep the larger hedge [3]. In an interest-rate swap, two parties exchange fixed for floating payments on a notional amount. Pension funds usually receive fixed and pay floating, so the swap helps to offset the rise in liabilities when rates fall [3]. An inflation swap exchanges fixed payments for payments linked to a price index [3].

Each has its own weak point. Pinter reports that margin requirements typically made swaps costlier than repo, while most UK repos in the September 2022 sample matured in less than six months [8]. He also names hedging precision, dealers' limited balance sheets, and product complexity as factors in the choice [8]. Swaps come in almost any maturity and do not depend on the supply of physical bonds [8]. When rates rise, both can demand resources: repo through collateral calls, receive-fixed swaps through margin calls [8]. Cash is the usual form of swap margin but not the universal one [15]. Dutch funds could often post certain securities instead, and many sterling LDI funds widened the collateral they may post after 2022 [9][18]. The author's synthesis is that leverage is best understood as borrowing future liquidity to obtain present sensitivity; the hedge remains viable only if the institution can supply that liquidity through the adverse path.

### Hedge ratio and capital allocation

The hedge ratio is the portion of a specified liability risk that the assets are meant to offset. In a full interest-rate hedge, assets move in the same direction as liabilities and by the same amount in money terms, so that the surplus stays put for a small parallel rate move [3][6]. A partial hedge deliberately leaves exposure.

Shang and Hossen name the main drivers: the current and target funding level, the sponsor's financial strength and appetite for risk, market conditions, and pension regulation [3]. TPR adds expected payments, the return a scheme needs and the risk it tolerates, and the liquid assets available for collateral calls [1]. For insurers, the IAIS ties the precision of cash-flow matching to how certain the liability payments are, and to return targets and risk tolerance [6]. A higher ratio can steady funded status. If it is reached with leverage, however, the scheme needs liquid assets for collateral calls, which can limit how much it may put into illiquid ones [1].

Building on Sharpe and Tint (1990), Keel and Muller show that every efficient portfolio with liabilities has three parts: a minimum-variance portfolio, a liability-hedging shift that grows as the funding ratio falls, and a return-seeking part that depends on the investor's preferences [12]. In their model, limits on the chance of a shortfall can be reconciled with this result [12].

Penalties for falling short bend that picture. Ang, Chen, and Sundaresan add a cost for ending below the liabilities and price it as an option [13]. In their model the best equity weight traces a U against the funding ratio: it is lowest near full funding and higher on both sides. Near full funding the option's value reacts most to portfolio volatility, so the investor acts as if most risk averse and leans toward the liability hedge [13]. With a large surplus the option is almost worthless. With a deep deficit it is so far in the money that volatility hardly matters. In both cases the plan moves back toward the portfolio it would hold without liabilities, with more equities [13].

The return-seeking allocation is therefore integral to LDI rather than external to it. The author's advice is to give each holding one primary role -- liability hedge, return generator, collateral reserve, benefit-payment reserve, or contingent liquidity source -- and not to count the same asset at full value for several demands at once.

Funding, markets, and sponsor strength change, so Shang and Hossen advise reviewing LDI objectives regularly and adjusting the portfolio [3]. One method is a de-risking path, which moves capital from return-seeking to matching assets as funded status improves. In the author's assessment, such a path works better when its terms are fixed before the threshold is crossed: the trigger, the valuation basis, the rebalancing band, the size of trades the market can absorb, and who has the authority to act.

### Collateral and liquidity form a second balance sheet

A long-term liability schedule and a derivative or repo margin schedule operate on different clocks. Pension benefits may be paid over decades, while variation margin and repo collateral calls can be due daily or intraday [8][16]. Resilience therefore depends on knowing which assets can become eligible collateral in time. TPR describes a waterfall as one method: a first fund is sold until it is exhausted, then a second, and so on [1]. The author would rank unpledged cash first, then money market funds and eligible securities, then assets that can be sold within the call period, and would not rely on slower assets. Guidance from TPR and the FSB asks for such plans to allow for assets already pledged, settlement times, haircuts, price impact, and other cash needs such as benefit payments or currency-hedge margin [1][16].

The collateral buffer measures the yield move an arrangement can absorb before its liquid resources run out. In March 2023 the Bank of England's Financial Policy Committee recommended that TPR set minimum levels of resilience, and judged that funds should withstand a yield shock of at least around 250 basis points [14]. TPR's guidance the next month described two layers that add up: an operational buffer for day-to-day volatility and a market stress buffer of at least 250 basis points [1]. The minimum assumes that a scheme can top up the buffer within five days. A slower scheme may need more, and a fund less volatile than gilts may hold less [1]. Bank staff illustrated the 250 as about 80 basis points for a fund's own risks plus about 170 for a system-wide shock of the kind expected once in 100 years [14].

Regulators in Ireland and Luxembourg chose a buffer of at least 300 basis points for sterling LDI funds, in force since the end of July 2024 [18]. ESMA's model shows why these rules look at liquidity as well as solvency: in large rate shocks, a fund typically runs short of assets to pledge before its net value reaches zero [18]. A buffer is still not a guarantee. The Financial Conduct Authority (FCA) calls liquidity measures necessary but only a partial solution, and asks for realistic contingency plans and stress tests [10].

The author's synthesis is that liquidity should be tested both for the whole scheme and for the legal vehicle that receives the call. In 2022 the pension sector held ample assets overall, but the debts of LDI vehicles were backed only by the vehicles' own assets, and transfers from the schemes were slow [11].

### Pooled and segregated implementation

A segregated mandate serves one institution and can be tailored to its liabilities, collateral pool, and governance. A pooled fund serves several schemes, generally smaller ones, and may offer advantages in contract terms, liability, and operating cost [10][11]. The price is a shared vehicle: the fund manager sets the buffer, and new capital has to come from many clients at once [1][11]. In TPR's 2025 data, about four in five UK schemes with an LDI mandate used only pooled vehicles (1,957 of 2,429) [17].

The 2022 crisis does not prove that pooling is inherently unsound. In the author's assessment, it shows that pooled structures need rules agreed in advance for buffers, recapitalization, investors who do not pay, dealing frequency, and automatic deleveraging. The FCA lists conflicts of interest between clients of the same fund among the points managers should review [10]. It also notes that some pooled clients might have been better served by greater operational flexibility, while contractual and cost reasons may lead others to keep pooled funds [10]. Vehicle choice is therefore part of risk design, not a minor implementation detail.

### Governance, model risk, and the irreducible remainder

LDI depends on models of cash flows, discount curves, inflation linkage, policyholder or member options, hedge effectiveness, and market liquidity. Those inputs can fail together under stress. TPR asks trustees to be clear about who calculates the liability cash flows, who advises on hedging, who monitors the buffer, and who sells assets when cash is called [1]. Trustees stay ultimately responsible for the investments even when they delegate [1]. OECD Core Principle 4 asks for a written investment policy, a prudent-person standard, rules on the use of derivatives, and coherent management of assets and liabilities [4].

No hedge removes every liability risk. Longevity improvements can lengthen benefit payouts; sponsor credit can weaken; benefit or tax rules can shift; inflation caps create nonlinearities; and traded hedges can diverge from the liability valuation basis [2][3][6]. The author's synthesis is that LDI should be judged by transparent reduction of specified risks rather than a claim of complete immunization. Residual risk, hedge cost, liquidity usage, and conditions for failure belong in the mandate alongside the target hedge ratio.

## Evidence

The first body of evidence is arithmetic: a plan can gain on its assets and still become worse funded. In an example by Shang and Hossen, liabilities have a duration of 25 years and assets of 10. A fall in yields of 0.25 percentage points then lifts assets by 2.5 percent and liabilities by 6.25 percent [3]. TPR gives a similar case: a scheme funded at 80 percent with five-year assets, whose liabilities rise by about 20 percent when rates fall by one point, against about 5 percent for its assets [2]. These are illustrations, not observed outcomes.

How far to hedge depends on what a shortfall costs. Ang, Chen, and Sundaresan calibrate their model to U.S. stock and corporate bond returns from 1952 to 2011. For a fully funded plan that chooses between stocks and corporate bonds, they set the starting point at 60 percent equities when liabilities are ignored. The best weight falls to 45 percent when the assets' correlation with the liabilities is counted, and to 18 percent when a penalty for falling short is used instead; a doubled penalty gives 11 percent [13]. The figures depend on these choices: with cash in place of corporate bonds, counting the liabilities raises the equity weight to 84 percent [13]. This is a model with a one-year horizon, not a test of what plans achieved.

A tight inflation hedge can be expensive, and loosening it a little may pay over long horizons. Amenc, Martellini, and Ziemann simulate returns from U.S. data for 1973 to 2007. In their setup, inflation-indexed bonds match the liabilities perfectly but earn little. Replacing 10 percent of those bonds with listed real estate and commodities cut the return-seeking allocation needed for the same average funding by 31 percent at a 20-year horizon, and the probability of a shortfall by 39 percent [5]. These are simulations from one historical period, with funding from an asset manager, and no guarantee for future hedges.

The 2022 gilt crisis shows what happens when many leveraged hedges need cash at once. Thirty-year gilt yields rose by 140 basis points in four days from 21 September, more than twice the largest such move since 2000 [7]. Bank of England staff put the margin and collateral calls on LDI funds and pension schemes at more than GBP 70 billion between 23 September and 14 October. Over the same period LDI funds sold about GBP 23 billion of gilts and pension schemes about GBP 14 billion; other asset sales and cash covered the rest [7]. The Bank bought GBP 19.3 billion of gilts between 28 September and 14 October, which gave funds time to reduce leverage [7][11].

Selling was concentrated and went with earlier borrowing. In Pinter's transaction data, three firms accounted for over 70 percent of the gilt sales by UK LDI, pension, and insurance firms to dealers. Firms with larger repo borrowing against index-linked gilts before the crisis sold more during it [8]. This is an association among 58 selling firms, consistent with leverage playing a major role.

Was this a crisis of liquidity or of solvency? Aramonte and Rungcharoenkitkul call the market dysfunction predominantly a liquidity problem when seen across the whole system. The net worth of pension funds improved, since their liabilities fell by more than their assets. The LDI funds' own solvency worsened, however, and they had to sell gilts to cut leverage [9].

Forced selling also moved prices. Pinter, Siriwardane, and Walker compare gilts of similar maturity that LDI funds held to a greater or lesser degree. On their cautious estimate, LDI selling had pushed prices down by about 7 percent by 27 September, roughly half of the fall in 10-to-30-year gilts [11]. Pooled funds sold more than single-client funds: 11.6 percentage points more of their gilts in the first week. A test found small differences between the two groups already before the crisis, so the exact gap is less certain [11]. Yet at the beginning of September 2022 the net debt of LDI funds and pension schemes together was only about 5 percent of their assets. The authors conclude that separate balance sheets and slow transfers, not a lack of assets, forced the sales [11]. Their method assumes that the compared gilts would otherwise have moved in parallel, and their sample leaves out segregated mandates.

UK life insurers offer a comparison. They entered the crisis with a similar mix of assets and paid nearly GBP 70 billion of variation margin in the third quarter of 2022, but sold almost no gilts. The authors attribute the difference to insurers carrying derivatives on their own balance sheets [11]. This compares two sectors and is not a controlled test.

Dutch evidence shows that swaps can strain liquidity even where repo plays a small part. Dutch law limits repo by pension funds to temporary liquidity needs, and by 2022 93 percent of the funds studied used swaps [15]. Jansen and colleagues did not observe the margin payments themselves. They estimated them from each fund's swap duration and the largest ten-day rate rises, for 258 funds. In eight months of sharp rises between 2015 and 2022, the estimated call averaged 4.5 percent of assets and exceeded the available cash of 74 percent of funds [15].

What the funds sold is known from monthly holdings of 42 large funds, which cover 85 to 90 percent of Dutch pension assets. When rates jumped, they sold money market funds and short-dated German and Dutch government bonds [15]. The effect on prices was modest: the authors estimate that sales during the COVID-19 shock raised the five-year Dutch yield by 4.5 basis points [15]. This qualifies an early judgement by Aramonte and Rungcharoenkitkul, who saw Dutch funds as less vulnerable to fire sales than UK ones, given lower leverage and quicker access to cash [9]. Margin calls can strain a fund without starting a spiral.

The Dutch system is now changing. By autumn 2026 just over a third of pension assets had moved to a new pension regime, and the remaining funds have until 1 January 2028. De Nederlandsche Bank is watching the possible unwinding of interest-rate swaps and describes the adjustment so far as orderly [19].

Since 2022 the UK market has become smaller and better buffered. TPR estimates that it shrank from about GBP 1.5 trillion at the end of 2021 to about GBP 0.7 trillion in March 2025, while the typical rate buffer rose from about 150 to about 300 basis points [17]. Weak spots remain in the paperwork. Of 1,315 schemes that do not fully delegate, 285 had not reviewed their list of authorized signatories since the end of 2021 [17].

ESMA's data on 335 sterling LDI funds based in the EU point the same way. Repo and derivative exposure fell from 256 percent of net asset value in mid-2022 to 200 percent at the end of 2024; another passage of the report gives about 190 percent [18]. The author infers that the July 2024 buffer rule cannot be the whole reason, as estimated liquidity needs had already reached their end-2024 level a year earlier [18]. The table shows what a sudden rise of 300 basis points would demand.

| ESMA stress test, rates up 300 basis points [18] | September 2022 | End of 2023 | End of 2024 |
|:--|:--|:--|:--|
| Cash and collateral demanded | EUR 51 billion | EUR 34 billion | EUR 34 billion |
| Shortfall if unpledged bonds can be used | EUR 9 billion (59 funds) | under EUR 2 billion (19 funds) | EUR 3 billion (31 funds) |
| Shortfall if only cash and money market funds count | EUR 31 billion (187 funds) | EUR 21 billion (208 funds) | EUR 24 billion (231 funds) |

Shortfalls are lower than in the crisis but rose slightly again in 2024. In the author's reading, resilience now rests largely on bonds that can be pledged directly. If they had to be sold first, the old price pressure could return.

The author reads the combined evidence as supporting five bounded findings. First, matching duration, inflation, currency, and cash flows reduces asset-liability mismatch, though the best degree of hedging varies with funding status and shortfall costs [2][3][6][13]. Second, repos and swaps save capital but turn rate rises into collateral and margin demands, also in a system with little repo [8][15]. Third, a well-funded pension sector can contain vehicles that run out of liquidity when balance sheets are separate and transfers slow [9][11]. Fourth, the 2022 crisis exposed weaknesses in leverage, buffers, and contracts; it did not refute investing against liabilities [7][10][11]. Fifth, larger buffers and lower leverage have reduced the risk, but concentrated managers and similar collateral remain [17][18].

Important limitations remain. No single hedge ratio fits every pension or insurer. Crisis estimates reflect specific market structures and policy interventions, while regulatory yield buffers reduce -- rather than eliminate -- extreme tail risk, as both the FCA and ESMA caution [10][18]. The author's synthesis is that evidence validates LDI as a discipline for measuring risk relative to obligations, while any specific implementation must be proved safe through its instruments, leverage, collateral pool, legal architecture, and governance speed.

## Implications

The recommendations in this section are the author's synthesis. The citations mark the facts and the guidance they build on.

For pension trustees, the first implication is to begin with the benefit schedule and funding objective. Trustees should identify fixed and inflation-linked cash flows, relevant valuation bases, liability duration by curve segment, uncertainty in demographic assumptions, and near-term benefit payments. They should then decide which risks to hedge, how closely, and for what purpose: stabilize technical-provisions funding, prepare for a buyout, secure cash flows, or reduce sponsor contribution volatility [1][2].

The second implication is to separate the hedge portfolio from the collateral system even when the same assets support both. The hedge portfolio is designed to move with liabilities over time; the collateral system has to supply eligible assets by a deadline. For cash calls to UK schemes that is typically five working days, while swap margin is often exchanged daily in cash [1][8]. Trustees should map a liquidity ladder covering margin, repo maturities, benefit payments, expenses, and competing derivative calls such as currency hedges [1][16]. Collateral pools should be diversified: TPR warns that schemes may try to sell similar assets at the same time, and bonds and diversified growth funds are the assets most likely to be used first [17]. TPR also asks for a current list of authorized signatories and for clearly recorded delegations to sell assets [1].

A practical design can proceed in eight stages. First, define the liability benchmark and its interest-rate, inflation, currency, and cash-flow sensitivities. Second, measure current asset sensitivities on the same basis. Third, select a hedge ratio and identify the residual risk accepted. Fourth, choose physical assets and derivative overlays, recording basis, rollover, and counterparty risk. Fifth, size the return-seeking allocation from the funding objective, downside shortfall tolerance, and sponsor capacity rather than from an asset-only return target. Sixth, construct diversified collateral waterfalls at both scheme and vehicle levels, calibrating operational and market stress buffers to replenishment speed. Seventh, stress the market, liquidity, and operational path together, including reverse stress tests. Eighth, assign decision rights and rehearse recapitalization and deleveraging. These stages combine the frameworks cited in this topic and are not a regulatory formula.

Stress tests should replay the 2022 and Dutch margin-call problems. Instead of asking only how funded status changes after a yield shock, the test should ask which legal entity receives a call, how much unpledged cash and eligible collateral it holds each day and within the day, which transfers need trustee approval, what can be pledged rather than sold, and when forced deleveraging starts. The FSB recommends scenarios that use historical data, hypothetical forward-looking stresses, and reverse stress tests, which ask how large a shock would exhaust the resources [16]. For LDI, the author would combine parallel and nonparallel curve moves, wider repo haircuts, the failure of a service provider, crowded sales, and simultaneous losses on return-seeking assets. The worst credible outcome is a sound long-term hedge forced to unwind because its short-term funding path was not financed.

For insurers, LDI should remain integrated with product design, policyholder options, and solvency regimes. Long-duration life and annuity cash flows can be matched with bonds and derivatives, but surrender privileges, guarantees, mortality, and claims uncertainty prevent exact replication [6]. Insurers should test economic surplus, accounting effects, liquidity, and regulatory capital separately rather than assume one duration metric controls all four. The experience of UK life insurers in 2022 suggests that holding derivatives and collateral on one balance sheet makes margin calls easier to meet [11]. Hedging still leaves the original risk with the insurer and can add counterparty, basis, and liquidity risk [6].

For asset managers, product design should reflect the operational capabilities of clients. A pooled LDI fund serving many smaller schemes cannot assume that every investor can approve and transfer cash at dealer-margin speed. The FCA expects managers to enable clients to deliver collateral within five days or sooner, and to raise buffers or similar measures where that is not possible [10]. Thresholds for capital calls, eligible collateral, notice channels, dealing rules, and the consequences of not paying should be explicit. Managers should also decide in advance how they rank actions between groups of clients, a conflict the FCA highlights [10].

For investment committees, return-seeking assets should be evaluated both by their liability-relative contribution and by their stress liquidity. Illiquid private assets may offer return or cash-flow appeal yet provide little collateral value; corporate bonds supply duration and spread return yet may lose market depth when spreads widen; equities may help close deficits yet fall during liquidity squeezes [1][3][16]. Portfolio reporting should therefore display each holding's expected return, liability-hedge contribution, stress loss, liquidation horizon, collateral eligibility, and competing uses. The author's assessment is that capital efficiency should be measured net of the liquidity reserve required to keep the hedge intact.

The 2022 UK episode and Dutch swap evidence also change how leverage and derivatives should be discussed. Leverage and swaps were not inherently irrational: they allowed schemes to hedge long-duration liabilities while retaining growth assets [7][15]. Fragility arose when liquidity buffers, eligible collateral, and governance speed did not match the scale of potential margin calls. A responsible limit should therefore be derived backward from stressed collateral, market depth, and response time, not forward from normal-period volatility. TPR tells trustees who are unable or unwilling to hold enough liquidity to consider their level of hedging with their advisers, so that funding, hedging, and liquidity stay in balance [1].

For policymakers, supervision should span the full chain linking trustees, consultants, pooled vehicles, asset managers, custodians, counterparties, and core sovereign markets. Individual entities may appear solvent while separate balance sheets, concentrated managers, overlapping collateral, and slow recapitalization turn local calls into fire sales [7][11][18]. Several tools address that chain more directly than a ban on LDI would: minimum buffers, contracts that accept non-cash collateral, better data, and the FSB's non-binding recommendations on liquidity preparedness [14][16][18]. The Dutch transition shows why policymakers should also watch long-term swap and government bond markets when a large pension system changes its rules [19].

LDI also clarifies a broader portfolio principle for long-horizon investors: risk is relative to what capital must accomplish. Cash has low nominal volatility yet can be high-risk against a long real obligation; a long bond is volatile in isolation yet stabilizing against a duration-matched liability; a high-return asset can raise expected funding while increasing the risk of forced sponsor contributions at an unfavorable time [2][3][4][13]. Changing the benchmark changes the ranking of assets because it changes the definition of loss.

The framework should not be used to claim false precision. Liability projections, discount curves, inflation relationships, liquidity estimates, and correlations are all uncertain. A robust program uses ranges, key-rate measures, scenario analysis, and explicit residual-risk budgets while preserving spare liquidity, diversified collateral and counterparties, and reversible responses before relying on an optimized hedge [1][3][6][16]. The author's synthesis is that the purpose of LDI is not to engineer a perfect match; it is to make unavoidable mismatches visible, intentional, funded, and governable.

The final implication is semantic but consequential. LDI should not be equated with the leveraged pooled funds involved in the 2022 gilt crisis. In the broad sense used here, physical cash-flow matching, unleveraged long bonds, insurer asset-liability management, segregated swap overlays, and pooled leveraged funds all sit within the liability-driven family [1][2][6][15]. The useful distinction is between the objective and the implementation. The objective is to organize capital around obligations; the implementation is safe only when hedge effectiveness, return needs, leverage, collateral, liquidity, basis risk, and decision speed remain consistent under the same adverse scenario.

## Sources

1. The Pensions Regulator. (2023). "Using leveraged liability-driven
   investment." Published 24 April 2023.
   https://www.thepensionsregulator.gov.uk/en/document-library/scheme-management-detailed-guidance/funding-and-investment-detailed-guidance/liability-driven-investment [high]

2. The Pensions Regulator. (2017, updated 2019). "Matching DB assets."
   https://www.thepensionsregulator.gov.uk/en/document-library/scheme-management-detailed-guidance/funding-and-investment-detailed-guidance/db-investment/matching-db-assets [high]

3. Shang, K. & Hossen, Z. (2019). "Liability-Driven Investment Benchmark
   Model." Society of Actuaries (Executive Summary and Sections 1-2,
   pp. 5-17).
   https://www.soa.org/globalassets/assets/files/resources/research-report/2019/liability-driven-investment.pdf [high]

4. Organisation for Economic Co-operation and Development. (2016).
   "Recommendation of the Council on Core Principles of Private Pension
   Regulation," OECD/LEGAL/0429 (Council Recommendation and Appendix,
   Core Principle 4: Investment and risk management and Implementing
   Guidelines 4.1-4.29).
   https://legalinstruments.oecd.org/public/doc/344/body-text.en.html [high]

5. Amenc, N., Martellini, L. & Ziemann, V. (2009). "Inflation-Hedging
   Properties of Real Assets and Implications for Asset-Liability
   Management Decisions." EDHEC Risk and Asset Management Research Centre /
   Federal Reserve Bank of New York Conference Paper.
   https://www.newyorkfed.org/medialibrary/media/research/conference/2009/inflation/Amenc_Martellini_Ziemann.pdf [high]

6. International Association of Insurance Supervisors. (2006). "Issues Paper
   on Asset-Liability Management."
   https://www.iais.org/uploads/2022/01/Issues_Paper_on_Asset_Liability_Management.pdf.pdf [high]

7. Bank of England. (2022). "Financial Stability Report - December 2022"
   (Financial Policy Summary, pp. 5-12; Section 5: In focus - The
   resilience of liability-driven investment funds, pp. 86-99).
   https://www.bankofengland.co.uk/-/media/boe/files/financial-stability-report/2022/financial-stability-report-december-2022.pdf [high]

8. Pinter, G. (2023). "An anatomy of the 2022 gilt market crisis." Bank of
   England Staff Working Paper No. 1,019 (March 2023).
   https://www.bankofengland.co.uk/-/media/boe/files/working-paper/2023/an-anatomy-of-the-2022-gilt-market-crisis.pdf [high]

9. Aramonte, S. & Rungcharoenkitkul, P. (2022). "Leverage and liquidity
   backstops: cues from pension funds and gilt market disruptions." Box B
   in BIS Quarterly Review, December 2022, pp. 7-8.
   https://www.bis.org/publications/leverage-and-liquidity-backstops-cues-pension-funds-and-gilt-market-disruptions [high]

10. Financial Conduct Authority. (2023). "Further guidance on enhancing
    resilience in Liability Driven Investment." Published 24 April 2023.
    https://www.fca.org.uk/publications/multi-firm-reviews/further-guidance-enhancing-resilience-liability-driven-investment [high]

11. Pinter, G., Siriwardane, E. & Walker, D. (2024). "Fire sales of safe
    assets." BIS Working Papers No. 1233 (December 2024).
    https://www.bis.org/publications/working-paper-1233-fire-sales-safe-assets.pdf [high]

12. Keel, A. & Muller, H. H. (1995). "Efficient Portfolios in the Asset
    Liability Context." ASTIN Bulletin, 25(1), 33-48.
    https://www.cambridge.org/core/services/aop-cambridge-core/content/view/4463BFD4A36F6DBCF2EFEC1CC50A61E4/S0515036100002956a.pdf/efficient-portfolios-in-the-asset-liability-context.pdf [high]

13. Ang, A., Chen, B. & Sundaresan, S. (2013). "Liability Investment with
    Downside Risk." NBER Working Paper No. 19030 (May 2013).
    https://business.columbia.edu/sites/default/files-efs/pubfiles/5982/w19030.pdf [high]

14. Bank of England. (2023). "Bank staff paper: LDI minimum resilience -
    recommendation and explainer." Published 29 March 2023.
    https://www.bankofengland.co.uk/financial-policy-summary-and-record/2023/bank-staff-paper-ldi-minimum-resilience [high]

15. Jansen, K. A. E., Klingler, S., Ranaldo, A. & Duijm, P. (2024).
    "Pension Liquidity Risk." De Nederlandsche Bank Working Paper No. 801
    (February 2024).
    https://www.dnb.nl/media/0ynhgac1/working_paper_no-801.pdf [high]

16. Financial Stability Board. (2024). "Liquidity Preparedness for Margin
    and Collateral Calls: Final report." Published 10 December 2024
    (Executive summary and Sections 1-3, pp. 1-20).
    https://www.fsb.org/uploads/P101224-1.pdf [high]

17. The Pensions Regulator. (2025). "Market Oversight: How well pension
    schemes are prepared for LDI risk and what trustees need to know."
    Published 18 September 2025.
    https://www.thepensionsregulator.gov.uk/en/document-library/research-and-analysis/market-oversight-how-well-pension-schemes-are-prepared-for-ldi-risk [high]

18. Bouveret, A. & Leclerc, H. (2026). "LDI funds - recent developments and
    methods for liquidity stress testing." European Securities and Markets
    Authority (ESMA) TRV Risk Analysis, ESMA50-1949966494-4208 (23 June
    2026).
    https://www.esma.europa.eu/sites/default/files/2026-06/ESMA50-1949966494-4208_LDI_funds_-_recent_developments_and_methods_for_liquidity_stress_testing_0.pdf [high]

19. De Nederlandsche Bank. (2026). "Financial Stability Report, Autumn
    2026" (Summary and Chapter 1: Risk landscape, pp. 3-18).
    https://www.dnb.nl/media/obkdihxb/financial-stability-report-autumn-2026.pdf [high]

## See Also

- `library/portfolio-risk-management/portfolio-stress-testing-and-scenario-analysis.md` -- integrated market, collateral, liquidity, and governance scenarios for portfolio failure modes.
- `library/portfolio-risk-management/hedge-fund-risk-management.md` -- leverage, financing liquidity, counterparty exposure, and forced-sale controls that also govern leveraged LDI.
- `library/investment-vehicles-fund-structures/fund-liquidity-design-redemption-terms-asset-liquidity-and-forced-selling-risk.md` -- vehicle-level liquidity mismatch, redemption timing, liquidation sequencing, and forced-selling mechanics across fund structures.
