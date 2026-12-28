# -*- coding: utf-8 -*-
"""Informational guide pages - topical authority, no geo-targeting.
These chase the high-volume questions people ask BEFORE they search for a salon."""

import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import prices
_P = dict(prices.FULL_SETS)
_R = prices.REFILLS

GUIDES = [
{
 "slug":"lash-extensions-cost-perth",
 "short":"What lashes cost",
 "modified":"2026-12-29",
 "title":"How Much Do Lash Extensions Cost in Perth? (2026 Price Guide)",
 "h1":"What lash extensions<br>actually cost",
 "eyebrow":"Price guide &middot; Perth 2026",
 "desc":"What lash extensions really cost in Perth in 2026 - full set prices, the refill cost most "
        "guides leave out, and what a suspiciously cheap set usually means.",
 "hero":"photos/lash-4.jpg",
 "answer":"At Luxe Beauty Yanchep, in Perth&rsquo;s northern suburbs, a classic full set of lash "
        "extensions is $%d, hybrid $%d, volume $%d and mega volume $%d. Keeping a classic set going "
        "costs $%d for an infill within two weeks or $%d within three. Prices vary a lot between Perth "
        "salons, so compare the infill price as well as the full set."
        % (_P["Classic"], _P["Hybrid"], _P["Volume"], _P["Mega Volume"], _R["Classic"][0], _R["Classic"][1]),
 "lede":"Most price guides quote you a full set and stop there, which is how people end up surprised "
        "three weeks later. Here is the whole picture: what a set costs, what keeping it costs, and "
        "what a price that looks too good usually signals.",
 "sections":[
  ("The honest numbers","""<p>Across Perth in 2026, a classic full set from a qualified technician sits
   roughly between $90 and $180, and volume between $130 and $250. The spread is mostly experience,
   product and how long the technician allows per client &mdash; not suburb.</p>
   <p>For reference, these are the studio's prices, which sit deliberately in the middle of that range:</p>"""),
  ("The cost nobody quotes you","""<p>A full set is the entry fee, not the running cost. Extensions
   shed with your natural lash cycle, so a set needs a refill every two to three weeks to stay looking
   deliberate. That is the number that actually matters to your budget.</p>
   <p><b>Realistically, budget $120 to $150 a month</b> to keep a classic set going &mdash; a full set up
   front, then two refills a month. Over a year that is roughly $1,500 to $1,800. Hybrid, volume and
   mega volume refills cost more in proportion to the set, so budget up accordingly. Anyone who tells
   you otherwise is quoting you the first appointment and hoping you do not do the arithmetic.</p>"""),
  ("What makes one set cost more than another","""<p>Four things, in order of how much they matter:</p>
   <p><b>Time allowed.</b> A proper classic set takes about two hours and volume closer to two and a
   half. A studio charging $70 cannot afford to spend two hours on you, so it will not &mdash; that is
   arithmetic, not cynicism.</p>
   <p><b>Isolation.</b> Every natural lash must be separated before an extension is attached. Skipping
   it is the single fastest way to apply a set, and it is why cheap sets shed in clumps and damage the
   natural lash underneath.</p>
   <p><b>Product.</b> Adhesive is the main variable. Cheap adhesive is harsher, cures unpredictably and
   retains badly.</p>
   <p><b>Experience.</b> Mapping a set to your eye shape is judgement, and judgement is the thing that
   separates a set that suits you from a set that merely stayed on.</p>"""),
  ("When a cheap set is a warning","""<p>A $60 full set is not a bargain, it is a signal. At that price
   the appointment has to be under an hour to be viable, which almost always means lashes glued
   together rather than isolated.</p>
   <p>The cost of that shows up later: natural lashes pulled out as the stuck extensions shed, gaps
   that take a full growth cycle to recover, and sometimes months of wearing nothing. Repairing that
   costs more than the set you saved on.</p>
   <p><b>Ask before you book:</b> how long is the appointment, is the technician certified, and will
   you get a patch test. A studio confident in its work answers all three without hesitating.</p>"""),
 ],
 "faqs":[
  ("How much are lash extensions in Perth?",
   "In 2026, expect $90 to $180 for a classic full set and $130 to $250 for volume from a qualified "
   "technician. At this studio a classic full set is $120, hybrid $140, volume $160 and mega volume $180."),
  ("How much do lash refills cost?",
   "For a classic set, a two-week refill is $60 and a three-week refill is $75. Hybrid, volume and "
   "mega volume refills are priced in the same proportion to their full set. Left past about four weeks, too little of "
   "the original set remains and it is usually priced as a new full set."),
  ("How much should I budget per month for lash extensions?",
   "Around $120 to $150 a month once you are maintaining a classic set, which is roughly two refills. The first "
   "month costs more because it includes the full set."),
  ("Are cheap lash extensions worth it?",
   "Usually not. Below about $80 a full set the appointment has to be rushed to be profitable, and the "
   "corner most often cut is isolation - which is what causes damage to your natural lashes. Repairing "
   "that costs far more than the difference."),
 ],
 "cta":"Straight pricing, no packages and no pressure. Have a look at the full menu.",
},
{
 "slug":"classic-vs-hybrid-vs-volume-lashes",
 "short":"Classic, hybrid or volume",
 "modified":"2026-12-29",
 "title":"Classic vs Hybrid vs Volume Lashes: The Difference, Side by Side",
 "h1":"Classic vs hybrid<br>vs volume lashes",
 "eyebrow":"Lash styles explained",
 "desc":"Classic is one extension per lash. Volume is a fan of finer ones. Hybrid is a mix of both. "
        "A side-by-side table, prices, and which suits your natural lashes.",
 "answer":"<b>Classic</b> lashes are one extension on each natural lash: longer and more defined, "
        "not much fuller. <b>Volume</b> lashes are a fan of two or more much finer extensions on each "
        "natural lash: fuller, softer and darker. <b>Hybrid</b> lashes are a mix of classic and volume "
        "in the one set, and sit between the two. <b>Mega volume</b> uses bigger fans again for the "
        "fullest look.",
 "hero":"photos/lash-1.jpg",
 "lede":"The names describe how many extensions go on each natural lash, not how dramatic the result "
        "is. Once that clicks, choosing is much easier &mdash; and the right answer depends more on "
        "your own lashes than on the look you saw online.",
 "sections":[
  ("What the names actually mean","""<p><b>Classic</b> is one extension on one natural lash. It adds
   length and definition without density &mdash; your lash line, better. If you want people to say you
   look well rather than notice your lashes, this is it.</p>
   <p><b>Hybrid</b> mixes classic extensions with lightweight fans, roughly half and half. The mix
   creates texture and fills gaps, which makes it the most forgiving option for sparse or uneven lash lines.</p>
   <p><b>Volume</b> uses fans of several ultra-fine extensions on each natural lash. Because each
   filament is far thinner, a fan of five can weigh less than one thick classic extension. That is the
   part people get wrong: volume is not heavier, it is denser.</p>
   <p><b>Mega volume</b> pushes that further with larger fans of even finer extensions, for a dark,
   full lash line. It needs healthy natural lashes to carry it.</p>"""),
  ("Side by side",None),
  ("Head to head","""<p><b>Classic vs volume lashes.</b> Classic adds length and definition, and your
   lash line stays about as full as it is now. Volume adds fullness, because every natural lash carries
   a fan instead of a single extension. Choose classic if you want it to look like you were born with
   good lashes. Choose volume if you want a fuller, darker lash line.</p>
   <p><b>Classic vs hybrid lashes.</b> A hybrid set is a classic set with volume fans mixed through it.
   It looks fuller and more textured than classic and hides gaps better. If your natural lashes are
   sparse or uneven, hybrid is usually the better pick. If they are dense, classic looks cleaner.</p>
   <p><b>Hybrid vs volume lashes.</b> Hybrid mixes single extensions and fans, so you see some separate
   lashes with fullness between them. Volume is fans only, so the lash line looks even, soft and full
   from end to end. Hybrid is the lighter-looking of the two.</p>
   <p><b>Volume vs mega volume lashes.</b> Both are all fans. Mega volume uses more and finer
   extensions in each fan, for the darkest and fullest result. It asks the most of your natural lashes,
   so it only suits lashes that are strong and healthy.</p>
   <p><b>A classic and volume mix</b> has a name: that is a hybrid set.</p>"""),
  ("How to choose","""<p>Start with what you have. Count matters more than length: a sparse lash line
   will look gappy with classic no matter how well it is applied, because there is nothing to fill the
   gaps with. That is what hybrid and volume are for.</p>
   <p>If your natural lashes are dense and healthy, classic will look clean and you can go heavier
   later. If they are fine or sparse, hybrid is usually the honest recommendation.</p>
   <p><b>The most common first-set regret is starting with mega volume.</b> It is the most dramatic
   option, it photographs well, and it is the hardest to live with if you were expecting subtle. You
   can always go heavier next time; you cannot un-see a set that feels like too much.</p>"""),
  ("Weight, and why it matters","""<p>Every extension is carried by one natural lash, and a natural
   lash can only carry so much before it is stressed. This is the single thing that separates a set
   that grows out cleanly from one that leaves gaps.</p>
   <p>It is also why a technician may decline the set you asked for. If your natural lashes cannot
   carry mega volume, applying it anyway produces a spectacular two weeks followed by months of
   recovery. A studio that maps to what your lashes can actually hold is protecting your next ten
   sets, not upselling you.</p>"""),
 ],
 "faqs":[
  ("What is the difference between classic and volume lashes?",
   "Classic is one extension per natural lash for length and definition. Volume uses a fan of several "
   "much finer extensions per natural lash for density and softness. Volume is denser but not "
   "necessarily heavier, because each filament is far thinner."),
  ("Are volume lashes heavier than classic?",
   "Usually not. The filaments used in a volume fan are much finer, so a fan of five can weigh less "
   "than a single thick classic extension. Weight depends on the diameter used, not the style name."),
  ("Which lash style is best for sparse lashes?",
   "Hybrid, generally. The mix of classic extensions and fans fills gaps that classic alone would leave "
   "visible, without the density of full volume."),
  ("What is a classic and volume lash mix called?",
   "A hybrid set. It mixes single classic extensions with volume fans across the lash line, which "
   "gives more fullness and texture than classic and looks lighter than full volume."),
  ("What is the difference between classic and hybrid lashes?",
   "Classic is one extension on every natural lash. Hybrid adds volume fans in among the classic "
   "extensions, so it looks fuller and more textured and covers gaps better."),
  ("What is the difference between hybrid and volume lashes?",
   "Hybrid is a mix of single extensions and fans. Volume is fans only. Volume looks more even and "
   "full from end to end, and hybrid looks a little lighter and more textured."),
  ("What is the difference between volume and mega volume lashes?",
   "Both use fans. Mega volume uses more and finer extensions in each fan for a darker, fuller lash "
   "line, and needs strong natural lashes to carry it."),
  ("What should I get for my first set?",
   "Classic or hybrid. Both are natural enough to live with while you work out what you like, and you "
   "can go heavier next time. Starting with mega volume is the most common first-set regret."),
  ("How much do the different lash styles cost?",
   "At this studio: classic $120, hybrid $140, volume $160 and mega volume $180 for a full set. A two-week "
   "refill is half the price of the full set &mdash; $60, $70, $80 and $90 &mdash; and three-week refills "
   "scale the same way."),
 ],
 "cta":"Unsure which your natural lashes can carry? That is exactly what the consultation is for.",
},
]

TABLES = {
 "classic-vs-hybrid-vs-volume-lashes": (
   ["","Classic","Hybrid","Volume","Mega volume"],
   [["Per natural lash","1 extension","Mix of 1 and fans","Fan of 2&ndash;5","Fan of 6&ndash;15"],
    ["Look","Defined, natural","Textured, full","Dense, soft","Dark, dramatic"],
    ["Adds","Length","Length and some fullness","Fullness","The most fullness"],
    ["Full set","$120","$140","$160","$180"],
    ["Two-week refill","$60","$70","$80","$90"],
    ["Suits","Dense natural lashes","Sparse or uneven","Most lash types","Healthy, strong lashes"],
    ["First set?","Yes","Yes","Maybe","Rarely"]]),
}

# ---- guides added 2026-11-09 live in guides_more.py ----
from guides_more import MORE_GUIDES, MORE_TABLES
GUIDES += MORE_GUIDES
TABLES.update(MORE_TABLES)
