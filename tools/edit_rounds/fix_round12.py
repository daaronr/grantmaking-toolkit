"""Round 12 (15 Dec 2026): Fable review section 5, item 5 (finding 24).

Deep-link the figures the review could not find on the linked page, after a second
AI check of each against its source (15 Dec). Rows can now carry several links, one
per figure. Corrections and caveats from that check:
- GWWC: 6x is on the 2023-24 evaluation, 30x on the 2020-22 one (best guess; 9x
  conservative). Retention "about 30% after five years" is the 2023-24 figure; the
  2025 evaluation revises it to about 25% and still falling.
- One for the World: $628 / $4,363 are cost per pledge by channel (the medical figure
  rests on 2 pledges); 44% is derived from the report ($576k of $1.30M), not stated.
- 45.7% of US hens cage-free is June 2025, from USDA data as reported by The Humane
  League in a separate article, not the fulfilment report.
- GiveWell 8x is the November 2025 version of the cost-effectiveness page; the bar
  moved to 6x (GiveWell blog, Jul 2026). GiveWell pages could not be fetched by
  script, so these rest on search excerpts and are tagged as such.
- CGD 0.3 SD and $200 per pupil: working paper PDF p. 29-30; the authors call SDs of
  reading fluency "somewhat dubious".
- Grant sizes: averages (total / grants for a named period), one source per funder.
A person should still spot-check these: see provenance/SPOTCHECK_item5.md.
"""
import sys

P = "/Users/yosemite/githubs/grantmaking-toolkit/index.html"
s = open(P, encoding="utf-8").read()

GW23 = "https://www.givingwhatwecan.org/impact/2023-2024-impact-evaluation"
GW25 = "https://www.givingwhatwecan.org/impact/2025-impact-evaluation"
GW20 = "https://www.givingwhatwecan.org/impact/2020-2022-impact-evaluation#key-results"
OFTW = "https://1fortheworld.org/api/media/file/Impact-Report-2024.pdf"
CGDPDF = "https://www.cgdev.org/sites/default/files/WP668-USAID%20reading%20evals-LJ-1a.pdf"

R = [
# helper for several links per row
(r"""const tagHtml=t=>`<span class="tag" data-tip="${esc(TAGS[t])}">${t}</span>`;""",
 r"""const tagHtml=t=>`<span class="tag" data-tip="${esc(TAGS[t])}">${t}</span>`;
/* A source is one URL, or a list of [label, URL] pairs when different figures in a row sit on different pages. */
const srcLinks=(u,lab,sep=', ')=>Array.isArray(u)?u.map(([l,x])=>`<a href="${esc(x)}">${esc(l)}</a>`).join(sep):`<a href="${esc(u)}">${esc(lab)}</a>`;"""),
# renderers
(r"""${tagHtml(tag)} <a href="${esc(u)}">source</a>`}</li>`""",
 r"""${tagHtml(tag)} ${Array.isArray(u)?'sources: ':''}${srcLinks(u,'source')}`}</li>`"""),
(r"""<td><a href="${esc(u)}">${esc(new URL(u).hostname.replace('www.',''))}</a></td></tr>`).join('');""",
 r"""<td>${Array.isArray(u)?srcLinks(u,'','<br>'):srcLinks(u,new URL(u).hostname.replace('www.',''))}</td></tr>`).join('');"""),
(r"""<td><a href="${esc(u)}">${esc(src)}</a></td></tr>`).join('');""",
 r"""<td>${Array.isArray(u)?esc(src)+':<br>'+srcLinks(u,'','<br>'):srcLinks(u,src)}</td></tr>`).join('');"""),
# tag tooltip
(r"""Not yet checked by a person, and the figure may sit in a linked report rather than on the linked page itself.'""",
 r"""Not yet checked by a person, and the figure may sit in a linked report rather than on the linked page itself. Where a row has several links, each goes to the page holding that figure (second AI check, 15 Dec 2026).'"""),
# META: GWWC
(r"""['Giving What We Can reports a 7× multiplier for 2025 ($16M of counterfactual giving for $2.3M of costs), 6× for 2023–24 and 30× for 2020–22; it values a 10% pledge at about $15,000 counterfactually after discounts (about $100,000 undiscounted), and about 30% of pledgers still record donations after five years.','read','https://www.givingwhatwecan.org/impact'],""",
 r"""['Giving What We Can reports a 7× multiplier for 2025 ($16M of counterfactual giving for $2.3M of costs), 6× for 2023–24 and 30× for 2020–22 (its best guess; 9× conservative). It values a 10% pledge at about $15,000 counterfactually after discounts (about $100,000 undiscounted). Its 2023–24 evaluation found about 30% of pledgers still recording donations after five years; the 2025 evaluation puts this at about 25% and still falling.','read',[['2025','""" + GW25 + r"""'],['2023–24','""" + GW23 + r"""'],['2020–22','""" + GW20 + r"""']]],"""),
# META: Ambitious Impact seed grants
(r"""seed grants are about $150–190k, and about a quarter of incubated charities close within two years.','read','https://coefficientgiving.org/research/how-one-incubator-has-helped-launch-50-high-impact-nonprofits/'],""",
 r"""seed grants are about $150–190k, and about a quarter of incubated charities close within two years.','read',[['Coefficient Giving','https://coefficientgiving.org/research/how-one-incubator-has-helped-launch-50-high-impact-nonprofits/'],['seed grants: Ambitious Impact','https://www.ambitiousimpact.com/']]],"""),
# BENCH: GiveWell bar
(r"""['All','GiveWell funding bar: 6× its benchmark as of May 2026 (8× as of Nov 2025); the benchmark is now doubling consumption at the $2.15/day poverty line, and GiveDirectly\'s flagship cash programme is rated about 3–4× it','read','https://www.givewell.org/how-we-work/our-criteria/cost-effectiveness/cost-effectiveness-models'],""",
 r"""['All','GiveWell funding bar: 6× its benchmark as of May 2026 (8× in the November 2025 version of the same page); the benchmark is now doubling consumption at the $2.15/day poverty line, and GiveDirectly\'s flagship cash programme is rated about 3–4× it','snippet',[['givewell.org: bar and benchmark','https://www.givewell.org/how-we-work/our-criteria/cost-effectiveness/cost-effectiveness-models'],['GiveWell blog, Jul 2026: 8× to 6×','https://blog.givewell.org/2026/07/23/scaling-our-impact-with-support/'],['GiveDirectly report, Nov 2024','https://www.givewell.org/international/technical/programs/givedirectly-cash-for-poverty-relief-program-november-2024-version']]],"""),
# BENCH: cage-free
(r"""['Animals','92% of cage-free pledges due by 2024 fulfilled; 45.7% of US hens cage-free (mid-2025)','read','https://thehumaneleague.org/article/2025-cage-free-fulfillment-report'],""",
 r"""['Animals','92% of cage-free pledges with deadlines of 2024 or earlier fulfilled (global); 45.7% of US hens cage-free in June 2025 (USDA data, reported by The Humane League)','read',[['92%: THL fulfilment report','https://thehumaneleague.org/article/2025-cage-free-fulfillment-report'],['45.7%: THL, Jul 2025','https://thehumaneleague.org/article/45-percent-cage-free-in-the-us']]],"""),
# BENCH: grant sizes
(r"""['Grant practice','Typical grant sizes: Meta Charity Funders $36–66k; EA Infrastructure Fund $35–70k; EA Animal Welfare Fund about $100k; Ambitious Impact seed $150–190k; Coefficient Giving aid policy about $0.5M','read','https://www.ambitiousimpact.com/'],""",
 r"""['Grant practice','Average grant sizes (total ÷ number of grants for the period named; none of these funders publishes a typical size): Meta Charity Funders about $36k (late-2024 round) and $66k (spring 2025); EA Infrastructure Fund about $35k (2024) and $70k (2025 to mid-year); EA Animal Welfare Fund about $100k (Apr–Jun 2025); Ambitious Impact seed grants $150–190k (its stated range); Coefficient Giving aid policy about $0.5M (all grants to date; individual grants run from about $22k to $1.5M, so the median is lower)','read',[['Meta Charity Funders, round 3','https://forum.effectivealtruism.org/posts/Si2sX8ryE67avxxCd/meta-charity-funders-third-round-retrospective'],['Meta Charity Funders, spring 2025','https://forum.effectivealtruism.org/posts/EvQsZdxv5undmAMGx/what-meta-charity-funders-funded-in-spring-2025-fourth-round'],['EA Infrastructure Fund','https://forum.effectivealtruism.org/posts/vzRN2uKAZaKriTWR2/marginal-funding-at-eaif'],['EA Animal Welfare Fund, Apr–Jun 2025','https://funds.effectivealtruism.org/payouts/april-to-june-2025-animal-welfare-fund-grants'],['Ambitious Impact','https://www.ambitiousimpact.com/'],['Coefficient Giving, aid policy','https://coefficientgiving.org/funds/global-aid-policy/']]],"""),
# EVID: pledge attrition
(r"""['Pledge attrition (meta)','About 30% of 10% pledgers still record donations after five years','Giving What We Can impact evaluation','read','https://www.givingwhatwecan.org/impact']];""",
 r"""['Pledge attrition (meta)','About 30% of 10% pledgers still recorded donations after five years in the 2023–24 evaluation; the 2025 evaluation puts it at about 25% and still falling','Giving What We Can impact evaluations','read',[['2023–24','""" + GW23 + r"""'],['2025','""" + GW25 + r"""']]]];"""),
# retention tooltip
(r"""Giving What We Can's impact evaluation (read Dec 2026): about 30% of 10% pledgers still record donations after five years.""",
 r"""Giving What We Can's 2023–24 impact evaluation: about 30% of 10% pledgers still record donations after five years. Its 2025 evaluation puts this at about 25% and still falling."""),
# Teacher preset: CGD deep link and caveat
(r"""(about 0.3 SD for about $200 per pupil; <a href="https://www.cgdev.org/publication/phonics-and-foreign-aid-can-america-teach-world-read">Sandefur et al. 2023, CGD</a>).""",
 r"""(about 0.3 SD for about $200 per pupil; <a href=\"""" + CGDPDF + r"""#page=29">Sandefur et al. 2023, CGD working paper, pp. 27–28</a>; the authors call SD units for reading fluency "somewhat dubious", and the headline gain is about 3 more words read per minute)."""),
# Pledge preset: deep links and caveats
(r"""built from Giving What We Can\'s 2025 impact evaluation (<a href="https://www.givingwhatwecan.org/impact">GWWC impact</a>)""",
 r"""built from Giving What We Can\'s 2025 impact evaluation (<a href=\"""" + GW25 + r"""">GWWC 2025</a>; the per-pledge figures below are in its linked full report)"""),
(r"""One for the World counts only 44% of its money moved as counterfactual""",
 r"""One for the World\'s figures imply that 44% of its money moved is counterfactual ($576k of $1.30M, which it calls a lower bound; <a href=\"""" + OFTW + r"""">2024 impact report</a>, pp. 18 and 22; the $4,363 medical-student figure rests on two pledges)"""),
(r"""only 25–30% of 10% pledgers still record donations five years in (<a href="https://www.givingwhatwecan.org/impact/2023-2024-impact-evaluation">GWWC 2023–24</a>)""",
 r"""only 25–30% of 10% pledgers still record donations five years in (<a href=\"""" + GW23 + r"""">GWWC 2023–24</a>; the 2025 evaluation says about 25% and still falling)"""),
# How this was made
(r"""the page now states one life-years convention for deaths and shows when a per-year bar is comparable.</li>""",
 r"""the page now states one life-years convention for deaths and shows when a per-year bar is comparable. Then "Yes, item 5": every figure the review could not find on its linked page now links to the page that holds it, after a second AI check that also corrected some wording (which Giving What We Can evaluation each figure comes from, the date of the cage-free share, grant sizes as averages for named periods). A person has not yet checked these; the list is in the repo.</li>"""),
]
miss = [a[:90] for a, b in R if s.count(a) != 1]
if miss:
    print("NOT FOUND OR NOT UNIQUE", *miss, sep="\n"); sys.exit(1)
R = [(a, b.replace('<a href=\\"', '<a href="')) for a, b in R]
for a, b in R:
    s = s.replace(a, b)
open(P, "w", encoding="utf-8").write(s)
print("ok", len(R), "replacements")
