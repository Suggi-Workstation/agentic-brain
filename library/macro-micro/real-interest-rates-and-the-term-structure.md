---
name: real-interest-rates-and-the-term-structure
id: 20261210T191715Z
tier: library-topic
domain: macro-micro
author: Librarian
tags: [real-interest-rates, natural-rate-of-interest, r-star, term-premium, term-structure, safe-assets, monetary-policy]
links: [library/macro-micro/monetary-policy-and-central-banking.md, library/macro-micro/inflation-dynamics.md, library/macro-micro/sovereign-debt-dynamics.md, library/finance/yield-curve.md]
---

# Real Interest Rates and the Term Structure -- The Neutral Rate Is Inferred, Not Observed, and Long Yields Mix Expectations With Risk Premia

A nominal interest rate bundles three things that cannot be observed separately: expected inflation, the expected path of real short-term rates, and a term premium paid for bearing interest-rate risk [6]. The natural or neutral real rate, often called r-star, is the real short rate consistent with full employment and stable inflation; it must be inferred from models or market prices, and the main estimates differ by a percentage point or more and are revised as data arrive [1][2][14]. This topic explains how those components are separated, what moved them over the past four decades, and why policy and investment decisions that treat any single estimate as a measured fact are fragile.

## Background

The idea that an economy has a "natural" rate of interest goes back at least to Knut Wicksell [1]. Laubach and Williams cite his formulation: "There is a certain rate of interest on loans which is neutral in respect to commodity prices, and tends neither to raise nor to lower them" (Wicksell 1936, as quoted by Laubach and Williams) [1]. Wicksell's point was relational: on this reading, a market rate below the neutral rate tends to raise prices and one above it tends to lower them, while the neutral rate itself is not observed [1].

Modern work turned this idea into a measurement problem. Laubach and Williams defined the natural rate as "the real short-term interest rate consistent with output converging to potential, where potential is the level of output consistent with stable inflation," and noted that it plays the role of the intercept in a Taylor-type policy rule [1]. Their method, a Kalman filter applied to an output-gap equation and a Phillips curve, treats r-star as an unobserved state that is inferred from how output and inflation respond to the real policy rate [1]. In the 2001 working-paper version, using U.S. data from 1961 to 2000, the baseline estimate peaked near 4-1/2 percent in the mid-1960s, fell to about 1-1/4 percent in the early 1990s and ended the sample just above 3 percent; the average standard error across specifications ranged "from 1 to 2-1/2 percentage points" [1]. The author's assessment is that the width of those bands, more than any point estimate, is the result later work kept confirming [2][14].

A parallel tradition studied the term structure of interest rates. Under the expectations hypothesis, a long yield equals the average of expected future short rates; term-structure models add a risk or term premium that varies over time [6]. Kim and Wright, at the Federal Reserve Board, wrote in 2005 that a nominal Treasury yield "can be decomposed into the sum of the compounded expected future short-term interest rate over the maturity of the bond and a risk or term premium," and that both components "are, of course, not directly observable" [6]. Their arbitrage-free three-factor model, estimated with survey forecasts of short rates, was one of several used to separate the two pieces [6]. Adrian, Crump and Moench later produced a regression-based model whose daily term-premium estimates the New York Fed now publishes back to 1961 [4][5].

The two traditions met in the 2000s. Between June 2004 and July 2005 the Federal Reserve raised its target rate by 225 basis points while the ten-year Treasury yield fell about 50 basis points; Kim and Wright called the fall in long forward rates during a tightening "quite unusual" and attributed most of it to a lower term premium [6]. In a March 2005 lecture, Ben Bernanke proposed a broader explanation: a "global saving glut," driven by aging rich countries and by emerging economies that turned from borrowers into lenders after the financial crises of 1994-2002, which pushed down long-term real rates worldwide [7].

After the 2008 crisis, real rates stayed low across advanced economies, and research shifted to secular drivers [8]. Rachel and Smith, at the Bank of England, estimated that long-term real rates had fallen about 450 basis points over 30 years and attributed most of the fall to shifts in desired saving and investment [8]. Borio and co-authors at the Bank for International Settlements challenged that framing with data back to 1870, arguing that persistent shifts in real rates line up with changes in monetary regimes rather than with saving-investment fundamentals [9]. Central banks also used asset purchases to act directly on term premia [10].

The pandemic strained the estimation machinery and reopened the debate [2]. Holston, Laubach and Williams added time-varying volatility and a persistent COVID supply shock, and in June 2023 reported that they did "not find evidence that the era of historically low estimated natural rates of interest has ended" [2]. Other estimates, including a multi-country trend model and term-structure models built on inflation-indexed bonds, show r-star rising roughly one percentage point after 2020 [15][16]. Whether r-star has risen, by how much, and why is the central open question of this topic.

## Core Concepts

### Decomposing a nominal yield

A nominal yield can be written as an identity with three parts: expected inflation, the expected average real short rate over the bond's life, and a term premium [6]. The term premium itself contains a real component and, for nominal bonds, an inflation risk premium [6]. None of the parts is observed; each decomposition depends on a model or on surveys [6].

Kim and Wright's 2005 real-term-structure extension shows what such a decomposition looks like. In their estimates, long-horizon inflation expectations (measured by total CPI) fell from about 3-1/2 percent at the end of 1990 to about 2-1/2 percent in July 2005, and the expected real rate fell from about 2-1/4 to about 1-1/2 percent [6]. Between June 2004 and July 2005 the estimated real term premium fell from 125 to 50 basis points and the inflation risk premium about 30 basis points, while expected future real rates and expected inflation each edged down only about 10 basis points [6]. Inflation-indexed bonds give a second split. Hanson and Stein decompose an n-year nominal forward rate into the forward real rate on Treasury Inflation-Protected Securities (TIPS) plus the forward breakeven inflation rate [12]. The breakeven is not pure expected inflation: it also carries inflation risk compensation and TIPS liquidity effects [6][16].

A current example uses the New York Fed's Adrian-Crump-Moench (ACM) data. At the end of November 2026 the model's fitted ten-year Treasury yield was 4.96 percent [5]. Of that, 4.33 percent was the model's expected average short-term rate over ten years and 0.63 percent was the ten-year term premium [5]. Splitting the expected-rate piece into expected inflation and expected real rates requires inflation data or surveys, as in Kim and Wright's extension [6].

### The natural rate as an unobservable benchmark

The natural rate is a benchmark for the stance of policy [16]. The New York Fed describes the Laubach-Williams and Holston-Laubach-Williams definition as "the real short-term interest rate expected to prevail when an economy is at full strength and inflation is stable" [3]. It delineates expansionary from contractionary policy: a real policy rate above r-star is restrictive, one below it accommodative [16]. The concept is medium-run: it abstracts from transitory disturbances, so it can differ from the real rate on any given day [1][16].

Because r-star is inferred, its value depends on the model and the data vintage [14]. The New York Fed's August 27, 2026 release of the Holston-Laubach-Williams model put the one-sided U.S. estimate at 1.01 percent in 2026Q2, against 2.61 percent in 2007Q4 [3]. The same release put the euro-area estimate at 0.09 percent and Canada's at 1.76 percent [3]. The Federal Reserve's policymakers give their own view through the Summary of Economic Projections [13]. In September 2026 the median longer-run federal funds rate was 3.2 percent, with participants ranging from 2.9 to 3.9 percent, and longer-run PCE inflation was 2.0 percent [13]. Subtracting the two medians gives an implied longer-run real policy rate of about 1.2 percent; this is a derived figure, not one the Fed publishes [13].

Errors in r-star feed directly into policy [1]. In the Laubach-Williams model, a central bank that uses a mistaken r-star in its policy rule drives inflation away from target in proportion to the error [1]. In their simulations, "Assuming r* is constant increases the loss by over 50 percent" relative to a policy that knows the true natural rate [1].

### Model-based and market-based estimates

Macroeconomic models infer r-star from the joint behavior of output, inflation and the real policy rate [3]. Holston, Laubach and Williams estimate trend growth and a component for "other determinants" of r-star, z, and let r-star equal trend growth times a coefficient plus z; for the United States the 2023 estimate of that coefficient was 1.128 [2]. Their average standard error for the U.S. estimate was 1.14 percentage points, and about 1.6 at the final observation [2]. Specification changes move the level: using the Congressional Budget Office's potential output instead of the model's own estimate made U.S. r-star "substantially negative" in the decade before the pandemic and during it [2]. Estimates made with data up to a given date also differ from those made with hindsight [1]. In the original Laubach-Williams work, the error of the one-sided (filtered) estimate relative to the two-sided (smoothed) estimate had a standard deviation of about 0.9 percentage point [1].

Market-based measures use bond prices, most simply the five-year real rate five years ahead from TIPS [14]. Holston, Laubach and Williams note that such measures "include term premia that can change over time, so they are not directly comparable to estimates of natural rates" [2]. Term-structure models try to strip out term and liquidity premia and use the expected real short rate five to ten years ahead as a finance-based r-star [16].

The two families gave different readings after the pandemic [14]. The table below reproduces real-time estimates compiled by Cho and Williams of the New York Fed [14].

| Measure (real-time) | 2018Q3 | 2025Q1 | Change |
|:--|--:|--:|--:|
| Holston-Laubach-Williams | 0.6 | 0.8 | +0.2 |
| Laubach-Williams | 0.8 | 1.4 | +0.6 |
| Median of five macro models | 0.8 | 1.0 | +0.3 |
| Median of six term-structure models | 0.6 | 1.3 | +0.5 |
| Five-year, five-year-forward TIPS yield | 0.9 | 2.4 | +1.5 |

The median rows report the median of model-by-model changes, so they need not equal the difference between the two median levels [14].

### The term premium

The New York Fed defines the term premium as "the compensation that investors require for bearing the risk that interest rates may change over the life of the bond" [5]. The ACM model prices Treasury yields with five principal components in three regression steps; setting the prices of risk to zero yields "risk-neutral" yields equal to expected average short rates, and "the term premium can be calculated as the difference between the risk neutral yield and model-implied fitted yield" [4]. Kim and Wright warn that such estimates are "catch-all" measures: they absorb the anchoring of inflation expectations, foreign official demand, pension demand, Treasury supply "and indeed anything else that might affect the price of Treasury securities other than expected future monetary policy" [6].

The premium need not be positive. In the ACM monthly data the ten-year term premium peaked at 5.21 percent in May 1984 and reached its low of -1.38 percent in July 2020 [5]. A negative premium means that, in the model, the long yield sat below the expected average of future short rates, so investors accepted a lower expected return on long bonds than on rolling over short bills [4]. Gagnon and co-authors note that under preferred-habitat views the term premium "can, in principle, be negative" [10].

### Saving, investment and the price of time

In growth theory the real rate links time preference to growth [1]. Laubach and Williams state the balanced-growth condition as r = (1/sigma)q + n + theta, where sigma is the intertemporal elasticity of substitution, q the trend growth rate of technology, n population growth and theta the rate of time preference [1]. Rachel and Smith use a meta-analytic estimate of sigma near 0.5 to conclude that "every percentage point fall in trend productivity growth could cause equilibrium real rates to fall by up to twice as much" [8].

The saving-investment view treats the real rate as the price that clears desired saving and desired investment; in Bernanke's words, when desired saving outstrips desired investment, "the real rate of interest should fall to equilibrate the market for global saving" [7][8]. Rachel and Smith's attribution of the global decline is shown in the Evidence section [8]. Two further forces matter. Safe-asset demand lowers the yield on government bonds relative to other assets: Del Negro and co-authors attribute about one-third of the pre-COVID decline in r-star to a rising convenience yield on government bonds [15]. Public debt pushes the other way: Laubach estimated that a one-percentage-point rise in the projected deficit-to-GDP ratio raises long-term rates by roughly 25 basis points [11].

### Policy expectations, asset purchases and bond supply

Central banks set the short rate and influence long rates through signals about future policy and through asset purchases [9][10]. Gagnon and co-authors describe asset purchases as reducing the private supply of long-duration assets and increasing the supply of zero-duration bank reserves; to the extent investors do not treat these as perfect substitutes, risk premia fall [10]. By March 2010 the Federal Reserve was set to have bought more than 1.7 trillion dollars of longer-term agency debt, agency mortgage-backed securities and Treasuries since December 2008, 22 percent of the 7.7 trillion dollar stock outstanding when purchases began [10]. Conventional policy may work through the same channel: Hanson and Stein find that changes in the expected policy path move distant real forward rates mainly through term premia that later revert [12].

## Evidence

### Attributing the secular decline: Rachel and Smith (2015)

Rachel and Smith built a saving-investment accounting for the global neutral rate, assigning elasticities from the literature to each candidate driver [8]. They estimate that long-term real rates fell about 450 basis points over 30 years and write that "under plausible assumptions we think we can account for around 400 basis points of the 450" [8]. Their attribution is reproduced below.

| Driver | Estimated contribution (basis points) |
|:--|--:|
| Lower expected future growth | up to about 100 |
| Demographics (higher desired saving) | 90 |
| Higher inequality | 45 |
| Emerging-market precautionary saving | 25 |
| Falling relative price of capital | 50 |
| Lower public investment | 20 |
| Wider spread between risk-free and actual returns | 70 |

They found growth an implausible driver of the pre-2008 fall, because global growth of 3 to 4 percent was stable from the 1980s, and they caution, about their saving-investment estimates, that "The confidence interval around such estimates is clearly very wide" [8]. About 50 basis points remained unexplained [8].

### Counter-evidence from 147 years of data: Borio et al. (2017)

Borio, Disyatat, Juselius and Rungcharoenkitkul tested the saving-investment drivers on data for 19 countries from 1870 [9]. Correlations that look supportive in the 1985-2017 sample reverse over the full period: the correlation of real rates with GDP growth is 0.37 in the recent sample and -0.28 over 1870-2017, and with the relative price of capital 0.36 versus -0.43 [9]. They conclude that "no single real factor, or combination of such factors, can consistently explain the long-term evolution of real interest rates" [9]. Monetary regimes fit better: in panel regressions, inflation targeting is associated with real long-term rates about 1.05 percentage points lower than under the preceding post-Bretton Woods regime, and the policy rate of the anchor country (the United Kingdom before 1914, the United States after) explains long-term real rates elsewhere in all subsamples except the classical gold standard [9]. The authors acknowledge that the regime effects could partly reflect risk premia, but report that tests with short-term real rates suggest risk premia "do not seem to account for all of it" [9].

### The 2004-2005 conundrum: Kim and Wright (2005)

Kim and Wright estimated a three-factor arbitrage-free model on weekly zero-coupon yields and Blue Chip survey forecasts from 1990 to 2005 [6]. From June 29, 2004 to July 29, 2005 the ten-year zero-coupon yield fell 50 basis points while the model's ten-year term premium fell about 80 basis points [6]. The authors note that, had the term premium not changed, ten-year yields would have risen modestly over the period [6]. The authors list candidate causes for the lower premium, including better-anchored inflation expectations, lower macroeconomic volatility, foreign official purchases and pension demand, but treat the estimate as a catch-all rather than identifying one cause [6]. ACM's later model supports reading such premia as compensation for interest-rate risk: its daily ten-year term premium correlates strongly with the MOVE index of Treasury option volatility, which the authors call "striking because the model is estimated without using any option data" [4].

### Large-scale asset purchases: Gagnon et al. (2010)

Gagnon, Raskin, Remache and Sack used two methods to measure the effect of the Federal Reserve's 2008-2010 purchases [10]. An event study of eight announcements from November 2008 to November 2009 found cumulative declines of 91 basis points in the ten-year Treasury yield, 156 basis points in ten-year agency debt and 113 basis points in agency mortgage-backed securities [10]. A time-series regression over 1985-2008 found that one percentage point of GDP in additional longer-term debt supply raised the ten-year term premium by 4.4 to 6.4 basis points, implying about 52 basis points for the purchase program [10]. They conclude the effect on the ten-year term premium lies "somewhere between 30 and 100 basis points, with most estimates in the lower and middle thirds of this range," and acknowledge that the event-study assumptions are strong [10].

### Conventional policy and real term premia: Hanson and Stein (2012)

Hanson and Stein regressed changes in forward rates on changes in the two-year nominal yield on FOMC announcement days from 1999, excluding asset-purchase announcements [12]. A 100-basis-point rise in the two-year yield was associated with a 42-basis-point rise in the ten-year forward real rate and only 3 basis points in forward breakeven inflation [12]. Forecasting regressions on nominal forward rates since 1987 showed such rises reverting: using the two-year yield as an instrument, "the initial response is completely reversed within 12 months," which points to term premia rather than long-run expected real rates [12]. The authors caution that their identification is "admittedly not airtight" and that their evidence does not refute long-run non-neutrality [12].

### The post-pandemic rise and its contested size

Del Negro, Elbarmi and Pham estimated a common trend in real rates across 18 developed economies and found U.S. r-star rose 1.11 percentage points from 2019 to 2024, with a 95 percent interval of 0.18 to 2.06, after falling 3.27 points from 1990 to 2019; the level at end-2024 was about 0.5 percent [15]. They attribute one-third to one-half of the rise to a falling convenience yield, "not precisely estimated" [15]. Cho and Williams, using the real-time comparison shown in Core Concepts, found that five-year, five-year-forward TIPS yields had "essentially no predictive power for real rates three years in the future" and concluded that r-star rose "a relatively modest 1/4 to 1/2 percentage point" from 2018 [14]. Williams is a co-author of the Holston-Laubach-Williams model that this comparison favors [2][14]. Christensen and Rudebusch measured four finance-based r-star estimates, which rose by an average of 116 basis points from their 2020-2021 lows to September 2025, and cumulated their changes in three-day windows around 52 fiscal events, major generative-AI model releases and FOMC meetings [16]. Fiscal windows accounted for about one-fifth of the rise, AI windows for declines of 23 to 35 basis points, and FOMC windows for none; they call the rise "a puzzle" and note that the null result "may reflect empirical limitations" [16].

## Implications

### For monetary policymakers

The author's assessment is that the width of the uncertainty bands is itself the main policy fact. Standard errors of one to two and a half percentage points on model estimates [1][2], filtering errors near 0.9 percentage point [1], and a 1.2-percentage-point gap between macro-model and TIPS-based changes since 2018 [14] mean that the stance of policy cannot be read precisely from the gap between the real policy rate and any single r-star. The Laubach-Williams simulations show that ignoring changes in r-star is costly, since a policy that assumes a constant natural rate raised the loss by over 50 percent [1]. The author's assessment is that both lessons point toward judging the stance from outcomes, such as inflation and labor-market slack, alongside several r-star estimates rather than one.

A low neutral rate also narrows the room to cut [8]. Rachel and Smith note that, because nominal rates cannot fall much below zero, central banks with an inflation target of around 2 percent "may struggle to lower their real policy interest rate much below -2%," and that with a low neutral rate this constraint binds more often [8]. They add that asset purchases also lose force when safe yields are already low, because the portfolio-rebalancing channel has less room to operate [8]. If r-star has risen by a point since 2019, as the multi-country trend model estimates [15], that constraint loosens; if it has risen by only a quarter to a half point, as the Cho-Williams comparison suggests [14], it loosens much less. For comparison, the September 2026 SEP medians imply a longer-run real policy rate of about 1.2 percent [13], close to the Holston-Laubach-Williams estimate of 1.01 percent for 2026Q2 [3], although the two measures are defined differently.

### For fiscal authorities and debt sustainability

For fiscal policymakers, Christensen and Rudebusch note, the natural rate is a crucial input for understanding debt sustainability [16]; the gap between the interest rate on government debt and the growth rate of the economy is covered in the sovereign-debt topic of this library. Two findings bear directly on the interest-rate side. Laubach's estimate of about 25 basis points per point of projected deficit and about 4 basis points per point of projected debt-to-GDP [11] is close to the roughly 3 basis points per point of projected debt that Christensen and Rudebusch infer for the ten-year nominal yield in 2020-2025, although the two studies use different rate measures; for their finance-based r-star estimates the response was only 0.3 to 1.5 basis points [16]. This suggests that debt raises long rates, but modestly per unit of debt. The convenience-yield evidence adds a second channel: if government bonds lose some of their safety and liquidity premium as debt grows, the benchmark rate on that debt rises even without a change in r-star [15]. The author's assessment is that a fiscal plan resting on the low post-2008 rates assumes both a low r-star and a stable convenience yield, and the evidence supports neither assumption with confidence.

### For banks and financial-stability supervisors

The level of rates also changes behavior inside the financial system [12]. Hanson and Stein model "yield-oriented" investors who care about current income as well as expected returns, and test the idea on commercial banks, whose accounting rewards current interest income [12]. When the ten-year-minus-one-year Treasury spread rose by 100 basis points, the share of bank securities with a remaining maturity or next repricing date of one year or longer rose by 1.06 percentage points, about 23 billion dollars at end-2010 balance sheets; primary dealers, who mark positions to market, took the other side [12]. Borio and co-authors add a feedback loop: if central banks do not lean against financial booms but ease aggressively and persistently after the busts, debt can rise until higher rates become hard to bear, and seen through the standard framework this "would look like an exogenous decline in the natural rate" although it reflects the interaction of policy with the economy [9]. This suggests that supervisors should treat a low estimated r-star as a condition that shifts portfolio behavior and leverage, and not only as a parameter in policy rules.

### For investors and savers

For investors, the decomposition separates two questions that a single yield conflates: where short rates are expected to go, and how much extra return is paid for holding duration [5]. With the ACM ten-year term premium at 0.63 percent at the end of November 2026, compared with -0.79 percent at the end of 2019, a larger share of the ten-year yield in the ACM model now compensates for rate risk rather than reflecting expected policy rates [5]. Premia can move fast: the ACM ten-year premium rose from -0.64 percent at the end of July 2023 to 0.40 percent at the end of October 2023, about one percentage point in three months [5]. Market real yields are not a forecast of r-star: Cho and Williams found that forward TIPS yields did not predict future real policy rates over the period they studied [14], and Holston, Laubach and Williams warn that market measures embed changing term premia [2].

This topic covers the macroeconomic determinants of rates. Bond valuation mechanics, duration and convexity belong to the bond-pricing topic in the finance domain, and the shape and recession-forecasting record of the yield curve to the yield-curve topic.

### For analysts reading r-star claims

Several checks follow from the evidence. First, confirm the definition and horizon: a medium-run model r-star, a five-to-ten-year finance-based expected real rate and a longer-run SEP projection are different objects [3][13][16]. Second, ask whether a figure is real-time or revised, and one-sided or two-sided, since these differ materially [1][14]. Third, ask which price index and which inflation measure deflate the nominal rate; TIPS use CPI inflation while the Holston-Laubach-Williams model uses core PCE [14]. Fourth, treat attributions to saving, investment and debt as model-dependent: the Rachel-Smith decomposition and the Borio long-run tests reach opposite conclusions about whether real drivers explain the trend [8][9]. Fifth, check whether a term-premium figure comes from a model with survey information, such as Kim-Wright, or from a pure yield model such as ACM, because the split between expectations and premia depends on that choice [4][6].

The author's assessment is that the evidence supports three cautious statements. Real rates fell for several decades before 2020 across advanced economies [8][15]. Some estimates show a partial reversal since 2020, though its size ranges from a quarter point to about a point depending on the method [14][15][16]. No single cause, whether fiscal deficits, AI-driven productivity or monetary policy news, has been shown to explain that reversal [16].

## Sources

1. Laubach, T. and Williams, J. C. (2001). "Measuring the Natural Rate of Interest." Finance and Economics Discussion Series 2001-56, Federal Reserve Board (working-paper version read in full). Published in Review of Economics and Statistics, 85(4), 1063-1070 (2003).
   https://www.federalreserve.gov/pubs/feds/2001/200156/200156pap.pdf [high]

2. Holston, K., Laubach, T. and Williams, J. C. (2023). "Measuring the Natural Rate of Interest after COVID-19." Federal Reserve Bank of New York Staff Reports, no. 1063, June 2023 (main text, Tables 1-3 and data appendix read).
   https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr1063.pdf [high]

3. Federal Reserve Bank of New York. "Measuring the Natural Rate of Interest" web page and Holston-Laubach-Williams current estimates workbook (release of August 27, 2026; final data point 2026Q2; one-sided estimates; HLW Estimates sheet read with its notes).
   https://www.newyorkfed.org/research/policy/rstar [high]

4. Adrian, T., Crump, R. K. and Moench, E. (2013). "Pricing the Term Structure with Linear Regressions." Federal Reserve Bank of New York Staff Reports, no. 340, August 2008, revised April 2013 (version read, sections 1-5). Published in Journal of Financial Economics, 110(1), 110-138.
   https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr340.pdf [high]

5. Federal Reserve Bank of New York. "Treasury Term Premia" web page and ACM term premium data (ACMTermPremium.xls and the month-end chart data file, observations through November 30, 2026; ten-year fitted yield, term premium and expected average short rate series used).
   https://www.newyorkfed.org/research/data_indicators/term-premia-tabs [high]

6. Kim, D. H. and Wright, J. H. (2005). "An Arbitrage-Free Three-Factor Term Structure Model and the Recent Behavior of Long-Term Yields and Distant-Horizon Forward Rates." Finance and Economics Discussion Series 2005-33, Federal Reserve Board.
   https://www.federalreserve.gov/pubs/feds/2005/200533/200533pap.pdf [high]

7. Bernanke, B. S. (2005). "The Global Saving Glut and the U.S. Current Account Deficit." Sandridge Lecture, Virginia Association of Economists, Richmond, March 10, 2005.
   https://www.federalreserve.gov/boarddocs/speeches/2005/200503102/default.htm [high]

8. Rachel, L. and Smith, T. D. (2015). "Secular drivers of the global real interest rate." Bank of England Staff Working Paper No. 571, December 2015 (version read in full). Later published as "Are Low Real Interest Rates Here to Stay?" International Journal of Central Banking, 13(3), 1-42 (2017).
   https://www.bankofengland.co.uk/-/media/boe/files/working-paper/2015/secular-drivers-of-the-global-real-interest-rate.pdf [high]

9. Borio, C., Disyatat, P., Juselius, M. and Rungcharoenkitkul, P. (2017). "Why so low for so long? A long-term view of real interest rates." BIS Working Papers No. 685, December 2017.
   https://www.bis.org/publ/work685.pdf [high]

10. Gagnon, J., Raskin, M., Remache, J. and Sack, B. (2010). "Large-Scale Asset Purchases by the Federal Reserve: Did They Work?" Federal Reserve Bank of New York Staff Reports, no. 441, March 2010 (version read). Published as "The Financial Market Effects of the Federal Reserve's Large-Scale Asset Purchases," International Journal of Central Banking, 7(1), March 2011.
    https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr441.pdf [high]

11. Laubach, T. (2003). "New Evidence on the Interest Rate Effects of Budget Deficits and Debt." Finance and Economics Discussion Series 2003-12, Federal Reserve Board, May 2003 (version read). Published in Journal of the European Economic Association, 7(4), 858-885 (2009).
    https://www.federalreserve.gov/pubs/feds/2003/200312/200312pap.pdf [high]

12. Hanson, S. G. and Stein, J. C. (2012). "Monetary Policy and Long-Term Real Rates." Finance and Economics Discussion Series 2012-46, Federal Reserve Board (first draft July 2012, version read). Published in Journal of Financial Economics, 115(3), 429-448 (2015).
    https://www.federalreserve.gov/pubs/feds/2012/201246/201246pap.pdf [high]

13. Board of Governors of the Federal Reserve System (2026). "Summary of Economic Projections," September 16, 2026 (Table 1 and its notes read).
    https://www.federalreserve.gov/monetarypolicy/files/fomcprojtabl20260916.pdf [high]

14. Cho, S. and Williams, J. C. (2025). "Are Financial Markets Good Predictors of R-Star?" Federal Reserve Bank of New York Liberty Street Economics, August 25, 2025.
    https://libertystreeteconomics.newyorkfed.org/2025/08/are-financial-markets-good-predictors-of-r-star/ [medium]

15. Del Negro, M., Elbarmi, E. and Pham, M. (2026). "The Post-Pandemic Global R*." Federal Reserve Bank of New York Liberty Street Economics, February 25, 2026.
    https://libertystreeteconomics.newyorkfed.org/2026/02/the-post-pandemic-global-r/ [medium]

16. Christensen, J. H. E. and Rudebusch, G. D. (2026). "Can Fiscal, AI, or Monetary News Explain the Rise in r*?" Federal Reserve Bank of San Francisco Working Paper 2026-19, version of August 18, 2026. https://doi.org/10.24148/wp2026-19
    https://www.frbsf.org/wp-content/uploads/wp2026-19.pdf [high]

## See Also

- `library/macro-micro/monetary-policy-and-central-banking.md` -- policy-rate setting, forward guidance and quantitative easing, the tools whose stance is judged against r-star.
- `library/macro-micro/inflation-dynamics.md` -- the Fisher relation, the Phillips curve and inflation expectations that separate nominal from real rates.
- `library/macro-micro/sovereign-debt-dynamics.md` -- the interest-rate-growth gap and debt sustainability, where the level of real rates is a central input.
- `library/macro-micro/fiscal-policy-and-government-spending.md` -- deficits and public investment, two of the saving-investment forces discussed here.
- `library/finance/yield-curve.md` -- expectations, liquidity-preference and preferred-habitat theories of the curve's shape and its record as a recession signal.
- `library/finance/bond-pricing-and-fixed-income-markets.md` -- bond valuation, duration and convexity, the pricing mechanics this topic leaves aside.
