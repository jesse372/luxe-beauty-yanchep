# -*- coding: utf-8 -*-
"""
Per-suburb source data for Luxe Beauty Yanchep local SEO pages.

RULES (2026-12-29 pass):
  * Ten suburbs get a page: the ones within about 20 minutes by road. Everything further out
    lives on the hub (areas-we-serve.html). FOLDED lists the old page slugs that now forward there.
  * Only facts that can be checked. Road distance and drive time come from open map routing
    (OSRM on OpenStreetMap data, suburb centre to central Yanchep, measured 2026-12-29) and are
    rounded. Stations, roads and beaches are real and public.
  * NO claims about who the clients are or where they come from ("most of the client list lives
    in X"). Nobody has counted that. Write what the trip is like and who the studio suits.
  * NO "closest salon" claims and never name another business.
  * The photos are stock: never say the gallery shows client work.
  * Prices and hours are read from prices.py / hours.py, never typed here.
If you add a suburb, write real copy for it. Do not copy another block and swap the name.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hours, prices

_P = dict(prices.FULL_SETS)
_R = prices.REFILLS
C, H, V, M = _P["Classic"], _P["Hybrid"], _P["Volume"], _P["Mega Volume"]
R2, R3, RF = _R["Classic"]                      # classic refills: two week, three week, foreign

def _late():
    """'9pm on Monday and Tuesday, 6pm on Wednesday and 7:30pm on Thursday' - days that close after 5pm."""
    groups = []
    for day, _, c in hours.HOURS:
        if c <= "17:00": continue
        if groups and groups[-1][1] == c: groups[-1][0].append(day)
        else: groups.append([[day], c])
    bits = ["%s on %s" % (hours.ampm(c), " and ".join(d)) for d, c in groups]
    return ", ".join(bits[:-1]) + " and " + bits[-1] if len(bits) > 1 else bits[0]
LATE = _late()
_sat = [h for h in hours.HOURS if h[0] == "Saturday"]
SAT = "%s to %s" % (hours.ampm(_sat[0][1]), hours.ampm(_sat[0][2])) if _sat else ""

# Old suburb pages folded into the hub on 2026-12-29 (20 to 30 minutes away, each with plenty of
# lash salons closer to home). build_seo.py writes a forwarding stub for each.
FOLDED = ["banksia-grove", "carramar", "kinross", "currambine", "joondalup", "burns-beach",
          "iluka", "connolly", "ocean-reef", "mullaloo", "tapping", "wanneroo"]

# Tier A = individual page. km and mins are BY ROAD (see the rules above).
TIER_A = [
{
 "slug":"eglinton","name":"Eglinton","postcode":"6034","km":7,"mins":"8",
 "route":"north on Marmion Avenue",
 "train":"Eglinton Station is on the Yanchep Line. Yanchep Station is the next stop north.",
 "hero":"photos/lash-1.jpg",
 "desc":"Lash extensions about 8 minutes from Eglinton. Private Yanchep studio, one client at a time. "
        "Classic sets $%d, infills from $%d, brows from $25. Book online." % (C, R2),
 "intro":"Eglinton is the next suburb south of Yanchep. The studio is about 7 km away by road, "
   "which is under ten minutes north on Marmion Avenue. No freeway and no shopping-centre car park.",
 "angle_h":"A lash appointment that fits a school day",
 "angle":"A short drive changes what a lash appointment costs you in time. A classic full set takes "
   "about two hours. With eight minutes each way, the whole thing fits between school drop-off and "
   "pick-up with room to spare. An infill is about an hour, so it fits in a lunch break.",
 "local":"The Allara and Amberton Beach estates sit either side of Marmion Avenue, so most of Eglinton "
   "is one turn from the road that runs to Yanchep.",
 "faqs":[
  ("How far is the studio from Eglinton?",
   "About 7 km by road, or roughly eight minutes north on Marmion Avenue outside peak times. "
   "The exact address is sent with your booking confirmation."),
  ("Can I get a full set done during school hours?",
   "Yes. A classic full set takes about two hours and volume up to two and a half. From Eglinton "
   "that leaves plenty of time either side of a 9am to 3pm day. Pick a morning time when you book online."),
  ("Can I get to the studio from Eglinton by train?",
   "Eglinton Station and Yanchep Station are one stop apart on the Yanchep Line. The studio is a "
   "private home studio and its address is only sent on booking, so ask when you book whether it is "
   "practical from the station. Most people drive."),
 ],
},
{
 "slug":"two-rocks","name":"Two Rocks","postcode":"6037","km":8,"mins":"10",
 "route":"south on Two Rocks Road",
 "train":"There is no station in Two Rocks. Yanchep Station is the end of the Yanchep Line.",
 "hero":"photos/lash-3.jpg",
 "desc":"Lash extensions about 10 minutes from Two Rocks. Private Yanchep studio, one client at a "
        "time. Classic sets $%d, infills from $%d, brows from $25. Book online." % (C, R2),
 "intro":"Two Rocks is the last suburb on this stretch of coast, and Yanchep is the next one south. "
   "The studio is about 8 km away by road, roughly ten minutes down Two Rocks Road.",
 "angle_h":"Lashes without the long drive south",
 "angle":"The usual way south from Two Rocks runs through Yanchep. A lash appointment here saves the "
   "rest of the drive to Butler, Clarkson or Joondalup, there and back. That matters most for infills, "
   "which come around every two to three weeks and take about an hour.",
 "local":"Two Rocks is a marina town. If you are on a boat or in the water most weekends, say so at "
   "your consultation. Salt and wind are hard on lash adhesive, and a lighter set on a two week infill "
   "cycle usually copes better than a heavy one.",
 "faqs":[
  ("How far is the studio from Two Rocks?",
   "About 8 km by road, or roughly ten minutes south on Two Rocks Road. There is no freeway on the way."),
  ("Is it worth booking a standing infill time from Two Rocks?",
   "If you plan to keep a set going, yes. Infills are needed every two to three weeks. A classic "
   "infill is $%d within two weeks and $%d within three. Booking the next one before you leave holds "
   "a time that suits you." % (R2, R3)),
  ("Do lash extensions cope with boating and salt spray?",
   "Yes, after the first 24 hours. Rinse your lashes with fresh water after a day on the water and "
   "brush them through once dry. Expect to need infills closer to every two weeks than every three."),
 ],
},
{
 "slug":"alkimos","name":"Alkimos","postcode":"6038","km":11,"mins":"13",
 "route":"north on Marmion Avenue",
 "train":"Alkimos Station is on the Yanchep Line. Yanchep Station is two stops north.",
 "hero":"photos/lash-5.jpg",
 "desc":"Lash extensions about 13 minutes from Alkimos, with evening times Monday, Tuesday and "
        "Thursday. Private Yanchep studio. Classic sets $%d, infills from $%d." % (C, R2),
 "intro":"Alkimos is about 11 km south of the studio by road, around thirteen minutes up Marmion "
   "Avenue from Shorehaven, Trinity or Alkimos Beach. The drive is one road with no freeway.",
 "angle_h":"Evening appointments, a short drive north",
 "angle":"If you work days or shifts, the hard part of a two-hour lash appointment is finding the two "
   "hours. The studio is open until %s. Only one client is booked at a time, so a 6pm start "
   "means a 6pm start." % LATE,
 "local":"Alkimos is a beach suburb, and beach days are hard on lashes. Sunscreen does more damage "
   "than salt water. Keep oily sunscreen away from the lash line and rinse with fresh water after a "
   "swim. There is more in the guide to "
   "<a href=\"swimming-with-lash-extensions.html\">swimming with lash extensions</a>.",
 "faqs":[
  ("How far is Yanchep from Alkimos?",
   "The studio is about 11 km from the middle of Alkimos by road, or roughly thirteen minutes north on "
   "Marmion Avenue outside peak times."),
  ("Do you have evening appointments?",
   "Yes. The studio is open until %s. Live times are shown when you book online." % LATE),
  ("Which lash set suits someone at the beach a lot?",
   "Usually classic or hybrid. Lighter extensions put less load on each bond than dense fans, so "
   "they cope better with salt, sunscreen and daily rinsing. If you swim most days, plan on infills "
   "every two weeks."),
 ],
},
{
 "slug":"jindalee","name":"Jindalee","postcode":"6036","km":15,"mins":"16",
 "route":"north on Marmion Avenue",
 "train":"There is no station in Jindalee. The nearest are Butler and Alkimos, both on the Yanchep Line.",
 "hero":"photos/lash-2.jpg",
 "desc":"Lashes and brows about 16 minutes from Jindalee. Private Yanchep studio, one client at a "
        "time. Classic sets $%d. Brow shape and tint with a lash tint $60." % C,
 "intro":"Jindalee is a small coastal suburb between Butler and Alkimos. The studio is about 15 km "
   "north by road, roughly sixteen minutes on Marmion Avenue.",
 "angle_h":"Lashes and brows in one trip",
 "angle":"A sixteen minute drive is easy for a full set. It makes less sense for a ten minute brow "
   "tidy, so the menu is built to combine. A brow shape is $25 and a brow shape and tint is $40 when "
   "added to any lash set or infill. Not wearing extensions? A brow shape and tint with a lash tint "
   "is $60 on its own and takes about 45 minutes.",
 "local":"Jindalee is mostly homes and beach, and Marmion Avenue runs along its eastern edge. Turn "
   "north and the same road takes you all the way to Yanchep.",
 "faqs":[
  ("How far is the studio from Jindalee?",
   "About 15 km by road, or roughly sixteen minutes north on Marmion Avenue outside peak times."),
  ("Can I book lashes and brows in the same visit?",
   "Yes. Brow shaping and tinting are add-ons to any lash set or infill, so one trip covers both. "
   "Choose the add-on when you book online so the time is set aside."),
  ("Can I book brows without lash extensions?",
   "Yes, as a package. A brow shape and tint with a lash tint is $60 and can be booked on its own. "
   "The brow shape and the tints by themselves are add-ons to a lash appointment."),
 ],
},
{
 "slug":"butler","name":"Butler","postcode":"6036","km":14,"mins":"16",
 "route":"north on Marmion Avenue",
 "train":"Butler Station is on the Yanchep Line. Yanchep Station is three stops north.",
 "hero":"photos/lash-4.jpg",
 "desc":"Lash extensions about 16 minutes from Butler. A private Yanchep studio, not a salon floor. "
        "One client at a time. Classic $%d, hybrid $%d, volume $%d." % (C, H, V),
 "intro":"Butler is about 14 km south of the studio by road. It is roughly sixteen minutes up Marmion "
   "Avenue from Brighton Village or the station side.",
 "angle_h":"A private room instead of a salon floor",
 "angle":"Butler has lash salons of its own, so the reason to drive north is the format, not the "
   "distance. This is a home studio with one bed. Nobody else is booked while you are there, the same "
   "technician does every set and infill, and the appointment starts at the time on your booking.",
 "local":"Morning traffic in the corridor mostly runs south towards Joondalup and Perth. Heading north "
   "from Butler to Yanchep is usually the quiet direction.",
 "faqs":[
  ("How far is the studio from Butler?",
   "About 14 km by road, or roughly sixteen minutes north on Marmion Avenue outside peak times."),
  ("Why drive to Yanchep when there are lash salons in Butler?",
   "Only if the format suits you better. One client at a time in a private room, the same technician "
   "every visit, and published prices. If your local salon is working for you, stay there."),
  ("Can you infill lashes that were done at a Butler salon?",
   "Yes. It is booked as a foreign lash refill, which includes a tidy-up of the existing set. For a "
   "classic set it is $%d. Send a photo before you book if you are not sure it can be filled." % RF),
 ],
},
{
 "slug":"merriwa","name":"Merriwa","postcode":"6030","km":17,"mins":"19",
 "route":"west to Marmion Avenue, then north",
 "train":"There is no station in Merriwa. The nearest are Butler and Clarkson, both on the Yanchep Line.",
 "hero":"photos/brow-1.jpg",
 "desc":"Lash extensions about 19 minutes from Merriwa. Private Yanchep studio with published "
        "prices: classic sets $%d, two week infills $%d. One client at a time." % (C, R2),
 "intro":"Merriwa is about 17 km from the studio by road. Allow roughly nineteen minutes: out to "
   "Marmion Avenue, then north through Butler and Alkimos.",
 "angle_h":"Know the running cost before you start",
 "angle":"From Merriwa the full set is the easy part. The real commitment is the infills. They come "
   "around every two to three weeks, take about an hour, and mean a nineteen minute drive each way. "
   "For a classic set that is $%d or $%d each time, so roughly $%d to $%d a month. It is better to "
   "know that before the first appointment than after it." % (R2, R3, 2 * R2, 2 * R3),
 "local":"Merriwa sits just inland of Quinns Rocks, with Connolly Drive on one side and Marmion "
   "Avenue on the other. Either gets you heading north.",
 "faqs":[
  ("How long does it take to get to the studio from Merriwa?",
   "About nineteen minutes outside peak times. It is roughly 17 km by road, most of it on Marmion Avenue."),
  ("What does it cost to keep a set of lashes going?",
   "A classic full set is $%d. After that, a classic infill is $%d within two weeks or $%d within "
   "three. Hybrid, volume and mega volume infills are priced in proportion to the set. All prices "
   "are on the lash infills page." % (C, R2, R3)),
  ("My natural lashes were damaged by a previous set. Can I still book?",
   "Yes, and say so when you book. Your lashes are looked at before anything is applied. If they need "
   "a few weeks to recover first, you will be told that plainly."),
 ],
},
{
 "slug":"quinns-rocks","name":"Quinns Rocks","postcode":"6030","km":18,"mins":"21",
 "route":"north on Marmion Avenue",
 "train":"There is no station in Quinns Rocks. The nearest are Butler and Clarkson, both on the Yanchep Line.",
 "hero":"photos/lash-1.jpg",
 "desc":"Lash extensions about 21 minutes from Quinns Rocks, with honest advice for people who swim. "
        "Private Yanchep studio. Classic sets $%d, infills from $%d." % (C, R2),
 "intro":"Quinns Rocks is about 18 km down the coast from the studio. By road it is roughly twenty-one "
   "minutes, out to Marmion Avenue and north.",
 "angle_h":"Lashes that have to survive the beach",
 "angle":"If you live in Quinns Rocks there is a fair chance you are in the ocean a lot. That does "
   "not rule extensions out. It changes the advice. Wait 24 hours after a set before you swim. Rinse "
   "with fresh water afterwards. Keep oily sunscreen off the lash line. A classic or hybrid set "
   "usually holds up better than heavy volume.",
 "local":"The full version, including chlorine, goggles and what to do after a swim, is in the guide "
   "to <a href=\"swimming-with-lash-extensions.html\">swimming with lash extensions</a>.",
 "faqs":[
  ("How far is Quinns Rocks from the Yanchep studio?",
   "About 18 km by road, or roughly twenty-one minutes outside peak times, most of it north on Marmion Avenue."),
  ("Will swimming at the beach ruin my lash extensions?",
   "No. Salt water does not dissolve cured adhesive. Stay out of the water for the first 24 hours, "
   "rinse with fresh water after each swim and brush your lashes once they are dry. People who swim "
   "most days usually need infills every two weeks instead of three."),
  ("Which lash set holds up best if I swim every day?",
   "A classic or hybrid set. Each bond carries less than it would under a dense volume fan, so the "
   "set copes better with salt water and daily rinsing."),
 ],
},
{
 "slug":"ridgewood","name":"Ridgewood","postcode":"6030","km":18,"mins":"19",
 "route":"north on the Mitchell Freeway to Romeo Road, then Marmion Avenue",
 "train":"There is no station in Ridgewood. The nearest are Butler and Clarkson, both on the Yanchep Line.",
 "hero":"photos/brow-2.jpg",
 "desc":"Lash extensions and brows about 19 minutes from Ridgewood. Private Yanchep studio, one "
        "client at a time, free patch test. Classic sets $%d. Book online." % C,
 "intro":"Ridgewood is about 18 km from the studio by road, roughly nineteen minutes. The quick way "
   "is the Mitchell Freeway north to where it ends at Romeo Road, then across to Marmion Avenue.",
 "angle_h":"Plan the patch test into the trip",
 "angle":"If it is your first time with lash extensions or a tint, you need a patch test at least "
   "24 hours before the appointment. It takes two minutes and it is free. From Ridgewood that is a "
   "second trip, so tie it to something else you are doing up this way. It is not worth skipping.",
 "local":"Ridgewood is inland of Merriwa, next to the freeway. Since the freeway was extended to Romeo "
   "Road, most of the drive north is on it.",
 "faqs":[
  ("How far is the studio from Ridgewood?",
   "About 18 km by road, or roughly nineteen minutes outside peak times using the Mitchell Freeway "
   "and Marmion Avenue."),
  ("Do I need a patch test before my first appointment?",
   "Yes, if you have not had lash extensions or a tint before. It is done at least 24 hours ahead, "
   "takes two minutes and is free. Message the studio to arrange a time."),
  ("What brow treatments can I add to a lash appointment?",
   "A brow shape, which is a wax and tweeze, is $25. A brow shape and tint is $40. Both are add-ons "
   "to any lash set or infill. A lash tint is also $25 as an add-on."),
 ],
},
{
 "slug":"clarkson","name":"Clarkson","postcode":"6030","km":21,"mins":"20",
 "route":"north on the Mitchell Freeway to Romeo Road, then Marmion Avenue",
 "train":"Clarkson Station is on the Yanchep Line. Yanchep Station is four stops north.",
 "hero":"photos/lash-5.jpg",
 "desc":"Lash extensions about 20 minutes from Clarkson by freeway. Private Yanchep studio, one "
        "client at a time, the same technician every visit. Classic sets $%d." % C,
 "intro":"Clarkson is about 21 km south of the studio. By road it is roughly twenty minutes: the "
   "Mitchell Freeway north to Romeo Road, then Marmion Avenue into Yanchep.",
 "angle_h":"An honest answer about the drive",
 "angle":"Clarkson has plenty of lash salons, and for most people the closest good one is the right "
   "choice. This studio is worth twenty minutes if you want something a busy salon cannot give you: "
   "one client in the building, the same technician every visit, and an appointment that starts at "
   "the time on your booking.",
 "local":"The freeway now runs past Clarkson to Romeo Road in Alkimos, so most of the "
   "trip north is freeway.",
 "faqs":[
  ("How far is Yanchep from Clarkson?",
   "The studio is about 21 km from Clarkson by road, or roughly twenty minutes outside peak times "
   "using the Mitchell Freeway and Marmion Avenue."),
  ("Why drive to Yanchep when Clarkson has lash salons?",
   "For the format. One client at a time, the same technician every visit, a consultation before "
   "anything is applied, and published prices. If your local salon is working for you, stay there."),
  ("Is the drive worth it for infills as well as the full set?",
   "Be honest with yourself about that before you start. Infills are every two to three weeks and "
   "take about an hour. If a forty minute round trip that often will not suit you, a salon closer to "
   "home will."),
 ],
},
{
 "slug":"mindarie","name":"Mindarie","postcode":"6030","km":20,"mins":"22",
 "route":"north on Marmion Avenue",
 "train":"There is no station in Mindarie. The nearest is Clarkson, on the Yanchep Line.",
 "hero":"photos/lash-2.jpg",
 "desc":"Lash extensions about 22 minutes from Mindarie. Private Yanchep studio for everyday sets "
        "and wedding or event lashes. Classic $%d, hybrid $%d, volume $%d." % (C, H, V),
 "intro":"Mindarie is about 20 km from the studio by road. Allow roughly twenty-two minutes north on "
   "Marmion Avenue from the marina end of the suburb.",
 "angle_h":"Lashes for a wedding or an event",
 "angle":"Event lashes need different timing to everyday lashes. Book them three to five days "
   "before, not the morning of. That gives the adhesive time to cure and leaves room to adjust "
   "anything. For a wedding, have a trial set six to eight weeks ahead so the final appointment is "
   "an infill and not a first set.",
 "local":"The timeline, which style suits photos and how lashes cope with tears are covered in the "
   "guide to <a href=\"wedding-lash-extensions.html\">wedding lash extensions</a>.",
 "faqs":[
  ("How far is the studio from Mindarie?",
   "About 20 km by road, or roughly twenty-two minutes north on Marmion Avenue outside peak times."),
  ("When should I book lashes before a wedding or event?",
   "Three to five days before. The adhesive has fully cured, any early shedding has settled and "
   "there is still time to fix something. Avoid the day before and the morning of."),
  ("Which lash set looks best in photos?",
   "Usually hybrid or volume. They give a fuller lash line that still reads as lashes on camera. "
   "A classic set is the pick if you want it to look like nothing has been done."),
 ],
},
]

# Tier B = covered properly on the hub page, no individual page.
TIER_B = [
 ("Nowergup","6032",10.8,"12"),("Banksia Grove","6031",22.0,"27"),("Carramar","6031",22.5,"27"),
("Neerabup","6031",19.6,"21"),("Tamala Park","6030",19.7,"21"),
 ("Burns Beach","6028",20.9,"23"),("Kinross","6028",21.0,"23"),("Iluka","6028",21.9,"24"),
 ("Currambine","6028",22.8,"25"),("Connolly","6027",23.3,"25"),("Tapping","6065",23.8,"26"),
 ("Ocean Reef","6027",25.2,"27"),("Joondalup","6027",25.3,"27"),("Ashby","6065",25.9,"28"),
 ("Heathridge","6027",26.8,"29"),("Edgewater","6027",27.0,"29"),("Sinagra","6065",27.1,"29"),
 ("Mullaloo","6027",27.6,"30"),("Wanneroo","6065",27.7,"30"),("Beldon","6027",27.8,"30"),
 ("Craigie","6025",29.0,"31"),("Kallaroo","6025",29.1,"31"),("Hocking","6065",29.4,"32"),
 ("Pearsall","6065",29.5,"32"),("Padbury","6025",30.1,"33"),("Hillarys","6025",30.7,"33"),
 ("Woodvale","6026",31.0,"33"),("Wangara","6065",32.5,"35"),("Kingsley","6026",32.6,"35"),
 ("Sorrento","6020",32.8,"35"),("Duncraig","6023",34.0,"36"),("Greenwood","6024",34.5,"37"),
 ("Marmion","6020",34.6,"37"),("Madeley","6065",35.1,"37"),("Darch","6065",35.3,"38"),
 ("Landsdale","6065",35.4,"38"),("Watermans Bay","6020",35.5,"38"),("Hamersley","6022",35.8,"38"),
 ("Warwick","6024",36.5,"39"),("North Beach","6020",36.5,"39"),("Carine","6020",36.8,"39"),
 ("Alexander Heights","6064",37.4,"40"),("Marangaroo","6064",37.5,"40"),("Girrawheen","6064",37.7,"40"),
 ("Trigg","6029",37.7,"40"),("Karrinyup","6018",38.3,"41"),("Koondoola","6064",39.4,"42"),
 ("Pinjar","6078",20.9,"25"),("Gnangara","6077",32.7,"36"),("Muchea","6501",31.9,"34"),
 ("Bullsbrook","6084",38.1,"41"),
]
