---
name: bank-accounting-shenanigans
id: 20261223T061056Z
tier: library-topic
domain: accounting-financial-shenanigans
author: Librarian
tags: [bank-accounting, cecl, loan-loss-reserves, held-to-maturity, extend-and-pretend, repo-105, window-dressing, insurance-reserves]
links: [library/accounting-financial-shenanigans/cookie-jar-reserves-and-expense-manipulation.md, library/accounting-financial-shenanigans/fair-value-manipulation.md, library/accounting-financial-shenanigans/off-balance-sheet-shenanigans.md, library/accounting-financial-shenanigans/forensic-accounting-methodology.md, library/valuation-screening/valuing-financial-institutions-banks-insurers-balance-sheet-businesses.md, library/case-studies/silicon-valley-bank-2023-failure.md, library/finance/repo-markets-treasury-clearing-and-short-term-funding-plumbing.md, library/industries-sectors/banking-industry-economics.md]
---

# Bank and Insurer Accounting Shenanigans -- Estimates, Labels, and Reporting Dates Can Hide Losses in Plain Sight

Banks and insurers report profits that rest on estimates, because the final
loss on a loan or an insurance claim may not be known for years. Managers
can therefore shape results through four choices: how much loss to expect,
how to label a bond, when to call a loan troubled, and what the balance
sheet holds on the day it is measured. This topic explains each choice,
shows how to test it for abuse, and marks where the evidence stops short of
proving manipulation.

## Background

A bank does not wait for a borrower to default before it records a loss. It
keeps an allowance for credit losses, which reduces the reported value of
its loans to the amount it expects to collect [2]. Changes in that allowance
pass through earnings as a provision [2]. A property insurer faces the same
problem on the other side of the balance sheet. The largest item there is
the loss reserve, an actuarial estimate of claims that have happened but are
not yet paid [16]. In both cases one estimate moves profit and capital at
the same time.

One well-known dispute in the United States was about reserves that looked
too high, not too low. In 1998 SunTrust Banks needed the Securities and
Exchange Commission (SEC) to clear a share registration tied to its purchase
of Crestar Financial [1]. As part of its agreement with the SEC, SunTrust
agreed to restate 1994 through 1996, which reduced its loan-loss allowance
by a cumulative $100 million [1]. Some analysts objected that the bank had
simply been prudent [1].

Wall and Koch, writing for the Federal Reserve Bank of Atlanta in 2000,
explained why the two sides talked past each other. Accounting standard
setters wanted each period to carry its own losses. Bank supervisors wanted
a cushion before bad times arrived. Both errors have a cost. An allowance
that is too small makes the capital ratio overstate the bank's ability to
absorb unexpected losses [1]. An asset that is understated today can produce
overstated income later, a point the authors quote from the accounting
board's own concepts statement [1]. Their review concluded that banks in
general appeared to use loan-loss accounting to help manage reported
earnings and capital. It also warned that the individual studies conflicted
on how they did so [1].

Securities followed a separate path. During the thrift crisis, accounting
rules let savings institutions carry long-term fixed-rate mortgages at
historical cost, even after a jump in interest rates had cut their market
value substantially [1]. In 1990 the SEC chair argued publicly for market
values on marketable securities [5]. Banks, insurers and their regulators
resisted [5]. The resulting standard, FAS 115, now codified as ASC 320, was
a political compromise [5]. It made the accounting depend mainly on what the
holder says it intends to do with the bond [5].

Two more rules changed after the 2008 crisis. Lehman Brothers had used short
repurchase agreements, booked as sales, to shrink its balance sheet at
quarter-end [11]. In 2011 the Financial Accounting Standards Board (FASB)
removed the collateral test that had allowed some repurchase agreements to
be treated that way [12]. The update does not name Lehman. It says that
market participants had questioned the collateral guidance during the crisis
[12].

Loan accounting then moved from losses already incurred to losses expected.
Under the older rule a loss had to be probable and tied to something that
had already happened, so a bank could not book a loss it merely saw coming
[1]. The American version is called current expected credit losses, or CECL,
and is codified as ASC Topic 326. It took effect for larger SEC filers in
fiscal years beginning after December 15, 2019, and for all other entities
in fiscal years beginning after December 15, 2022 [2].

Expected-loss accounting was meant to cure provisions that came "too little,
too late" [4]. It also asks managers to forecast. The question in this topic
is a forensic one: whether a reported number came from the loans, bonds and
claims, or whether the explanation was built to fit a number already chosen.
How to value an honest bank, how banks earn money, and how securities fraud
is prosecuted are separate subjects.

## Core Concepts

### Judgment is legitimate; working backward from a target is not

Any allowance contains judgment. The four federal agencies that supervise
banks and credit unions say so directly. Their joint policy statement calls
the estimate "inherently imprecise" and accepts that a sound process may
produce a range [2]. The institution should then support and record its best
estimate within that range [2].

The same document draws a useful line. Once a proper framework has produced
an estimate, it is "inappropriate" for the board or management to adjust it
further for the sole purpose of matching a peer median, a target ratio or a
budgeted amount [2]. This is supervisory guidance, not a fraud standard. The
author's reading is that it gives the analyst the right question. A reserve
can be wrong and honest. A reserve that was moved to reach a figure is a
different thing, even when it stays inside a plausible range.

A hypothetical bank shows the scale. It holds $100 billion of loans and an
allowance of 1.60 percent. Trimming the allowance to 1.50 percent adds $100
million to pretax profit. No customer has repaid a dollar more.

### CECL gives managers a forecast to defend

CECL asks for the losses expected over the contractual life of the asset.
The estimate should consider past events, current conditions, and reasonable
and supportable forecasts [2]. The standard does not require a specific
method, and it does not prescribe how to group loans into pools [2].
Management may also add qualitative adjustments for risks the model has
missed. Those adjustments can raise or lower the result, but should not
repeat information the model already contains [2].

Researchers at the Federal Reserve and several universities note that this
gives management more discretion than the older incurred-loss method [3].
Four places deserve attention, in the author's assessment: the economic
scenario, the pooling of loans, the risk rating or collateral value fed into
the model, and the qualitative adjustment. The last is the easiest to move
late in the quarter, because it sits outside the model.

There are brakes. Methods should generally be applied consistently over
time. The adjustments should be documented, and someone independent of
credit approval and reserve estimation should take part in validating the
process [2]. An analyst cannot see most of this file. A change of method
without a clear reason is therefore a stronger signal than a low reserve by
itself.

One limit matters for the next section. The credit-loss allowance covers the
risk that a borrower does not pay. The agencies accept that some assets may
carry an expected credit loss of zero [2]. A safe bond can therefore need no
allowance and still be worth far less than its book value once interest
rates have risen.

### Purchased loans are about to change the ratio

Loans bought from another bank have had an awkward treatment. Unless the
loan had already deteriorated, the buyer recorded it at fair value and then
charged a separate allowance to expense [18]. Investors told the FASB that
this counted the same expected loss twice [18]. Stakeholders also said the
split between deteriorated and other loans was subjective and applied
inconsistently from entity to entity [18].

Accounting Standards Update 2025-08 widens the "gross-up" method. For
"purchased seasoned loans," the opening allowance is added to the loan's
recorded cost instead of being charged to expense [18]. Loans acquired in a
business combination qualify, apart from credit cards and loans that had
already deteriorated. Other purchased loans qualify if they were bought more
than 90 days after origination and the buyer was not involved in making them
[18]. The update applies to annual periods beginning after December 15, 2026
[18]. Early adoption is permitted, and the change is not applied to earlier
purchases [18].

This is a repair, not a shenanigan. It still creates two forensic points,
which are the author's inference. First, an acquirer's allowance ratio can
rise with no provision expense, so ratios will not be comparable with banks
that grew by lending. Second, later changes in the allowance do pass through
income [18]. An opening estimate set too high could be released into profit
later. The new rule helps the reader here, because the opening allowance on
these loans must be shown separately in the allowance roll-forward [18].

### A label can stop a bond loss from reaching the balance sheet

Debt securities can be held under different labels. Available-for-sale (AFS)
securities are shown at fair value. Their unrealized gains and losses go to
accumulated other comprehensive income (AOCI), which is part of equity [5].
Held-to-maturity (HTM) securities stay at amortized cost, and the gap to
fair value appears in the footnotes [6]. The HTM label requires the holder
to assert both the intent and the ability to keep the bond to maturity [5].

Regulatory capital adds a second motive. Some banks may leave AOCI out of
their main capital measure, through what is called the AOCI filter. For
banks without the filter, a fall in AFS prices lowers regulatory capital,
while the same fall on an HTM bond does not [5]. The rules are also
lopsided. GAAP meaningfully restricts only moves out of HTM [5]. A forbidden
move "taints" the portfolio: all of it must be relabeled AFS, and SEC
guidance bars the HTM label for two years [5].

So the label hides a loss and also locks the bank in. Silicon Valley Bank
(SVB) shows both effects. At the end of 2021 it held $125 billion of
securities, of which $98 billion, or 78 percent, carried the HTM label [6].
By the end of September 2022 the unrealized loss on them was $16 billion,
about equal to the bank's entire common equity tier 1 capital [6]. In the
words of one study, SVB "might have had the intent but did not have the
ability" to hold on [6]. The author's assessment is that ability is the part
an outsider can test, because it depends on funding.

### Evergreening postpones the moment a loan is called bad

Evergreening, or "extend and pretend," means giving a weak borrower more
time or easier terms so that the lender can avoid recording a loss. An
extension is not proof of it. Researchers at the New York Fed stress that a
renegotiation may preserve value when distress is temporary or a forced sale
would be costly [7]. What the borrower gives in return is informative. In a
model built by a Federal Reserve Board economist, extensions with small
concessions on properties with weak income are the ones unlikely to pay off
without a loss [8].

Classification is the gate that comes before the reserve. At Regions Bank,
policy moved a loan to non-accrual status when full payment was in doubt or
the loan was 90 days past due, with an exception for well-secured loans in
collection [9]. That step reversed uncollected interest accrued in the
current year [9]. It also prompted the bank to consider whether the loan was
impaired [9]. The SEC's order adds that accounting standards give no
guidance on when to place a loan on non-accrual [9]. A bank that delays the
label therefore delays the interest reversal and the reserve review
together.

### Insurers can pull the same lever on the liability side

For an insurer, a reserve that is too low raises profit now, and one that is
too high stores profit for later. Hindsight offers a natural test.
Researchers compare the first estimate of losses with a re-estimate of the
same losses several years later and call the difference the reserve error
[16].

American International Group (AIG) shows a stranger version, in which the
aim was to appear better reserved. In October 2000 it reported a decline of
about $59 million in general insurance reserves [14]. One analyst wrote of
concern that AIG was "releasing reserves to make its numbers" [14]. The SEC
alleged that AIG then arranged two sham reinsurance contracts with General
Re that added $500 million of false reserves [14]. By the SEC's account, a
$106 million increase that AIG promoted for the fourth quarter of 2000 was
really a $144 million decrease [14].

The accounting turned on risk transfer. A contract that moves too little
insurance risk must be booked as a deposit, which has no effect on loss
reserves [14]. AIG later restated the transactions that way [14]. It settled
in 2006 for $800 million, without admitting or denying the SEC's allegations
[15].

### Window dressing exploits the reporting date

Window dressing, in a definition the Bank for International Settlements
(BIS) authors take from Allen and Saunders (1992), is the use of short-term
financial transactions to manipulate accounting values around reporting
dates [13]. Lehman's version was called Repo 105. In an ordinary repurchase
agreement, or repo, a firm hands over securities for cash and agrees to buy
them back. It is a loan, and it stays on the balance sheet.

Lehman handed over at least $105 of securities for each $100 of cash and
used that extra margin to book the deal as a sale [11]. It used the cash to
pay down other debts. A few days into the new quarter it borrowed again and
bought the securities back [11]. The effect on reported leverage was large:

| Quarter-end | Repo 105 used | Reported net leverage | Without Repo 105 |
|:--|--:|--:|--:|
| Fourth quarter 2007 | $38.6 billion | 16.1 | 17.8 |
| First quarter 2008 | $49.1 billion | 15.4 | 17.3 |
| Second quarter 2008 | $50.38 billion | 12.1 | 13.9 |

Source: report of the bankruptcy examiner, Anton Valukas [11].

Two facts point to the purpose. Repo 105 cost more than an ordinary repo
that Lehman could have done with the same securities and substantially the
same counterparties [11]. Lehman also never publicly disclosed the practice
[11]. The examiner did not decide whether the sale treatment technically met
the accounting standard, SFAS 140 [11]. He wrote that the answer did not
affect whether the evidence supported a claim that the firm's reports were
materially misleading [11]. The author draws one lesson from the case. A
transaction can be arguable under the rule and still leave the reader with a
false picture.

## Forensic Tests for Banks and Insurers

The tests below are the author's synthesis from the sources, not an official
checklist. Each one pairs a suspicion with an innocent explanation, because
a red flag is a reason to ask and not a finding.

| Choice | Test | Warning sign | Innocent explanation |
|:--|:--|:--|:--|
| Credit reserve | Rebuild the allowance roll-forward by loan type | Allowance falls while troubled loans rise, and profit just meets a target | Mix shifts to safer loans; charge-offs clear old reserves |
| Purchased loans | Separate opening allowances from provisions | Large opening allowance, then releases | Acquired loans perform better than expected |
| HTM label | Deduct the HTM loss from equity | Bonds relabeled as rates rise, funded by uninsured deposits | Stable funding and a real plan to hold |
| Evergreening | Compare extended loans by income and paydown | Weak income, repeat extensions, no paydown, low assigned risk | Temporary refinancing gap; new equity or guarantees |
| Reporting date | Compare period-end with average balances | Assets dip at each reporting date and then return | Customers' own year-end cash needs |
| Insurance reserve | Track how old accident years develop | Weak insurer shows repeated adverse development | Court awards or inflation nobody expected |

**Start with movement, not level.** A reserve ratio says little until it is
set against the loans behind it. Rebuild the opening balance, provision,
charge-offs, recoveries, acquired allowance and closing balance. Then ask
whether provision and loan quality moved in the same direction. The banking
agencies caution that an allowance need not move in step with its
qualitative adjustments, since forecasts also change [2]. A mismatch is a
question for management.

**Count each bond loss once.** AFS losses already sit in reported equity
through AOCI [5]. Only the HTM loss is missing. Subtracting both would
double count. For regulatory capital the answer depends on whether the bank
uses the AOCI filter, so the analyst has to check which rule applies.

**Test ability through funding.** An HTM label is credible when deposits are
stable enough to carry the bonds to maturity. The author suggests three
figures side by side: the HTM loss, equity, and uninsured deposits. A large
loss matters less when no one can force a sale.

**Read extensions as bargains.** Low income relative to the loan, no
principal repaid and no new guarantee form the weak pattern. The analyst can
look for modified-loan disclosures, repeat extensions, and a gap between the
risk rating and the property's income.

**Look between the dates.** Compare average balances with period-end
balances, and one quarter-end with the weeks around it where data exist. The
pattern matters more than one dip. A persistent gap that also moves a
regulatory ratio deserves an explanation.

**Combine signals before drawing a conclusion.** One flag is weak evidence.
The case strengthens when the incentive, the timing, the missing disclosure
and a later reversal all point the same way. Whether anyone meant to mislead
is a separate question that ratios cannot answer.

## Evidence

### Bond labels followed accounting benefits

Kim, Kim and Ryan studied 297 listed American banks and thrifts from 2012 to
2022 [5]. They sorted banks by whether the AOCI filter protected their
capital [5]. One group of five banks changed direction three times [5]. They
moved bonds into HTM as the filter was phased out, back out when it was
restored, and into HTM again as interest rates rose [5]. In effect they
claimed the intent to hold, dropped the claim, and then made it again.

The middle step is the most telling. These banks attributed $212 billion of
their $228 billion of transfers out of HTM to a regulatory change [5]. The
authors argue that accounting rules do not accept that reason [5]. None of
these banks said that its portfolio was tainted, and no auditor's opinion
mentioned the transfers [5]. This is the researchers' reading of the rules.
The paper does not report an enforcement finding.

Granja and co-authors followed the rate rise. Banks moved almost $1 trillion
of bonds from AFS to HTM during 2021 and 2022, and the HTM share of bank
securities rose from about one-third to 45 percent [6]. The authors estimate
that this kept $175 billion of losses out of view at the end of 2022 [6].
Fragile banks did it more. Among banks that drew less than 20 percent of
their deposits from uninsured depositors, only 1 percent relabeled bonds
[6]. Among banks that drew more than half from them, over 10 percent did
[6].

### Two Federal Reserve studies disagree about extend and pretend

Both studies use the same type of confidential loan data on commercial real
estate at large banks. They reach different conclusions.

Crosignani and Prazad, at the New York Fed and Harvard, compare strong and
weak banks. They measure capital after deducting unrealized bond losses, and
they call a loan distressed when property income is below 8 percent of the
balance [7]. Their logic is that an honest restructuring should not depend
on the lender's own capital. From 2022 to 2025, weaker banks were more
generous. The authors compare banks a quarter of the way in from each end of
the capital ranking. At the weaker bank, a distressed loan that was extended
was 7.5 percentage points more likely to get payment relief, against an
average of 21.3 percent [7]. The same banks also assigned such loans a lower
probability of default [7].

The effect on extensions themselves was small in absolute terms: 0.3
percentage points, against an average of 2.4 percent [7]. The authors
estimate that the behavior reduced new commercial real estate mortgage
lending by 1.1 percent [7].

Glancy, at the Federal Reserve Board, asks whether banks as a whole became
more lenient after the bank failures of early 2023 [8]. He finds that they
did not. Banks extended roughly half of maturing loans, close to the share
before the pandemic [8]. Loans with weak income became about 7 percentage
points less likely to be extended [8]. Borrowers more often had to repay
principal, and extended loans went on to perform relatively well [8]. One
result pointed the other way: extensions of office loans rose, although
their terms also became stricter [8]. Banks with less capital behaved much
like the others, but he calls those estimates noisy [8].

The disagreement is partly about measurement. Crosignani and Prazad object
that Glancy's capital measure leaves out unrealized losses on securities,
which they regard as a key source of weakness in those years [7]. Glancy's
own case is that a gap between banks does not reveal the total effect, and
that few banks report these data [8]. He allows that some lenders may still
have done it, and that his sample covers only larger banks [8].

The author's assessment is that both can be right. The practice may be real
at weaker lenders and still be small in the aggregate. The evidence supports
testing a particular bank. It does not support assuming that every extension
hides a loss.

### Expected-loss rules improved timing without removing the incentive

A study of American bank holding companies from 2017 to 2021 found that
provisions became timelier after CECL and better reflected local economic
conditions [3]. The authors tested earnings and capital management as rival
explanations. They judged these unlikely to drive the results but could not
rule them out [3]. The findings rest on large public banks, and adoption
coincided with the start of the pandemic [3].

Euro-area evidence is less comfortable. Behn and Couaillier used loan-level
records to study IFRS 9, the international expected-loss standard [4]. Banks
with more room above their capital requirements set aside more, even for
similar loans to the same borrower at the same time [4]. One standard
deviation more headroom, 5.76 percentage points, went with a provisioning
ratio about 0.48 points higher [4]. The authors describe the pattern as
provisioning as much as a bank can afford. Most provisioning also still
arrived at the moment of default [4]. IFRS 9 differs from CECL, so the size
of this effect should not be carried over to American banks.

### Year-end dips were large enough to change bank rules

Garcia, Lewrick and Secnik examined 166 European Union banks from 2014 to
2020 [13]. Global systemically important banks face extra capital
requirements based on a score, and nearly 87 percent of that score comes
from year-end figures [13]. Banks on the systemic list cut their scores by
nearly 20 basis points on average at year-end, on a scale where each step is
100 basis points wide [13].

Up to 13 banks would have faced tougher requirements without the dip [13].
Three would have joined the list of systemic banks, and ten would have been
placed in a higher step in at least one year [13]. Systemic banks under
tighter capital constraints shrank more [13]. There is a rival explanation,
which the authors credit to Kotomin and Winters (2006): customers may want
cash at year-end, and the bank merely responds [13].

### British insurers under-reserved when weak, then reversed

Veprauskaite and Adams studied 151 British property and casualty insurers
from 1991 to 2005 [16]. Insurers with higher leverage were more likely to
under-reserve [16]. The practical size was modest, at about 1 percent of the
book value of reserves [16]. The pattern then turned. Once claims
liabilities passed about 90 percent of assets, insurers over-reserved, which
the authors link to the threat of regulatory action [16]. The average
insurer in the sample held too much, not too little [16].

This is a caution for screening. The weakest firm in a group may show
conservative reserves, possibly because a supervisor is already watching.

### Regions shows how small the visible trace can be

The SEC's order describes the following sequence. In March 2009 senior
managers at Regions Bank learned that non-performing loans had been
understated by about $200 million, or 13 percent of the quarter-end target
already given to the chief executive and finance chief [9]. Loans that staff
had recommended for non-accrual were then held back without documentation
[9]. The SEC put the total at about $168 million of commercial loans [10].

The published effect was slight. Pretax income was overstated by $16
million, and earnings by about two cents a share [9]. Regions agreed to pay
$51 million to resolve parallel actions by the SEC, the Federal Reserve and
Alabama's banking department [10]. The former risk-analytics head settled
without admitting or denying the findings [9][10]. He accepted a $100,000
penalty and a five-year bar from serving as an officer or director of a
public company [9].

The lesson is about sequence. On the SEC's findings, managers had a target,
learned that the true figure missed it, and then kept the loans in the
better category. An outsider reading only earnings per share would have seen
almost nothing.

### The third quarter of 2026 shows exposure, not manipulation

The Federal Deposit Insurance Corporation (FDIC) reported that unrealized
losses on securities totaled $486.0 billion in the third quarter, up 48.8
percent from the previous quarter but below the earlier peak [17]. HTM
securities carried $295.5 billion of that, equal to 14.4 percent of their
amortized cost [17]. AFS securities carried $190.5 billion, or 4.9 percent
[17].

The author's calculation from the same tables puts the HTM loss at about
11.5 percent of the industry's $2.57 trillion of bank equity, before tax.
That is an average, and the risk lies in how unevenly it is spread.

Reserves offer a second reading. The allowance grew by 0.3 percent in the
quarter while noncurrent loans grew by 2.3 percent [17]. The ratio of the
first to the second therefore fell to 169.3 percent [17]. A falling ratio is
a prompt to look at individual banks. The industry total cannot show whether
any of them reserved too little.

## Implications

### For investors and credit analysts: rebuild the number yourself

The practical habit is to treat reported capital as a starting point. For
each bank, write down reported equity and then subtract the unrecorded HTM
loss. Set the result beside uninsured deposits. If the adjusted figure is
thin and the deposits can leave quickly, the label "held to maturity" is a
hope and not a fact. Footnotes disclose the difference between cost and fair
value for these bonds [6], so a reader who looks there does not need to wait
for the balance sheet.

Next, take reserves and earnings together. Compare each quarter's provision
with changes in past-due loans, non-accrual loans and charge-offs. Then
compare reported profit with analysts' forecasts and management's own
targets. A small reserve release that turns a miss into a match deserves
more attention than a large release after a recession ends. The author
suggests keeping this record for at least eight quarters, because a single
quarter rarely separates habit from circumstance.

Commercial real estate needs questions that a ratio cannot answer. Ask how
many maturing loans were extended, how many borrowers repaid principal, and
how many loans have been extended more than once. Glancy's findings suggest
that a bank with sound practices should have a good answer: its weaker
borrowers were asked for more, not less [8]. A bank that reports many
extensions and declines to describe the terms has told the analyst where to
look.

From 2027, or earlier for banks that adopt the update early, adjust for the
new treatment of purchased loans. Two banks with the same loans may report
different provisions because one bought its book and the other built it. Use
the separate line in the allowance roll-forward to remove acquired
allowances before comparing them [18].

For insurers, follow each accident year over time. Repeated upward revisions
suggest that earlier profit was borrowed. Repeated downward revisions
suggest that profit was stored. Reinsurance can point either way. In the
British study, heavily reinsured insurers made smaller reserve errors [16].
The AIG case shows that a contract labeled reinsurance can also be used to
dress up reserves, so ask whether real risk moved. The public story there
was rising reserves, which many readers would have taken as good news.

### For audit committees and auditors: ask in what order things happened

The most useful question is about order. Was the reserve estimated before
the forecast of earnings, or after it? The banking agencies' policy
statement gives a committee firm ground, since it rejects adjustments made
only to reach a peer median, a target ratio or a budget [2]. A committee can
ask to see the model result, each later adjustment, its date and the person
who approved it.

The Regions order suggests a second control. Line staff had recommended
loans for non-accrual, and senior managers removed them from a report
without written reasons [9]. The author's recommendation is that every
reversal of a staff credit recommendation near quarter-end should go to
someone outside the business line. A short list of overrides may reveal more
than a long model validation.

For securities, the committee should test ability as well as intent. A
statement of intent costs nothing. A liquidity plan that shows the bank can
survive deposit outflows without selling HTM bonds is evidence. If such a
plan relies on borrowing against the bonds, the committee should know their
fair value and not only their book value.

For repurchase and reinsurance deals, ask why the firm chose the more
expensive form. Lehman paid extra for a repo that looked like a sale [11].
AIG paid a $5 million fee for contracts that, on the SEC's account, moved no
risk [14]. When a deal costs more and its main benefit is a line in the
accounts, the accounts are probably the purpose. That inference is the
author's, and it is a reason to investigate further.

### For supervisors and standard setters: measure averages and close the easy exits

Point-in-time measures invite point-in-time behavior. The BIS study
recommends greater use of averages, and it reports earlier evidence that a
move toward quarterly averages undid much of the window dressing seen in the
1980s [13]. The same reasoning applies to any limit or fee that depends on
one date.

The Lehman reform shows what a targeted fix can do. The FASB dropped the
question of whether the transferor held enough collateral to buy replacement
securities. It now looks at the contractual right and duty to repurchase
[12]. An agreement to buy back the same or substantially the same securities
before maturity, at a fixed or determinable price, is treated as a borrowing
if it was made together with the transfer [12]. On the author's reading,
this closes the particular door that Repo 105 used. Transactions that fall
outside those conditions still need close reading.

HTM accounting is harder. Kim, Kim and Ryan suggest that stricter
enforcement of the existing limits may be more feasible than abolishing the
category [5]. Granja and co-authors raise abolition as the more extreme
option. They also recall the concern that marking assets to market amplified
the 2007-2009 crisis [6]. The author's view is that disclosure is the
cheaper first step: the HTM loss, uninsured deposits and equity could be
shown together on one page.

The dispute between the two Federal Reserve studies also points to a gap in
public data. Both rely on confidential files from large banks, and Glancy
writes that direct analysis of loan decisions at small banks would be
valuable [8]. Reports that showed each extension with its paydown, guarantee
and rate change would let outsiders separate real relief from delay. The
author considers this more useful than a bare count of modified loans, which
treats careful and careless lenders alike.

## Criticisms and Limits of the Evidence

**Conservatism may be a virtue.** SunTrust's defenders saw a careful bank,
not a manipulator [1]. Building reserves in good years can also reflect a
real view that bad loans are made in good times, which is how bank
regulators have argued the point [1]. The answer depends on whether the
reader wants accurate income for each period or a cushion. The two aims can
conflict.

**Leniency can create value.** Crosignani and Prazad describe the welfare
effect of extensions as ambiguous. Extending a loan may avoid a wasteful
forced sale, and it may also keep a bad loan alive and crowd out new lending
[7].

**Motive is inferred.** Most studies here show that a choice lines up with
an incentive. They do not observe what managers thought. The enforcement
cases come closer, but they are few, and they were chosen because something
went wrong. The settlements with AIG and the former Regions executive
included no admission [9][15].

**Several papers are preliminary versions.** The New York Fed report and the
Federal Reserve Board papers are circulated to stimulate discussion
[3][7][8]. Later journal versions exist for several studies cited here, and
their figures may differ from the versions read for this topic.

**Rules and samples do not travel freely.** European banks report under IFRS
9 and British insurers worked under older national rules. Their results show
that the incentive exists. They do not measure its size in the United States
today.

## Sources

1. Wall, L. D. & Koch, T. W. (2000). "Bank Loan-Loss Accounting: A Review of
   Theoretical and Empirical Evidence." Federal Reserve Bank of Atlanta,
   Economic Review, Second Quarter 2000, 1-19. Whole article read.
   https://fraser.stlouisfed.org/files/docs/publications/frbatlreview/rev_frbatl_2000_v85no2.pdf [high]

2. Board of Governors of the Federal Reserve System, FDIC, National Credit
   Union Administration & Office of the Comptroller of the Currency.
   "Interagency Policy Statement on Allowances for Credit Losses (Revised
   April 2023)."
   https://www.federalreserve.gov/supervisionreg/srletters/SR2012a1.pdf [high]

3. Kim, S., Kim, S., Kleymenova, A. & Li, R. (2023). "Current Expected Credit
   Losses (CECL) Standard and Banks' Information Production." Finance and
   Economics Discussion Series 2023-063, Federal Reserve Board. Version read;
   later published in The Accounting Review, 101(3), 493-526 (2026).
   https://www.federalreserve.gov/econres/feds/files/2023063pap.pdf [high]

4. Behn, M. & Couaillier, C. (2023). "Same same but different: credit risk
   provisioning under IFRS 9." ECB Working Paper No 2841.
   https://www.ecb.europa.eu/pub/pdf/scpwps/ecb.wp2841~0ef6dff757.en.pdf [high]

5. Kim, S., Kim, S. & Ryan, S. G. (2024). "Banks' Motivations for Designating
   Securities as Held to Maturity." Working paper, March 2024. Version read;
   later published in The Accounting Review, 100(4), 303-330 (2025).
   https://business.columbia.edu/sites/default/files-efs/imce-uploads/ADP/Spring%202024/Kim%20Kim%20Ryan%202024.pdf [high]

6. Granja, J., Jiang, E. X., Matvos, G., Piskorski, T. & Seru, A. (2024).
   "Book Value Risk Management of Banks: Limited Hedging, HTM Accounting, and
   Rising Interest Rates." Becker Friedman Institute Working Paper 2024-37.
   Version read; later published in Journal of Accounting Research (2026).
   https://bfi.uchicago.edu/wp-content/uploads/2024/04/BFI_WP_2024-37.pdf [high]

7. Crosignani, M. & Prazad, S. (2024, revised June 2026). "Extend-and-Pretend
   in the U.S. CRE Market." Federal Reserve Bank of New York Staff Report
   No. 1130.
   https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr1130.pdf [high]

8. Glancy, D. (2026). "Pretend or Amend? On Evergreening in CRE." Finance and
   Economics Discussion Series 2026-025, Federal Reserve Board.
   https://www.federalreserve.gov/econres/feds/files/2026025pap.pdf [high]

9. U.S. Securities and Exchange Commission (May 15, 2015). Order in the matter
   of Thomas A. Neely, Jr., Securities Act Release No. 9772.
   https://www.sec.gov/files/litigation/admin/2015/33-9772.pdf [high]

10. U.S. Securities and Exchange Commission (June 25, 2014). Press Release
    2014-125, on three former Regions Bank senior managers.
    https://www.sec.gov/newsroom/press-releases/2014-125 [high]

11. Valukas, A. R. (March 11, 2010). Report of the Examiner, In re Lehman
    Brothers Holdings Inc., Volume 3, Section III.A.4: Repo 105. Parts used:
    executive summary and introduction, from page 732.
    https://web.stanford.edu/~jbulow/lehmandocs/VOLUME%203.pdf [high]

12. Financial Accounting Standards Board (April 2011). Accounting Standards
    Update No. 2011-03, Transfers and Servicing (Topic 860): Reconsideration
    of Effective Control for Repurchase Agreements.
    https://storage.fasb.org/ASU2011-03.pdf [high]

13. Garcia, L., Lewrick, U. & Secnik, T. (2021). "Is window dressing by banks
    systemically important?" BIS Working Papers No 960. Version read; a later
    version appeared in Journal of Financial Services Research, 64(2),
    231-264 (2023).
    https://www.bis.org/publications/working-paper-960-window-dressing-banks-systemically-important.pdf [high]

14. U.S. Securities and Exchange Commission (February 9, 2006). Complaint, SEC
    v. American International Group, Inc.
    https://www.sec.gov/files/litigation/complaints/comp19560.pdf [high]

15. U.S. Securities and Exchange Commission (February 9, 2006). Press Release
    2006-19, "AIG to Pay $800 Million to Settle Securities Fraud Charges by
    SEC."
    https://www.sec.gov/newsroom/press-releases/2006-19-aig-pay-800-million-settle-securities-fraud-charges-sec [high]

16. Veprauskaite, E. & Adams, M. (2018). "Leverage and reinsurance effects on
    loss reserves in the United Kingdom's property-casualty insurance
    industry." Accounting and Business Research, 48(4), 373-399. Accepted
    manuscript read. https://doi.org/10.1080/00014788.2017.1404440
    https://purehost.bath.ac.uk/ws/files/163416556/ABR_Manuscript_Final_Clean3_October_2017_002_.pdf [high]

17. Federal Deposit Insurance Corporation (2026). Quarterly Banking Profile:
    Third Quarter 2026.
    https://www.fdic.gov/quarterly-banking-profile/quarterly-banking-profile-third-quarter-2026.pdf [high]

18. Financial Accounting Standards Board (November 2025). Accounting Standards
    Update No. 2025-08, Financial Instruments -- Credit Losses (Topic 326):
    Purchased Loans. Parts used: summary and codification amendments,
    pages 1-17.
    https://storage.fasb.org/ASU%202025-08.pdf [high]

## See Also

- `library/accounting-financial-shenanigans/cookie-jar-reserves-and-expense-manipulation.md` --
  reserve roll-forwards and earnings smoothing in general.
- `library/accounting-financial-shenanigans/fair-value-manipulation.md` --
  the companion problem for assets that are marked, including bank Level 3
  discretion in the 2007-2009 crisis.
- `library/accounting-financial-shenanigans/off-balance-sheet-shenanigans.md` --
  special purpose entities and other ways to move obligations out of view.
- `library/accounting-financial-shenanigans/forensic-accounting-methodology.md` --
  how to combine several weak signals into a graded conclusion.
- `library/valuation-screening/valuing-financial-institutions-banks-insurers-balance-sheet-businesses.md` --
  how to value a bank or insurer, including the quality of its starting book value.
- `library/case-studies/silicon-valley-bank-2023-failure.md` -- the full SVB
  case, including the duration risk that the accounting did not show.
- `library/finance/repo-markets-treasury-clearing-and-short-term-funding-plumbing.md` --
  how repurchase agreements work and why they are used.
- `library/industries-sectors/banking-industry-economics.md` -- how banks earn
  money and why credit costs appear slowly.
