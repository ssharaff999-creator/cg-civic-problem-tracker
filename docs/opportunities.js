// Curated by hand after reading the actual headlines across 9 days of data
// (not the auto-classifier's broad buckets) -- updated 2026-12-12.
// Discipline: lead with who pays and how fast, not just "is this a problem."
window.STARTUP_OPPORTUNITIES = [
  {
    lead: true,
    title: "WardJeet — the Corporator's Garbage & Drain Report Card",
    based_on: "Across all 9 tracked days and ~20 districts, garbage/cleanliness and open-drain complaints are the single most repeated story of any kind -- Raipur (\"260 trucks, 880 workers, still doesn't get fixed\"), Rajnandgaon (5 separate garbage/drain stories in one week), Ambikapur, Balod, Dhamtari, Birgaon. And right now it's not background noise -- Chhattisgarh's Nagar Nigam/Nagar Panchayat elections are running this month (candidate lists, ward nominations, mayor contests all live in the data, voting ~Dec 23, counting ~Dec 27), and voters are naming this exact issue as the deciding factor (\"pollution and overflowing drains are the biggest issue\" -- Birgaon nigam election coverage).",
    why_now: "A civic body election happens once every 5 years. For the next 2 weeks every candidate wants a visible point of difference, and every winner needs a fast, cheap way to show results in their first 90 days or risk looking exactly like the corporator they replaced. That urgency does not repeat until 2031 -- sell into it now or lose the window.",
    problem: "Garbage and drainage failures are hyper-local (ward by ward, even street by street) but corporators have no structured way to log, geotag, or show progress on complaints in their own ward -- so every resolved complaint is invisible, and every unresolved one becomes campaign ammunition against them.",
    product: "A WhatsApp number for the ward: a resident sends a photo of a garbage pile or overflowing drain, AI auto-tags category/location/severity, logs a timestamped ticket, and nags municipal staff until it's closed. The corporator gets a live dashboard and an auto-generated weekly \"report card\" image (X complaints resolved, average Y days) they can post on their own social media -- civic tool and campaign asset in one.",
    buyer: "Not the Nagar Nigam (12+ month tender cycle, committee sign-off, zero urgency). Sell directly to the individual candidate/corporator -- their own money, their own decision, 48-hour close, because their political survival is the motive. ~170 urban local bodies in Chhattisgarh x 30-40 wards each = thousands of individual buyers, and they are all deciding RIGHT NOW.",
    revenue: "Rs 5,000-15,000/month per corporator (cheaper than one local newspaper ad), or a Rs 25,000-50,000 one-time 'digital campaign package' for the last 2 weeks before voting. Once a party notices a few of their candidates winning the optics war with it, the bigger deal is a white-label version sold to the party's own state digital-campaign cell -- one deal, hundreds of seats, but slower; treat that as the upsell, not the opening move.",
    demo: "5-7 days for a working WhatsApp intake + a 1-ward demo dashboard using this very project's AI-classification pipeline as the backend -- it's already 80% built.",
    first_move: "Pick 5-10 candidates contesting in Raipur/Bhilai-Charoda/Birgaon wards (already named in the Dec 9-10 data), demo it to them in person before Dec 23 voting, close 2-3 paid pilots before results on Dec 27.",
  },
  {
    title: "Civic Pulse — AI Early-Warning Dashboard for District Administration",
    based_on: "This tracker itself: 301 of 726 articles across 9 days were systemic administration/service problems, spanning 20+ districts.",
    problem: "Officers find out about local service failures only when a story breaks or a protest happens -- by which point it's a reputational problem, not a preventable one.",
    product: "A daily AI pipeline reading local news (and later citizen complaints, RTI replies, inspection PDFs), geotagged to block/ward, aging unresolved issues, escalating anything stale past a threshold -- pushed as a morning briefing to the Collector/Commissioner.",
    demo: "This dashboard already is the demo.",
  },
  {
    title: "VerifyGov — Citizen-Facing Scam Shield",
    based_on: "A recurring category across the data: fake police-recruitment rackets, investment Ponzi schemes (Mahadev betting app case), association-fund fraud.",
    problem: "Citizens have no fast way to check whether a 'government job offer' or investment scheme is real before they pay.",
    product: "A WhatsApp bot that flags known scam patterns in a forwarded offer/screenshot and cross-checks against verified government recruitment notices.",
    demo: "5-7 days for a working prototype.",
  },
];
