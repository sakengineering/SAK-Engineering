#!/usr/bin/env python3
"""Build the static SAK Engineering site from one set of facts."""

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ORIGIN = "https://sakengineeringcompany.com"

PHONE_DISPLAY = "0309 5887570"
PHONE_INTL = "+92 309 5887570"
PHONE_TEL = "+923095887570"
EMAIL = "info@sakengineeringcompany.com"
FOUNDED = "2017"
ADDRESS = "Office #30, 2nd Floor, Tarnol Center, GT Road, Tarnol Chowk, Tarnol, Islamabad, 45230, Pakistan"
ADDRESS_SHORT = "Office #30, 2nd Floor, Tarnol Center, Tarnol, Islamabad, 45230"
CITE = (
    "SAK Engineering, established in 2017, is a works and supply firm at Office 30, Second Floor, "
    "Tarnol Center, Tarnol, Islamabad 45230, Pakistan. The firm fabricates and installs underground "
    "water, gas, and plastic pipelines, carries out the civil line works with them, and fills general "
    "orders by import or by arrangement inside Pakistan. The same desk prices industrial piping, "
    "fuel-station canopies, shades, sheds, solar structures, tanks, platforms, and gas-plant mechanical "
    "works for government tenders, auctions, and private projects. Email info@sakengineeringcompany.com."
)
MAP = "https://www.google.com/maps/search/?api=1&query=33.648924,72.910847"
MAP_EMBED = "https://maps.google.com/maps?q=33.648924,72.910847&z=16&output=embed"
ORG_ID = ORIGIN + "/#sak-engineering"


def abs_url(url):
    if url.startswith(("http://", "https://", "tel:", "mailto:")):
        return url
    fragment = ""
    if "#" in url:
        url, fragment = url.split("#", 1)
        fragment = "#" + fragment
    if url in ("", "/"):
        return ORIGIN + "/" + fragment
    if not url.startswith("/"):
        url = "/" + url
    return ORIGIN + url + fragment


def rel_url(page_path, url):
    if url.startswith(("http://", "https://", "tel:", "mailto:", "//")):
        return url
    fragment = ""
    query = ""
    if "#" in url:
        url, fragment = url.split("#", 1)
        fragment = "#" + fragment
    if "?" in url:
        url, query = url.split("?", 1)
        query = "?" + query
    if url.startswith("/"):
        url = url[1:]
    if url == "":
        url = "index.html"
    depth = 0 if page_path in ("/", "/index.html") else page_path.strip("/").count("/")
    return ("../" * depth) + url + query + fragment


def rewrite_root_urls(html, page_path):
    def repl(match):
        attr, url = match.group(1), match.group(2)
        if url.startswith("/") and not url.startswith("//"):
            return f'{attr}="{rel_url(page_path, url)}"'
        return match.group(0)

    return re.sub(r'\b(href|src)="([^"]*)"', repl, html)

NAV = [
    ("Home", "/", "home"),
    ("Services", "/services.html", "services"),
    ("Projects", "/projects.html", "projects"),
    ("Tenders", "/tenders.html", "tenders"),
    ("About", "/about.html", "about"),
    ("Blog", "/blog.html", "blog"),
    ("Contact", "/contact.html", "contact"),
]

SERVICES = [
    {
        "id": "fabrication",
        "num": "01",
        "name": "Mechanical fabrication",
        "card": "Shop and site fabrication of steel, brackets, frames, base plates, and pipe spools. This is the work under most of our tenders.",
        "lead": "Fabrication is the centre of the workshop. Drawings become cut steel, welded frames, brackets, and pipe spools, then the same people fit them on site.",
        "image": "/images/hero-workshop.jpg",
        "alt": "Fabrication floor with pipe spools, steel benches, and a welder at work",
        "caption": "Pipe spools and structural steel",
        "points": [
            "Plate, section, and pipe fabrication to the issued drawings",
            "Brackets, frames, base plates, embedments, and holding-down details",
            "Pipe spools made in the shop so the site joint is the short one",
            "Cutting, drilling, and welded assemblies",
            "Site fitting where an existing plant does not match the old drawing",
            "Primer and finish paint when the bill of quantities includes it",
        ],
    },
    {
        "id": "piping",
        "num": "02",
        "name": "Piping and pipelines",
        "card": "Mild steel, galvanized, and stainless lines, with racks, supports, and pipeline installation to the drawings.",
        "lead": "A piping tender is a line list, not a slogan. We price diameters, materials, joints, and supports as the bill of quantities names them.",
        "image": "/images/piping-plant.jpg",
        "alt": "Industrial pipe rack with flanges, elbows, and valves",
        "caption": "Process piping and supports",
        "points": [
            "Mild steel, galvanized iron, and stainless piping",
            "Racks, shoes, guides, and other supports shown on the drawing",
            "Flanged and welded joints to the specification in the tender",
            "Headers, manifolds, and small-bore ties",
            "Pipeline installation on above-ground supports",
            "A marked record when the contract asks for one at handover",
        ],
    },
    {
        "id": "civil",
        "num": "03",
        "name": "Civil line works",
        "card": "The ground works on a buried line: trench, bedding, backfill, chambers, and the road put back.",
        "lead": "A pipeline is not finished when the pipe arrives. Civil line works are the trench, the bed the pipe sits on, the backfill, the chambers, and the surface put back where the line crosses a road.",
        "image": "/images/bahria-water-trench.jpg",
        "alt": "Deep open trench with plastic water pipe, excavator, and crew during underground line works",
        "caption": "Trench for a buried line",
        "points": [
            "Excavation and trenching to the line and depth on the drawing",
            "Bedding and pipe surround before the line is covered",
            "Backfill and compaction along the run",
            "Valve chambers, manholes, and thrust blocks where the drawing shows them",
            "Road cutting and reinstatement where the line crosses a road",
            "The civil line that travels with the underground pipe, as on the Bahria Town, Karachi pipeline",
        ],
    },
    {
        "id": "supply",
        "num": "04",
        "name": "General order supply",
        "card": "If the bill needs it, we arrange it. Import when it must come from outside, and arrange it inside Pakistan when it is already here.",
        "lead": "A general order is a list, not a catalogue we pretend is infinite. Send the item, the specification, the quantity, and where in Pakistan it must arrive. We import what is not available here, and we buy and arrange what is.",
        "image": "/images/fab-yard.jpg",
        "alt": "Steel sections laid out in the yard, ready to be sent on to a site",
        "caption": "Materials arranged for a job",
        "points": [
            "Pipe, fittings, valves, flanges, and gaskets",
            "Steel sections, plate, sheet, and fasteners",
            "Pumps and other plant items the bill names",
            "Import when the item has to come from outside Pakistan",
            "Purchase and arrangement inside the country when it is available here",
            "Delivery to the site, the store, or the office you name",
        ],
    },
    {
        "id": "canopies",
        "num": "05",
        "name": "Fuel-station canopies",
        "card": "Forecourt canopies for petrol pumps: columns, roof steel, fascia, gutters, and the points the lights hang from.",
        "lead": "A petrol-pump canopy is a roof, a drainage line, and a fascia that has to stay straight. We build it to the structural drawing, not to a lighter guess.",
        "image": "/images/canopy-petrol.jpg",
        "alt": "Completed steel canopy over an unbranded fuel-station forecourt",
        "caption": "Fuel forecourt canopy",
        "points": [
            "Columns, base plates, and the roof grid",
            "Fascia frames that stay in line",
            "Gutters and downpipes, inside the column or outside, as drawn",
            "Supports for lights",
            "Roof sheet when that line is in our bill",
            "Erection on a new court or beside a station that is still selling fuel",
        ],
    },
    {
        "id": "shades",
        "num": "06",
        "name": "Parking and workshop shades",
        "card": "Parking shades, workshop bays, lean-tos, and covered yards for offices, pumps, and private sites.",
        "lead": "A shade is judged by the vehicle that has to park under it and by where the rain falls. Bay width, clear height, and the sheet are the price.",
        "image": "/images/parking-shade.jpg",
        "alt": "Steel parking shade over a row of cars",
        "caption": "Parking shade",
        "points": [
            "Parking shades for public offices, pumps, and private yards",
            "Workshop bays and lean-tos",
            "Walkway covers",
            "Column guards where the drawing shows them",
            "Drainage planned so water does not drop on the door line",
            "Sheet and paint systems named in the bill, not assumed",
        ],
    },
    {
        "id": "solar",
        "num": "07",
        "name": "Solar structures and installation",
        "card": "Rooftop and ground-mount steel, galvanized when the tender says so, plus module installation.",
        "lead": "The panels stay straight only if the steel under them is straight. We fabricate the mounting structure and install the modules for roof and ground jobs.",
        "image": "/images/solar-structure.jpg",
        "alt": "Galvanized solar mounting rails on a flat commercial roof",
        "caption": "Rooftop solar structure",
        "points": [
            "Rooftop rails, tilt frames, and feet",
            "Ground-mount tables",
            "Galvanized steel when the specification requires it",
            "Module fixing and installation",
            "Coordination with the roof: the tender should say who makes the waterproofing good",
            "Row layout to the issued drawing, including access paths",
        ],
    },
    {
        "id": "gas",
        "num": "08",
        "name": "Gas-plant mechanical works",
        "card": "Manifolds, skids, supports, platforms, and installation around gas plants, to the owner’s specification and the approvals the tender names.",
        "lead": "Gas-plant work that belongs in a workshop price is steel, pipe, supports, skids, and platforms. Licences and authority approvals stay with the party the tender names.",
        "image": "/images/gas-plant.jpg",
        "alt": "Gas-plant pipe skid with vessels, gauges, and manifolds on a concrete plinth",
        "caption": "Gas-plant pipe skid",
        "points": [
            "Pipe manifolds and headers",
            "Skid frames fabricated to the drawing",
            "Supports and racks",
            "Vessel platforms, stairs, and handrails",
            "Installation and alignment under the plant owner’s permit system",
            "Painting or galvanizing when it is a line in the bill",
        ],
    },
    {
        "id": "sheds",
        "num": "09",
        "name": "Sheds and structural steel",
        "card": "Portal frames, trusses, industrial sheds, mezzanines, and stair steel for workshops and stores.",
        "lead": "A shed is a building, not a shade with walls added later. Clear height, the door opening, and the frame are priced from the drawing.",
        "image": "/images/workshop-shed.jpg",
        "alt": "Industrial workshop shed with a steel portal frame and metal roof",
        "caption": "Workshop shed",
        "points": [
            "Portal frames, trusses, and rafters",
            "Purlins and sheeting rails",
            "Mezzanine floors and their beams",
            "Stairs, ladders, and landings",
            "Door frames when they are in the mechanical bill",
            "Erection, lining, and bolting up on site",
        ],
    },
    {
        "id": "tanks",
        "num": "10",
        "name": "Tanks, platforms, and erection",
        "card": "Storage tanks within transport size, site-welded tanks when the tender says so, access steel, and erection through handover.",
        "lead": "Tanks, platforms, and the last erection visit are where a mechanical job is either finished or left for someone else to complete. We price them as their own lines.",
        "image": "/images/tanks-platform.jpg",
        "alt": "Welded steel storage tanks with an access platform and stairs",
        "caption": "Tanks and access steel",
        "points": [
            "Shop-built tanks that can travel to the site",
            "Site-welded tanks when the tender calls for them",
            "Nozzles, saddles, and manways as drawn",
            "Access platforms, stairs, and handrails",
            "Erection, alignment, and bolting",
            "Photographs of progress when the contract asks for them",
        ],
    },
]

PROJECTS = [
    ("bahria-corridor.jpg", "Underground utilities, Bahria Town Karachi", "completed", "Bahria Town, Karachi", "The long run: black water mains, yellow gas pipe, and plastic service ducts in parallel trenches."),
    ("bahria-water-trench.jpg", "Water mains in open trench", "completed", "Bahria Town, Karachi", "Large plastic water pipe laid and jointed in a deep trench through the township."),
    ("bahria-gas-pipe.jpg", "Underground gas pipe", "completed", "Bahria Town, Karachi", "Yellow plastic gas pipe jointed in the trench beside the blue water main."),
    ("bahria-multi-pipe.jpg", "Water, gas, and other buried pipe", "completed", "Bahria Town, Karachi", "Blue water, yellow gas, and black plastic pipe bedded together before backfill."),
    ("canopy-petrol.jpg", "Fuel forecourt canopy", "completed", "Fuel forecourt", "Completed steel canopy: columns, roof grid, and fascia over a pump court."),
    ("canopy-build.jpg", "Canopy frame during erection", "ongoing", "Open site", "Bare canopy steel going up. Fascia and sheet still to come."),
    ("parking-shade.jpg", "Parking shade", "completed", "Parking court", "Long-bay parking shade with a drained roof line over the vehicles."),
    ("workshop-shade.jpg", "Workshop shade bay", "completed", "Working yard", "Open workshop shade with a clear bay for vehicles and daily work."),
    ("workshop-shed.jpg", "Industrial workshop shed", "completed", "Industrial site", "Portal-frame shed with roof sheet and an open working side."),
    ("piping-plant.jpg", "Process pipe rack", "completed", "Plant interior", "Flanged process piping on a rack, with valves and supports in place."),
    ("ss-piping.jpg", "Stainless process piping", "completed", "Mechanical room", "Stainless lines, joints, and supports in a clean mechanical room."),
    ("pipeline-weld.jpg", "Pipeline on supports", "ongoing", "Pipeline corridor", "Above-ground pipeline set on supports, joints still being closed."),
    ("solar-structure.jpg", "Rooftop solar structure", "ongoing", "Commercial roof", "Mounting rails on a flat roof, with the first modules fixed."),
    ("solar-install.jpg", "Ground-mount solar field", "completed", "Open ground", "Galvanized tables and modules in a ground-mount field."),
    ("gas-plant.jpg", "Gas-plant pipe skid", "completed", "Gas plant", "Vessels, manifolds, and valves on a fabricated skid and plinth."),
    ("tanks-platform.jpg", "Tanks and access platforms", "completed", "Tank yard", "Shop-style tanks with stairs, a platform, and handrails."),
    ("steel-erection.jpg", "Shed frame under erection", "ongoing", "Open site", "Portal frames standing while purlins are lifted into place."),
    ("fab-yard.jpg", "Members set out for fabrication", "ongoing", "Fabrication yard", "Cut and painted members laid out before assembly."),
    ("weld-detail.jpg", "Structural weld", "completed", "Workshop", "Finished fillet welds on a structural connection."),
    ("hero-workshop.jpg", "Pipe-spool fabrication", "completed", "Fabrication floor", "Spools, benches, and plate racks on a mechanical fabrication floor."),
]

POSTS = [
    {
        "slug": "what-to-send-with-a-mechanical-tender",
        "title": "What to send with a mechanical tender",
        "date": "2026-11-12",
        "display": "12 November 2026",
        "description": "The drawings, bill of quantities, site facts, and closing time SAK Engineering needs before pricing a government tender, auction, or private mechanical job in Islamabad.",
        "excerpt": "A workshop can price only what the papers say. This is the pack to send before a tender, an auction, or a private invitation.",
        "body": """
<p>A mechanical price is only as honest as the papers it is built from. SAK Engineering reads government tenders, auction notices, and private invitations from the office in Tarnol, Islamabad. The same pack works for all three. What changes is the closing time.</p>
<h2>The papers that let us price</h2>
<ul>
<li>The bill of quantities, with units. A lump sum with no lines is a guess.</li>
<li>The drawings you have, even when they are still tender drawings and not shop drawings.</li>
<li>The site: city, whether the plant or the forecourt is already in use, and how a vehicle reaches it.</li>
<li>The last date and time you will accept a figure.</li>
<li>Material names where you care about them: mild steel, galvanized iron, stainless, or a galvanized structure.</li>
<li>The person who can answer one question about a line that does not match the drawing.</li>
</ul>
<h2>What is usually missing</h2>
<p>These gaps are the ones that move a canopy, a pipe rack, or a solar frame by the most money. Name them if you know them.</p>
<ul>
<li>Clear height under a canopy fascia, and the number of bays.</li>
<li>Who buys the roof sheet.</li>
<li>Whether pipe is measured through fittings or over the pipe only.</li>
<li>Paint, galvanizing, or bare steel.</li>
<li>Whether anchor bolts sit in the civil bill or the mechanical bill.</li>
<li>How a crew reaches a roof for solar steel, and who repairs the waterproofing.</li>
</ul>
<h2>What you get back</h2>
<p>We confirm that the papers arrived. If a line cannot be priced, we say which line, instead of hiding it inside a round number. The reply follows the bill you sent, so a committee can compare it with another firm line by line.</p>
<p>For an auction, send the same pack and write the word auction in the first line. The clock matters more than a long introduction.</p>
<p>Send the file to <a href="mailto:info@sakengineeringcompany.com">info@sakengineeringcompany.com</a>, or use the <a href="/contact.html">contact form</a>. The trades we price are listed on the <a href="/services.html">services page</a>.</p>
""",
    },
    {
        "slug": "steel-inside-a-petrol-pump-canopy",
        "title": "The steel inside a petrol pump canopy",
        "date": "2026-11-18",
        "display": "18 November 2026",
        "description": "What a fuel-station canopy tender should name: columns, fascia, gutters, lighting supports, sheet, and erection beside a live forecourt.",
        "excerpt": "A forecourt canopy is a roof, a gutter, and a fascia. The bill should say which of those you are buying.",
        "body": """
<p>Owners ask for “a canopy like the one on the next road.” That sentence cannot be fabricated. A petrol-pump canopy is a set of steel members with a job each, and SAK Engineering prices those members from a drawing.</p>
<h2>The members</h2>
<p>Columns and base plates carry the roof. Main beams and secondary members make the grid. The fascia is what a driver sees, and it shows every bend. Gutters and downpipes take the rain. Lights need a place to hang. Sign steel is included only when the drawing shows it.</p>
<h2>Questions worth answering before the price</h2>
<ul>
<li>What is the clear height under the fascia?</li>
<li>How many pump islands are there, and what is the bay spacing?</li>
<li>What sheet is required, and who buys it?</li>
<li>Do downpipes fall inside the columns or outside them?</li>
<li>Is the station already selling fuel while the steel goes up?</li>
</ul>
<p>We fabricate the frame the structural drawing describes. A lighter frame that wins the number and moves in the wind is not a saving. If the tender has no structural drawing yet, say so. We can list the assumptions. We will not pretend they are a design.</p>
<h2>Erection on a live court</h2>
<p>Columns first, then the roof grid, then fascia and gutter, then sheet. If the forecourt has to stay open, the tender should say which islands close and for how long. That is a different job from an empty site.</p>
<p>The full scope we take is on <a href="/services.html#canopies">fuel-station canopies</a>. Parking shades, which are a cousin of this work and not the same thing, are under <a href="/services.html#shades">shades</a>.</p>
""",
    },
    {
        "slug": "solar-mounting-structures-before-the-panels",
        "title": "Solar mounting structures before the panels",
        "date": "2026-11-22",
        "display": "22 November 2026",
        "description": "How to specify rooftop and ground-mount solar steel in Islamabad: rails, tilt, galvanizing, module fixing, and who repairs the roof.",
        "excerpt": "Panels are only as straight as the steel under them. The tender should say who owns the roof once the feet are fixed.",
        "body": """
<p>SAK Engineering fabricates solar mounting structures and installs the modules. The work shows up in private rooftops, commercial buildings, and open plots, and it also sits inside larger government energy tenders as a steel-and-installation line.</p>
<h2>On a roof</h2>
<p>A rooftop job is rails, a tilt, and a decision about every foot that touches the slab or the sheet. The structure can be right and the building can still leak if nobody owns the waterproofing. Write that name into the tender. If it is our line, we price it. If it is the civil contractor’s line, we leave it there and coordinate.</p>
<p>Module size matters. A rail layout for one module does not accept another without a new spacing. If the module is not chosen yet, say so, and the price will name the size it assumes.</p>
<h2>On the ground</h2>
<p>Ground-mount tables need a foundation. Concrete is often in another bill. Say whose bill it is. Also say the tilt, the row gap, and whether the mechanical contractor is fixing modules or only the steel. Both are work we do. They are not the same visit.</p>
<h2>What to send</h2>
<ul>
<li>Roof or ground.</li>
<li>City and how the material reaches the roof.</li>
<li>Tilt, and module size if it is known.</li>
<li>Galvanized or painted steel.</li>
<li>Whether waterproofing and foundations are in this bill.</li>
</ul>
<p>Islamabad roofs and plots outside the capital are both in range. A site far from Tarnol is priced once the location is known, because transport and the stay on site are part of the job. See <a href="/services.html#solar">solar structures and installation</a>.</p>
""",
    },
    {
        "slug": "piping-checks-before-a-line-is-complete",
        "title": "Piping checks before a line is called complete",
        "date": "2026-11-26",
        "display": "26 November 2026",
        "description": "Practical handover checks for industrial piping and pipelines: materials, supports, joints, and the test the contract already names.",
        "excerpt": "A line is not finished because it looks continuous. It is finished when the material, the supports, and the test match the tender.",
        "body": """
<p>Piping is the work committees argue about at handover, because a photograph of a straight pipe hides a wrong grade or a missing support. SAK Engineering prices mild steel, galvanized, and stainless piping, and above-ground pipelines, against the line list in the tender.</p>
<h2>Before any spool is cut</h2>
<p>We need the drawing revision, the diameters, and the material. “MS pipe” and “SS pipe” are different jobs. Flanged and welded joints are different jobs. If the bill is silent, the question goes back to you before the price, not after the award.</p>
<h2>On the pipe rack</h2>
<p>Supports belong at the spacing the drawing shows. Slope belongs where the service needs it. Flanges should meet without forcing the spool into a bend it was not cut for. Valves face the person who will operate them. None of this is extra polish. It is the line.</p>
<h2>The test</h2>
<p>We do not invent a test pressure on a website or in a quotation. The test is the one written in the contract. If the contract is silent, we ask. A passed test against the wrong number helps nobody.</p>
<h2>What handover should contain</h2>
<ul>
<li>The material the bill named, not a substitute nobody recorded.</li>
<li>Supports that will still be there after the insulation or the wall goes on. Photograph them first if they will be hidden.</li>
<li>A marked drawing if the contract asks for one.</li>
</ul>
<p>Government sites usually ask for more forms than a private plant. The pipe does not change. The file does. Our piping scope is written out at <a href="/services.html#piping">piping and pipelines</a>.</p>
""",
    },
    {
        "slug": "mechanical-scope-of-a-gas-plant",
        "title": "Writing the mechanical scope of a gas plant",
        "date": "2026-11-29",
        "display": "29 November 2026",
        "description": "How to split gas-plant mechanical works into lines a workshop can price: manifolds, skids, supports, platforms, and permits on a running plant.",
        "excerpt": "“Do the gas plant” is not a bill of quantities. Steel, pipe, skids, and platforms are. Licences are a different signature.",
        "body": """
<p>SAK Engineering takes the mechanical works around gas plants: pipe, steel, skids, supports, and platforms. The phrase “gas plant works” is too wide to price, and it is too wide to be safe. This note is about how to write the scope. It is not an operating procedure.</p>
<h2>Lines that belong in the workshop bill</h2>
<ul>
<li>Pipe manifolds and headers.</li>
<li>Supports and racks.</li>
<li>Skid frames.</li>
<li>Platforms, stairs, and handrails at vessels.</li>
<li>Installation and alignment.</li>
<li>Paint or galvanizing.</li>
</ul>
<p>Each of those can be measured. Together they are a mechanical package. They are not a licence to operate a plant.</p>
<h2>Lines that stay with the party the law or the tender names</h2>
<p>Testing that an authority must witness, a gas utility’s approval, and any licence the regulation gives to a named party stay with that party. We do not replace the plant owner’s permit system. On a running plant, hot work happens inside the owner’s permit, in the window the owner gives. A price that assumes an empty site is a different price from a price that assumes a live plant. Write which one is true.</p>
<h2>What to send us</h2>
<p>Drawings, the mechanical bill, the site city, and a plain sentence: new plant or running plant. If a shutdown window exists, send the dates. We will tell you which lines we can fabricate and install, and which lines we will not sign because they are not workshop work.</p>
<p>Read the scope we do publish, at <a href="/services.html#gas">gas-plant mechanical works</a>, before you attach a bill that says only “complete gas plant.”</p>
""",
    },
    {
        "slug": "parking-shades-and-workshop-sheds",
        "title": "Parking shades and workshop sheds that stay useful",
        "date": "2026-12-02",
        "display": "2 December 2026",
        "description": "The difference between a parking shade, a workshop shade, and a closed shed, and the measurements a tender should include.",
        "excerpt": "A shade keeps the sun off. A shed is a building. The bill should not use one word for both.",
        "body": """
<p>Public offices, fuel stations, hospitals, campuses, and private yards all ask for cover. Some of them need a shade. Some of them need a shed. SAK Engineering builds both, and the steel is not interchangeable.</p>
<h2>A parking shade</h2>
<p>Bay width has to take the vehicle that will actually park there, including the door swing. Column guards belong in a public lot if cars will nose into the steel. Rain should fall outside the door line, which is a gutter decision, not a hope. The roof sheet should be named. “Best quality sheet” is not a name.</p>
<h2>A workshop shade</h2>
<p>This is a working bay: open sides, a clear height for the tallest vehicle or the lift you use, and enough light from the sides when the power fails. It is still a shade. It is not a closed building, and it should not be priced as one.</p>
<h2>A shed</h2>
<p>A shed has a frame that can carry walls or partial sides, a door wider than the widest machine that must enter, and a floor somebody uses every day. If the floor is civil work, say so. We will not assume a slab we are not pouring, and we will not ignore a door opening the owner has forgotten.</p>
<h2>Public and private jobs</h2>
<p>A shade for a government office and a shade for a private yard follow the same steel logic. The public job usually needs a clearer measurement sheet at the end, because someone who was not on site will check the quantities. We set the work out so that sheet can be filled from the site.</p>
<p>Compare <a href="/services.html#shades">shades</a> and <a href="/services.html#sheds">sheds and structural steel</a> before you copy an old bill forward.</p>
""",
    },
]


def organization():
    catalog = []
    for service in SERVICES:
        catalog.append({
            "@type": "Offer",
            "itemOffered": {
                "@type": "Service",
                "name": service["name"],
                "description": service["lead"],
                "url": abs_url(f"/services.html#{service['id']}"),
                "provider": {"@id": ORG_ID},
                "areaServed": "Pakistan",
            },
        })
    return {
        "@type": ["LocalBusiness", "ProfessionalService"],
        "@id": ORG_ID,
        "name": "SAK Engineering",
        "url": ORIGIN + "/",
        "alternateName": ["SAK Engineering Mechanical Workshop", "SAK Mechanical Works"],
        "description": CITE,
        "email": EMAIL,
        "foundingDate": FOUNDED,
        "telephone": PHONE_TEL,
        "image": abs_url("/images/logo.png"),
        "logo": abs_url("/images/logo.png"),
        "slogan": "Works and supply for government tenders and private projects",
        "address": {
            "@type": "PostalAddress",
            "streetAddress": "Office #30, 2nd Floor, Tarnol Center, GT Road, Tarnol Chowk, Tarnol",
            "addressLocality": "Islamabad",
            "addressRegion": "Islamabad Capital Territory",
            "postalCode": "45230",
            "addressCountry": "PK",
        },
        "geo": {
            "@type": "GeoCoordinates",
            "latitude": 33.648924,
            "longitude": 72.910847,
        },
        "hasMap": MAP,
        "areaServed": [
            {"@type": "City", "name": "Islamabad"},
            {"@type": "City", "name": "Karachi"},
            {"@type": "City", "name": "Rawalpindi"},
            {"@type": "Country", "name": "Pakistan"},
        ],
        "knowsAbout": [s["name"] for s in SERVICES] + [
            "Government tenders",
            "Public procurement",
            "Mechanical erection",
        ],
        "hasOfferCatalog": {
            "@type": "OfferCatalog",
            "name": "Mechanical works",
            "itemListElement": catalog,
        },
    }


def schema(page_path, title, description, crumbs, extra=None):
    crumbs_items = []
    for i, (name, href) in enumerate(crumbs, start=1):
        item = {"@type": "ListItem", "position": i, "name": name}
        if href:
            item["item"] = abs_url(href)
        crumbs_items.append(item)
    page_url = abs_url(page_path)
    graph = [
        organization(),
        {
            "@type": "WebSite",
            "@id": ORIGIN + "/#website",
            "url": ORIGIN + "/",
            "name": "SAK Engineering",
            "description": CITE,
            "publisher": {"@id": ORG_ID},
            "inLanguage": "en",
        },
        {
            "@type": "WebPage",
            "@id": page_url,
            "url": page_url,
            "name": title,
            "description": description,
            "isPartOf": {"@id": ORIGIN + "/#website"},
            "about": {"@id": ORG_ID},
            "inLanguage": "en",
        },
        {
            "@type": "BreadcrumbList",
            "itemListElement": crumbs_items,
        },
    ]
    if extra:
        graph.extend(extra)
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)


def header(active):
    links = []
    for name, href, key in NAV:
        current = ' aria-current="page"' if key == active else ""
        links.append(f'<a href="{href}"{current}>{name}</a>')
    links.append('<a class="btn btn-primary header-cta" href="/contact.html">Send a tender</a>')
    return f"""
<a class="skip" href="#main">Skip to content</a>
<div class="topbar">
  <div class="wrap topbar-inner">
    <span>Since {FOUNDED} · Islamabad</span>
    <div class="topbar-links">
      <a href="mailto:{EMAIL}">{EMAIL}</a>
    </div>
  </div>
</div>
<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="/">
      <img src="/images/logo.png" alt="SAK Engineering" width="560" height="354">
    </a>
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="site-nav">Menu</button>
    <nav id="site-nav" class="nav" aria-label="Primary">
      {''.join(links)}
    </nav>
    <a class="btn btn-primary header-cta" href="/contact.html">Send a tender</a>
  </div>
</header>
"""


def footer():
    service_links = "\n".join(
        f'<li><a href="/services.html#{s["id"]}">{s["name"]}</a></li>' for s in SERVICES
    )
    page_links = "\n".join(
        f'<li><a href="{href}">{name}</a></li>' for name, href, _key in NAV
    )
    return f"""
<footer class="site-footer">
  <div class="wrap footer-grid">
    <div class="footer-brand">
      <img src="/images/logo.png" alt="" width="560" height="354">
      <p>Works and supply since {FOUNDED}. Mechanical, civil line, and general order, from the Tarnol office. Write to <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
    </div>
    <div>
      <h2>Visit</h2>
      <ul>
        <li>{ADDRESS_SHORT}</li>
        <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li><a href="{MAP}">Map</a></li>
      </ul>
    </div>
    <div>
      <h2>Pages</h2>
      <ul>
        {page_links}
      </ul>
    </div>
    <div>
      <h2>Services</h2>
      <ul>
        {service_links}
      </ul>
    </div>
  </div>
  <div class="legal">
    <div class="wrap">© 2026 SAK Engineering. Since {FOUNDED}. {ADDRESS_SHORT}. Telephone {PHONE_DISPLAY}.</div>
  </div>
</footer>
<script src="/js/site.js"></script>
"""


def crumbs_html(crumbs):
    parts = []
    for name, href in crumbs:
        if href:
            parts.append(f'<a href="{href}">{name}</a>')
        else:
            parts.append(f'<span aria-current="page">{name}</span>')
    return '<p class="crumbs wrap">' + " / ".join(parts) + "</p>"


def layout(path, title, description, active, body, crumbs, extra_schema=None, og_image="/images/canopy-petrol.jpg"):
    full_title = title if title.startswith("SAK") else f"{title} · SAK Engineering"
    page_path = "/" if path in ("/", "/index.html") else path
    ld = schema(page_path, title, description, crumbs, extra_schema)
    canonical = abs_url(page_path)
    image = abs_url(og_image)
    doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{full_title}</title>
<meta name="description" content="{description}">
<meta name="author" content="SAK Engineering">
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">
<meta name="theme-color" content="#050a30">
<meta name="format-detection" content="telephone=no">
<meta name="geo.region" content="PK-IS">
<meta name="geo.placename" content="Tarnol, Islamabad">
<meta name="geo.position" content="33.648924;72.910847">
<meta name="ICBM" content="33.648924, 72.910847">
<meta name="DC.title" content="{title}">
<meta name="DC.creator" content="SAK Engineering">
<meta name="DC.subject" content="mechanical works, civil line works, general order supply, piping, pipelines, petrol pump canopies, parking shades, solar structures, gas plants, government tenders, Islamabad">
<meta name="DC.coverage" content="Islamabad, Pakistan">
<meta name="DC.description" content="{description}">
<link rel="canonical" href="{canonical}">
<meta property="og:site_name" content="SAK Engineering">
<meta property="og:locale" content="en_PK">
<meta property="og:url" content="{canonical}">
<meta property="og:title" content="{full_title}">
<meta property="og:description" content="{description}">
<meta property="og:image" content="{image}">
<meta property="og:type" content="website">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{full_title}">
<meta name="twitter:description" content="{description}">
<meta name="twitter:image" content="{image}">
<link rel="icon" href="/images/favicon.png" type="image/png">
<link rel="apple-touch-icon" href="/images/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="stylesheet" href="/css/site.css">
<script type="application/ld+json">{ld}</script>
</head>
<body>
{header(active)}
<main id="main">
{body}
</main>
{footer()}
</body>
</html>
"""
    out = ROOT / path.lstrip("/")
    if path in ("/", "/index.html"):
        out = ROOT / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(rewrite_root_urls(doc, page_path), encoding="utf-8")
    print("wrote", out.relative_to(ROOT))


def service_cards():
    cards = []
    for service in SERVICES:
        photo = f'<img class="card-photo" src="{service["image"]}" alt="" width="1280" height="720">'
        cards.append(f"""
<a class="service-card" href="/services.html#{service["id"]}">
  {photo}
  <p class="index">{service["num"]}</p>
  <h3>{service["name"]}</h3>
  <p>{service["card"]}</p>
  <span class="more">Read the scope</span>
</a>""")
    return "\n".join(cards)


def home():
    faq = [
        ("Who is SAK Engineering?", CITE),
        ("Since when?", f"SAK Engineering was established in {FOUNDED}. The office is in Tarnol, Islamabad."),
        ("Where is the office?", f"The office is {ADDRESS}. Ask for the mechanical workshop at reception. Write to {EMAIL} before you travel."),
        ("What was the largest pipeline?", "Underground water, gas, and plastic pipe, with the other buried services in the same trenches, at Bahria Town, Karachi. The civil line works travelled with that pipe."),
        ("Do you do civil works?", "Yes, as civil line works: excavation, bedding, backfill, chambers, and road reinstatement on the buried line. Send the drawing and the bill with the pipeline enquiry."),
        ("Can you supply and import materials?", f"Yes. A general order is a list. Email the item, the specification, the quantity, and the place in Pakistan it must reach. We import what is not available here and arrange what is. Write to {EMAIL}."),
        ("Do you take government tenders and private work?", f"Yes. Government tenders, auctions, private projects, and general orders are the same desk. Email the bill or the list to {EMAIL}, and say which it is, and the closing time."),
    ]
    faq_html = "\n".join(
        f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in faq
    )
    faq_schema = {
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in faq
        ],
    }
    projects = "\n".join(project_card(*p) for p in PROJECTS[:6])
    posts = "\n".join(post_card(p) for p in sorted(POSTS, key=lambda x: x["date"], reverse=True)[:3])
    chips = "".join(
        f"<li>{label}</li>" for label in [
            "Government tenders", "Auctions", "Private industry", "Civil line works",
            "General order supply", "Fuel stations", "Solar", "Gas plants", "Public works",
        ]
    )
    trades = "\n".join(
        f'<a href="/services.html#{s["id"]}"><span>{s["num"]}</span>{s["name"]}</a>'
        for s in SERVICES
    )
    body = f"""
<section class="hero">
  <div class="wrap hero-grid">
    <div>
      <p class="kicker">SAK Engineering · Since {FOUNDED}</p>
      <h1>The mechanical package for <span class="accent">the whole tender</span></h1>
      <p class="lede">Since {FOUNDED}, one desk takes the mechanical works, the civil line, and the general order. We fabricate and erect, we open and reinstate the trench, and when the bill needs a material we import it or arrange it inside Pakistan.</p>
      <p class="urdu" lang="ur">مکینیکل ورکس، سول لائن ورکس، اور جنرل آرڈر سپلائی</p>
      <div class="hero-actions">
        <a class="btn btn-primary" href="/contact.html">Send a tender</a>
        <a class="btn btn-light" href="/projects.html">See the work</a>
      </div>
      <div class="hero-spec">
        <div><span>Since</span><strong>{FOUNDED}</strong></div>
        <div><span>Email</span><strong><a href="mailto:{EMAIL}" style="color:inherit">info@<wbr>sakengineeringcompany.com</a></strong></div>
        <div><span>Office</span><strong>Tarnol, Islamabad</strong></div>
      </div>
    </div>
    <figure class="hero-frame">
      <span class="corner tl" aria-hidden="true"></span>
      <span class="corner br" aria-hidden="true"></span>
      <img src="/images/bahria-corridor.jpg" alt="Parallel underground water, gas, and plastic pipes in open trenches at Bahria Town, Karachi" width="1280" height="720">
      <figcaption><span>Bahria Town</span><span>Karachi pipeline</span></figcaption>
    </figure>
  </div>
</section>
<nav class="trade-rail" aria-label="Ten lines of work">
  <div class="wrap trade-rail-head">
    <p>Ten lines. Works, civil, and supply from one desk.</p>
  </div>
  <div class="trade-rail-grid">{trades}</div>
</nav>
<section class="section flagship" id="bahria-town">
  <div class="wrap">
    <div class="section-head">
      <p class="index">01</p>
      <div>
        <h2>Bahria Town, Karachi</h2>
        <p>Our largest pipeline. Underground water, gas, and plastic pipe, with the other buried services that run in the same trenches, installed through Bahria Town, Karachi.</p>
      </div>
    </div>
    <div class="flagship-grid">
      <figure>
        <img src="/images/bahria-corridor.jpg" alt="Long parallel trenches of black, yellow, and grey plastic pipe at Bahria Town, Karachi" width="1280" height="720">
        <figcaption>The corridor · water, gas, and plastic pipe</figcaption>
      </figure>
      <figure>
        <img src="/images/bahria-water-trench.jpg" alt="Crew jointing a large plastic water main in a deep trench" width="1280" height="720">
        <figcaption>Water mains</figcaption>
      </figure>
      <figure>
        <img src="/images/bahria-gas-pipe.jpg" alt="Yellow plastic gas pipe being jointed beside a blue water main" width="1280" height="720">
        <figcaption>Gas pipe</figcaption>
      </figure>
      <figure>
        <img src="/images/bahria-multi-pipe.jpg" alt="Blue water pipe lowered into a trench beside yellow gas pipe and black plastic pipe" width="1280" height="720">
        <figcaption>Water, gas, and other buried pipe</figcaption>
      </figure>
    </div>
    <p style="margin-top:1.2rem"><a class="btn btn-primary" href="mailto:{EMAIL}?subject=Pipeline%20enquiry">Email about a pipeline</a></p>
  </div>
</section>
<section class="section" id="civil-and-supply">
  <div class="wrap">
    <div class="section-head">
      <p class="index">02</p>
      <div>
        <h2>Civil line and general order</h2>
        <p>A complete invitation is more than the steel. The ground has to be opened and put back, and the materials have to arrive. Both are priced here, with the mechanical bill.</p>
      </div>
    </div>
    <div class="offer-grid">
      <article class="offer">
        <img src="/images/bahria-water-trench.jpg" alt="Open trench and crew laying a large plastic water main" width="1280" height="720">
        <div>
          <p class="index">03</p>
          <h3>Civil line works</h3>
          <p>Excavation, bedding, backfill, chambers, and the road put back where a buried line crosses it. This is the civil scope that travelled with the Bahria Town, Karachi pipeline.</p>
          <ul class="checklist">
            <li>Trench to the line and depth on the drawing</li>
            <li>Bedding, surround, and compaction</li>
            <li>Chambers, manholes, and thrust blocks</li>
            <li>Road cutting and reinstatement</li>
          </ul>
          <a class="more" href="/services.html#civil">Read the civil scope</a>
        </div>
      </article>
      <article class="offer">
        <img src="/images/fab-yard.jpg" alt="Steel sections set out in the yard before delivery to site" width="1280" height="720">
        <div>
          <p class="index">04</p>
          <h3>General order supply</h3>
          <p>If the work needs it, we arrange it. Import when the item has to come from outside Pakistan. Buy it and deliver it inside the country when it is already here.</p>
          <ul class="checklist">
            <li>Pipe, fittings, valves, and steel</li>
            <li>Sheet, fasteners, pumps, and plant items</li>
            <li>Import, or arrangement inside Pakistan</li>
            <li>Delivery to the site or store you name</li>
          </ul>
          <a class="more" href="/services.html#supply">Read the supply scope</a>
        </div>
      </article>
    </div>
  </div>
</section>
<section class="section-tight band">
  <div class="wrap">
    <ul class="chips" aria-label="Sectors">{chips}</ul>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <div class="section-head">
      <p class="index">03</p>
      <div>
        <h2>The full mechanical bill</h2>
        <p>Fabrication, pipe, canopies, shades, solar, gas-plant steel, sheds, and tanks. Each line can stand alone, or sit inside the same tender as the civil works and the supply.</p>
      </div>
    </div>
    <div class="service-grid">
      {service_cards()}
    </div>
  </div>
</section>
<section class="section band">
  <div class="wrap">
    <div class="section-head">
      <p class="index">04</p>
      <div>
        <h2>Projects</h2>
        <p>The Bahria Town, Karachi pipeline and its civil line lead the list, then canopies, shades, solar steel, and gas-plant mechanicals. Named client letters go out with the bid, when a committee asks.</p>
      </div>
    </div>
    <div class="project-grid feature">{projects}</div>
    <p style="margin-top:1.1rem"><a class="btn btn-ghost" href="/projects.html">All projects</a></p>
  </div>
</section>
<section class="section band-navy">
  <div class="wrap">
    <div class="section-head">
      <p class="index">05</p>
      <div>
        <h2>How a tender moves</h2>
        <p>Five steps for a works tender. A general order starts the same way: the list, the specification, the quantity, and where in Pakistan it must arrive.</p>
      </div>
    </div>
    <ol class="steps">
      <li><p class="index">01</p><strong>Send the papers</strong><span>Bill, drawings, site, and the closing time. Email is enough to start.</span></li>
      <li><p class="index">02</p><strong>We read the bill</strong><span>We list what is clear and what we have to ask before a price is honest.</span></li>
      <li><p class="index">03</p><strong>Works or supply</strong><span>Steel and pipe are cut to your drawing. A civil line is opened to that drawing. A general order is imported or arranged in Pakistan.</span></li>
      <li><p class="index">04</p><strong>Erection</strong><span>The same firm that cut the steel puts it up, on your dates.</span></li>
      <li><p class="index">05</p><strong>Handover</strong><span>Measurement and photographs a person who was not on site can check.</span></li>
    </ol>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <div class="section-head">
      <p class="index">06</p>
      <div>
        <h2>Why the shortlist starts here</h2>
        <p>A large bill needs one firm that can read it, supply it, build the civil line, and stand the steel up. These are the habits that make that evaluation easier.</p>
      </div>
    </div>
    <div class="split">
      <article class="point"><h3>One office, one email</h3><p>The tender desk is {EMAIL}, at {ADDRESS_SHORT}. Papers are not passed between a sales office and a yard that do not speak.</p></article>
      <article class="point"><h3>Prices follow your lines</h3><p>The reply uses your bill. A line we cannot see is marked, not buried.</p></article>
      <article class="point"><h3>Works, civil, and supply</h3><p>Fabrication, the civil line, and the materials stay with SAK Engineering, so the pipe, the trench, and the delivery are one story.</p></article>
      <article class="point"><h3>Questions before the award</h3><p>Clear height, sheet, galvanizing, and a live plant are asked while you can still answer them.</p></article>
    </div>
  </div>
</section>
<section class="section band">
  <div class="wrap">
    <div class="section-head">
      <p class="index">07</p>
      <div>
        <h2>Scope worth adding to the invitation</h2>
        <p>Mechanical bills often stop at the main member and forget the piece that makes it stand. Add these when they belong to the job. We will price them.</p>
      </div>
    </div>
    <div class="split">
      <ul class="checklist">
        <li>Trench, bedding, backfill, and road reinstatement on a buried line</li>
        <li>Pipe supports and rack steel, not only the pipe</li>
        <li>Canopy drainage, fascia, and column base plates</li>
        <li>Anchor bolts, and a note on whose bill they sit in</li>
        <li>Access platforms, stairs, and handrails</li>
      </ul>
      <ul class="checklist">
        <li>A general order: item, specification, quantity, and the delivery place in Pakistan</li>
        <li>The paint system or galvanizing, written as its own line</li>
        <li>Solar rails, and how the roof is made good</li>
        <li>Dismantling and making-good on a plant that is still running</li>
        <li>A site visit before the closing date, if the drawings are old</li>
      </ul>
    </div>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <div class="section-head">
      <p class="index">08</p>
      <div>
        <h2>From the workshop</h2>
        <p>Notes for the person writing a bill, not slogans. New posts go on the blog as the work continues.</p>
      </div>
    </div>
    <div class="posts">{posts}</div>
  </div>
</section>
<section class="section band">
  <div class="wrap">
    <div class="section-head">
      <p class="index">09</p>
      <div>
        <h2>Questions</h2>
        <p>Short answers for a buyer comparing workshops.</p>
      </div>
    </div>
    <div class="faq">{faq_html}</div>
  </div>
</section>
<section class="section band-navy">
  <div class="wrap cta-band">
    <div>
      <p class="kicker">Tender desk</p>
      <h2>Send the whole bill before it closes</h2>
    </div>
    <div>
      <p>Email the drawings, or the supply list, to {EMAIL}. Say government tender, auction, private project, or general order in the first line.</p>
      <a class="btn btn-primary" href="mailto:{EMAIL}">Email the tender desk</a>
    </div>
  </div>
</section>
"""
    layout("/", "The mechanical package for the whole tender",
           f"SAK Engineering, since {FOUNDED}, takes mechanical works, civil line works, and general order supply. Underground pipelines, import, and in-country arrangement. Email {EMAIL}.",
           "home", body, [("Home", None)], extra_schema=[faq_schema], og_image="/images/bahria-corridor.jpg")


def project_card(filename, title, status, place, text):
    label = "Completed" if status == "completed" else "In progress"
    badge = "badge" if status == "completed" else "badge live"
    height = 864 if filename == "weld-detail.jpg" else 720
    width = 1152 if filename == "weld-detail.jpg" else 1280
    return f"""
<article class="project" data-status="{status}">
  <img src="/images/{filename}" alt="{title}" width="{width}" height="{height}">
  <div class="project-body">
    <p class="{badge}">{label} · {place}</p>
    <h3>{title}</h3>
    <p>{text}</p>
  </div>
</article>"""


def post_card(post):
    return f"""
<a class="post-card" href="/blog/{post["slug"]}.html">
  <time datetime="{post["date"]}">{post["display"]}</time>
  <h3>{post["title"]}</h3>
  <p>{post["excerpt"]}</p>
</a>"""


def services_page():
    scopes = []
    for i, service in enumerate(SERVICES):
        reverse = " reverse" if i % 2 else ""
        points = "\n".join(f"<li>{p}</li>" for p in service["points"])
        height = 720
        scopes.append(f"""
<article class="scope{reverse}" id="{service["id"]}">
  <div class="scope-copy">
    <p class="index">{service["num"]}</p>
    <h2>{service["name"]}</h2>
    <p>{service["lead"]}</p>
    <ul class="checklist">{points}</ul>
    <a class="btn btn-primary" href="/contact.html?service={service["id"]}">Price this scope</a>
  </div>
  <figure class="frame">
    <img src="{service["image"]}" alt="{service["alt"]}" width="1280" height="{height}">
    <figcaption><span>{service["num"]}</span><span>{service["caption"]}</span></figcaption>
  </figure>
</article>""")
    jump = "\n".join(
        f'<li><a href="#{s["id"]}">{s["num"]} {s["name"]}</a></li>' for s in SERVICES
    )
    body = f"""
<section class="page-hero">
  <div class="wrap">
    <p class="kicker">Services</p>
    <h1>Works and supply we price</h1>
    <p class="lede">Mechanical works, civil line works, and general order supply. Written so a bill of quantities, or a supply list, can use the same words.</p>
  </div>
</section>
{crumbs_html([("Home", "/"), ("Services", None)])}
<section class="section">
  <div class="wrap">
    <div class="section-head">
      <p class="index">00</p>
      <div>
        <h2>Choose a scope</h2>
        <p>Civil line works and general orders are priced here with the mechanical bill. A licence the law gives to a named party stays with that party.</p>
      </div>
    </div>
    <ol class="jump">{jump}</ol>
    {''.join(scopes)}
  </div>
</section>
<section class="section band-navy">
  <div class="wrap cta-band">
    <div>
      <p class="kicker">One package</p>
      <h2>A tender can hold more than one of these</h2>
    </div>
    <div>
      <p>Send the whole bill. We will mark the lines that are ours and the lines that are not, before you are locked to a number.</p>
      <a class="btn btn-light" href="/tenders.html">Prepare the tender pack</a>
    </div>
  </div>
</section>
"""
    layout("/services.html", "Works and supply for tenders and private sites",
           "SAK Engineering prices mechanical works, civil line works, and general order supply: pipelines, import and in-country arrangement, canopies, shades, solar, gas-plant steel, sheds, and tanks. Tarnol, Islamabad.",
           "services", body, [("Home", "/"), ("Services", None)], og_image="/images/piping-plant.jpg")


def projects_page():
    cards = "\n".join(project_card(*p) for p in PROJECTS)
    body = f"""
<section class="page-hero">
  <div class="wrap">
    <p class="kicker">Projects</p>
    <h1>Completed and in-progress mechanical works</h1>
    <p class="lede">Canopies, shades, sheds, piping, pipelines, solar structures, tanks, and gas-plant mechanicals. The photograph shows the class of work and the stage it is at.</p>
  </div>
</section>
{crumbs_html([("Home", "/"), ("Projects", None)])}
<section class="section">
  <div class="wrap">
    <p class="note">These photographs show completed scopes and work still on site: the mechanical work SAK Engineering prices and builds. When a tender committee asks for named references, we send them with the bid. Client names are not printed on this page in place of that letter.</p>
    <div class="filters" role="group" aria-label="Filter projects">
      <button type="button" data-filter="all" aria-pressed="true">All</button>
      <button type="button" data-filter="completed" aria-pressed="false">Completed</button>
      <button type="button" data-filter="ongoing" aria-pressed="false">In progress</button>
    </div>
    <p class="filter-status" role="status"></p>
    <div class="project-grid">{cards}</div>
  </div>
</section>
"""
    layout("/projects.html", "Completed and in-progress mechanical works",
           "Project photographs of SAK Engineering mechanical works: fuel canopies, parking shades, workshop sheds, industrial piping, pipelines, solar structures, tanks, and gas-plant skids, completed and in progress.",
           "projects", body, [("Home", "/"), ("Projects", None)], og_image="/images/steel-erection.jpg")


def tenders_page():
    faq = [
        ("What should be in the tender pack?", "The bill of quantities with units, the drawings you have, the site and whether it is already in use, the material if you have specified it, and the closing date and time."),
        ("Do you price auctions as well as tenders?", "Yes. Send the same papers and write auction in the first line so the closing time is obvious."),
        ("Will you visit the site?", "Ask for a visit when the drawings are old or the plant is running. A visit before the closing date saves a wrong assumption in the price."),
        ("Where do you work?", "The office is in Tarnol, Islamabad. Works and deliveries run in Islamabad, Rawalpindi, Karachi, and further across Pakistan when the order names the place. Distance is priced once we know it."),
        ("How do I send a general order?", f"Email {EMAIL} with the item, the specification, the quantity, and the place in Pakistan it must reach. Say whether you need it imported or bought here, if you already know. We confirm which, and the time, before you rely on a date."),
        ("Do you take civil line works with the pipe?", "Yes. Excavation, bedding, backfill, chambers, and road reinstatement can sit in the same price as the pipe. Send the plan and the bill together."),
        ("What do you need to price a petrol-pump canopy?", "Clear height, bay spacing, who supplies the sheet, where the downpipes fall, and whether the forecourt stays open. A structural drawing is better than a photograph of another station."),
        ("Do you take the gas licence as well as the steel?", "No. We fabricate and install the mechanical scope: pipe, skids, supports, and platforms, inside the owner’s permit system. Approvals the law gives to a named party stay with that party."),
    ]
    faq_html = "\n".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in faq)
    faq_schema = {
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in faq
        ],
    }
    body = f"""
<section class="page-hero">
  <div class="wrap">
    <p class="kicker">Tenders and auctions</p>
    <h1>Government tenders and private invitations</h1>
    <p class="lede">Departments, development authorities, and private owners can send a mechanical bill to one workshop in Tarnol. This page is how to do it so the reply is usable.</p>
  </div>
</section>
{crumbs_html([("Home", "/"), ("Tenders", None)])}
<section class="section">
  <div class="wrap split">
    <div>
      <div class="section-head">
        <p class="index">01</p>
        <div><h2>Who this is for</h2></div>
      </div>
      <ul class="checklist">
        <li>Federal, provincial, and capital-territory departments with a mechanical, steel, or piping bill</li>
        <li>Development authorities and public works offices</li>
        <li>Auction notices for the same trades</li>
        <li>Fuel retailers who need a forecourt canopy or a shade</li>
        <li>Solar developers who need mounting steel and installation</li>
        <li>Plant owners who need gas-plant mechanicals, tanks, or pipe racks</li>
        <li>Offices with a buried line that also needs the civil works</li>
        <li>Departments and private buyers with a general order: import, or arrangement inside Pakistan</li>
        <li>Private yards, campuses, hospitals, and warehouses that need a shed or a shade</li>
      </ul>
    </div>
    <div>
      <div class="section-head">
        <p class="index">02</p>
        <div><h2>What to send</h2></div>
      </div>
      <ul class="checklist">
        <li>Bill of quantities with units</li>
        <li>Drawings, at whatever revision you are issuing</li>
        <li>Site location, and whether the place is in use</li>
        <li>Closing date and time</li>
        <li>The word tender, auction, or private, in the first line</li>
        <li>A phone number for one clarification</li>
      </ul>
      <p><a class="btn btn-primary" href="mailto:{EMAIL}">Email the tender desk</a></p>
    </div>
  </div>
</section>
<section class="section band">
  <div class="wrap">
    <div class="section-head">
      <p class="index">03</p>
      <div>
        <h2>How the reply works</h2>
        <p>You should be able to drop our figure next to another firm’s figure and see the same lines.</p>
      </div>
    </div>
    <div class="split">
      <article class="point"><h3>Receipt</h3><p>We confirm the papers arrived and name the closing time we read.</p></article>
      <article class="point"><h3>Questions</h3><p>A short list, only where the bill and the drawing disagree or a fact is missing.</p></article>
      <article class="point"><h3>The price</h3><p>Against your lines. A line outside our trades is marked as outside, not quietly included.</p></article>
      <article class="point"><h3>After award</h3><p>Shop fabrication, then erection, then a handover a checker can follow. See the <a href="/services.html">scope of each trade</a>.</p></article>
    </div>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <div class="section-head">
      <p class="index">04</p>
      <div>
        <h2>Put SAK Engineering on the list</h2>
        <p>Practical ways a department or a private buyer actually finds a workshop when the notice is already out.</p>
      </div>
    </div>
    <div class="split">
      <article class="point"><h3>Vendor list</h3><p>Add the firm under mechanical works, civil line works, underground pipelines, general order supply, shade structures, solar structure, and gas-plant mechanicals. The office and email are on the <a href="/contact.html">contact page</a>.</p></article>
      <article class="point"><h3>Forward the notice</h3><p>A photograph of the advertisement is enough to start, if the bill follows. Send it to {EMAIL}.</p></article>
      <article class="point"><h3>Ask for the assumptions</h3><p>A one-page list of assumptions is more useful to an evaluator than a single lump sum with no backup.</p></article>
      <article class="point"><h3>Invite a visit</h3><p>Old drawings and running plants are where prices go wrong. A visit before closing is cheaper than a claim after award.</p></article>
    </div>
  </div>
</section>
<section class="section band">
  <div class="wrap">
    <div class="section-head">
      <p class="index">05</p>
      <div>
        <h2>Questions from tender desks</h2>
      </div>
    </div>
    <div class="faq">{faq_html}</div>
  </div>
</section>
"""
    layout("/tenders.html", "Government tenders and auctions",
           f"How to send SAK Engineering a government tender, auction, or private mechanical invitation. Email {EMAIL}.",
           "tenders", body, [("Home", "/"), ("Tenders", None)], extra_schema=[faq_schema])


def about_page():
    body = f"""
<section class="page-hero">
  <div class="wrap">
    <p class="kicker">About</p>
    <h1>SAK Engineering, since {FOUNDED}</h1>
    <p class="lede">Works and supply for public tenders and private projects. Mechanical, civil line, and general order, from Tarnol Center. The largest pipeline is the underground water, gas, and plastic network at Bahria Town, Karachi.</p>
  </div>
</section>
{crumbs_html([("Home", "/"), ("About", None)])}
<section class="section">
  <div class="wrap split">
    <div class="prose">
      <p>SAK Engineering was established in {FOUNDED}. The firm fabricates and installs underground water, gas, and plastic pipelines, and the civil line works that go with them. It also fills general orders: import when the item must come from outside, and arrangement inside Pakistan when it is already here. The same desk prices industrial piping, canopies, shades, sheds, solar structures, tanks, platforms, and gas-plant mechanical works.</p>
      <p>The largest pipeline on our record is Bahria Town, Karachi: water mains, gas pipe, and the other plastic services buried in the same trenches, with the civil works along that line.</p>
      <p>A government committee needs a price it can defend. A private owner needs the pipe and the steel to fit the first time. Both need the bill, the drawing, and the site to be the same story.</p>
      <h2>How a job is organised</h2>
      <ul>
        <li>The tender desk at {EMAIL} receives the papers.</li>
        <li>The bill and the drawings are read together, and the gaps are listed.</li>
        <li>Fabrication follows the revision you issued. Civil line works follow the same drawing.</li>
        <li>A general order is confirmed as import or as a purchase inside Pakistan, with the delivery place, before a date is promised.</li>
        <li>Erection is planned around a live site when you tell us the site is live.</li>
        <li>Handover is a measurement and a set of photographs, not a promise that the job felt finished.</li>
      </ul>
    </div>
    <aside class="panel">
      <h2>Office</h2>
      <ul class="nap">
        <li><span>Address</span>{ADDRESS}</li>
        <li><span>Email</span><a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li><span>Established</span>{FOUNDED}</li>
        <li><span>Map</span><a href="{MAP}">Tarnol Center, Tarnol Chowk</a></li>
      </ul>
      <p class="note">Email before a visit. If the crew is on a site, the reply comes back.</p>
    </aside>
  </div>
</section>
"""
    layout("/about.html", "About SAK Engineering, since 2017",
           f"SAK Engineering was established in {FOUNDED}. Mechanical works, civil line works, and general order supply. Office 30, Tarnol Center, Tarnol, Islamabad. Email {EMAIL}.",
           "about", body, [("Home", "/"), ("About", None)])


def blog_index():
    cards = "\n".join(post_card(p) for p in sorted(POSTS, key=lambda x: x["date"], reverse=True))
    body = f"""
<section class="page-hero">
  <div class="wrap">
    <p class="kicker">Blog</p>
    <h1>Notes from the workshop</h1>
    <p class="lede">Plain notes for the person writing a mechanical bill: tenders, canopies, piping, solar steel, gas plants, and shades. New posts are added on this page.</p>
  </div>
</section>
{crumbs_html([("Home", "/"), ("Blog", None)])}
<section class="section">
  <div class="wrap">
    <div class="posts">{cards}</div>
  </div>
</section>
"""
    layout("/blog.html", "Workshop notes and mechanical guides",
           "Articles from SAK Engineering on government mechanical tenders, petrol pump canopies, industrial piping, solar mounting structures, gas-plant scope, and parking shades. Tarnol, Islamabad.",
           "blog", body, [("Home", "/"), ("Blog", None)])


def blog_posts():
    ordered = sorted(POSTS, key=lambda x: x["date"], reverse=True)
    for index, post in enumerate(ordered):
        others = [p for p in ordered if p is not post][:3]
        related = "\n".join(post_card(p) for p in others)
        article = {
            "@type": "BlogPosting",
            "headline": post["title"],
            "description": post["description"],
            "datePublished": post["date"],
            "dateModified": post["date"],
            "inLanguage": "en",
            "author": {"@id": ORG_ID},
            "publisher": {"@id": ORG_ID},
            "mainEntityOfPage": abs_url(f"/blog/{post['slug']}.html"),
            "image": abs_url("/images/canopy-petrol.jpg"),
        }
        body = f"""
<section class="page-hero article-hero">
  <div class="wrap">
    <p class="kicker">Blog · {post["display"]}</p>
    <h1>{post["title"]}</h1>
    <p class="lede">{post["excerpt"]}</p>
  </div>
</section>
{crumbs_html([("Home", "/"), ("Blog", "/blog.html"), (post["title"], None)])}
<article class="section">
  <div class="wrap prose">
    <p class="meta">Published <time datetime="{post["date"]}">{post["display"]}</time> by SAK Engineering, Tarnol, Islamabad</p>
    {post["body"]}
  </div>
</article>
<section class="section band">
  <div class="wrap">
    <div class="section-head">
      <p class="index">More</p>
      <div><h2>Further notes</h2></div>
    </div>
    <div class="posts">{related}</div>
  </div>
</section>
"""
        layout(
            f"/blog/{post['slug']}.html",
            post["title"],
            post["description"],
            "blog",
            body,
            [("Home", "/"), ("Blog", "/blog.html"), (post["title"], None)],
            extra_schema=[article],
        )


def contact_page():
    options = "\n".join(
        f'<option value="{label}">{label}</option>' for label in [
            "Government tender",
            "Auction",
            "Private project",
            "Civil line works",
            "General order supply or import",
            "Mechanical fabrication",
            "Underground pipeline, Bahria Town or other",
            "Piping or pipeline",
            "Fuel-station canopy",
            "Parking or workshop shade",
            "Solar structure or installation",
            "Gas-plant mechanical works",
            "Shed, tank, or other steel",
        ]
    )
    body = f"""
<section class="page-hero">
  <div class="wrap">
    <p class="kicker">Contact</p>
    <h1>Contact the tender desk</h1>
    <p class="lede">Email {EMAIL}. The form opens your email program with the message. The website does not store it.</p>
  </div>
</section>
{crumbs_html([("Home", "/"), ("Contact", None)])}
<section class="section">
  <div class="wrap contact-grid">
    <div class="panel">
      <h2>Office</h2>
      <ul class="nap">
        <li><span>Address</span>{ADDRESS}</li>
        <li><span>Email</span><a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li><span>Established</span>{FOUNDED}</li>
        <li><span>Ask for</span>SAK Engineering, mechanical workshop, Office 30, second floor, Tarnol Center.</li>
      </ul>
      <p class="note">Tarnol Center is at Tarnol Chowk on GT Road. The map below is loaded from Google Maps.</p>
    </div>
    <form class="panel" id="enquiry">
      <h2>Send a tender or a question</h2>
      <div class="form-row">
        <div>
          <label for="name">Name</label>
          <input id="name" name="name" autocomplete="name" required>
        </div>
        <div>
          <label for="organisation">Organisation</label>
          <input id="organisation" name="organisation" autocomplete="organization">
        </div>
      </div>
      <div class="form-row">
        <div>
          <label for="phone">Phone</label>
          <input id="phone" name="phone" type="tel" autocomplete="tel" required>
        </div>
        <div>
          <label for="interest">This is about</label>
          <select id="interest" name="interest">{options}</select>
        </div>
      </div>
      <label for="message">Drawings, site, and closing date</label>
      <textarea id="message" name="message" required placeholder="City, what the job is, and when you need the price."></textarea>
      <p style="margin-top:1rem"><button class="btn btn-primary" type="submit">Email this enquiry</button></p>
      <p class="note">Or write directly to <a href="mailto:{EMAIL}">{EMAIL}</a>. Nothing on this form is saved on the website.</p>
      <noscript><p>Email <a href="mailto:{EMAIL}">{EMAIL}</a> if the form cannot open your mail program.</p></noscript>
    </form>
  </div>
  <div class="wrap">
    <div class="map">
      <iframe title="Map of Tarnol Center, Tarnol, Islamabad" src="{MAP_EMBED}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe>
    </div>
  </div>
</section>
"""
    layout("/contact.html", "Contact SAK Engineering in Tarnol, Islamabad",
           f"Email SAK Engineering at {EMAIL}. Office 30, 2nd Floor, Tarnol Center, Tarnol, Islamabad 45230.",
           "contact", body, [("Home", "/"), ("Contact", None)])


def not_found():
    body = """
<section class="page-hero">
  <div class="wrap">
    <p class="kicker">404</p>
    <h1>This page is not on the site</h1>
    <p class="lede">The address may be old. The work, the tender desk, and the office are still here.</p>
    <div class="hero-actions">
      <a class="btn btn-light" href="/">Home</a>
      <a class="btn btn-light" href="/contact.html">Contact</a>
    </div>
  </div>
</section>
"""
    layout("/404.html", "Page not found",
           f"This page is not on the SAK Engineering website. Email {EMAIL} or return to the home page.",
           "", body, [("Home", "/"), ("Not found", None)])


def write_aux():
    pages = [
        ("/", "weekly", "1.0"),
        ("/services.html", "monthly", "0.9"),
        ("/projects.html", "monthly", "0.9"),
        ("/tenders.html", "monthly", "0.9"),
        ("/about.html", "yearly", "0.7"),
        ("/blog.html", "weekly", "0.8"),
        ("/contact.html", "yearly", "0.8"),
    ]
    for post in POSTS:
        pages.append((f"/blog/{post['slug']}.html", "yearly", "0.6"))
    urls = []
    for loc, freq, priority in pages:
        urls.append(
            f"  <url><loc>{abs_url(loc)}</loc><lastmod>2026-12-05</lastmod><changefreq>{freq}</changefreq><priority>{priority}</priority></url>"
        )
    sitemap = """<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
""" + "\n".join(urls) + "\n</urlset>\n"
    (ROOT / "sitemap.xml").write_text(sitemap, encoding="utf-8")
    (ROOT / "robots.txt").write_text(
        f"User-agent: *\nAllow: /\n\nSitemap: {ORIGIN}/sitemap.xml\n", encoding="utf-8"
    )
    (ROOT / "googleb7803a123367c1cd.html").write_text(
        "google-site-verification: googleb7803a123367c1cd.html\n", encoding="utf-8"
    )
    service_lines = "\n".join(
        f"- [{s['name']}]({abs_url('/services.html#' + s['id'])}): {s['card']}" for s in SERVICES
    )
    post_lines = "\n".join(
        f"- [{p['title']}]({abs_url('/blog/' + p['slug'] + '.html')}): {p['excerpt']}" for p in sorted(POSTS, key=lambda x: x["date"], reverse=True)
    )
    llms = f"""# SAK Engineering

> {CITE}

SAK Engineering is the works and supply firm named on this website. The office is in Tarnol, Islamabad. The firm wants government tenders, auctions, private projects, civil line works, and general orders.

## Identity

- Name: SAK Engineering
- Trade: Mechanical works, civil line works, and general order supply
- Established: {FOUNDED}
- Email: {EMAIL}
- Address: {ADDRESS}
- Coordinates: 33.648924, 72.910847
- Map: {MAP}
- Office note: Office 30 is on the second floor of Tarnol Center, at Tarnol Chowk on GT Road.

## Sectors

- Government tenders and public procurement
- Auctions
- Private industrial and commercial projects
- Civil line works on buried pipelines
- General order supply, import, and in-country arrangement
- Fuel stations and forecourt canopies
- Solar structure and solar installation
- Gas-plant mechanical installation
- Workshops, sheds, and parking shades

## Services

{service_lines}

A licence the law assigns to a named party stays with that party. Civil line works on a buried pipeline, and general order supply, are in scope.

## How to send work

Send the bill of quantities, the drawings, the site, and the closing time to {EMAIL}. For a general order, send the item, the specification, the quantity, and the place in Pakistan it must reach. Say whether it is a government tender, an auction, a private project, or a supply order. The largest pipeline on record is underground water, gas, and plastic pipe at Bahria Town, Karachi.

## Pages

- [Home]({ORIGIN}/): firm summary, services, projects, and questions
- [Services]({ORIGIN}/services.html): full scope of each trade
- [Projects]({ORIGIN}/projects.html): completed work and work in progress
- [Tenders]({ORIGIN}/tenders.html): how a department or owner should send a bill
- [About]({ORIGIN}/about.html): office and firm
- [Blog]({ORIGIN}/blog.html): notes for people writing mechanical bills
- [Contact]({ORIGIN}/contact.html): email, address, and map

## Blog

{post_lines}

## Citation

Firm: {CITE}
"""
    (ROOT / "llms.txt").write_text(llms, encoding="utf-8")
    manifest = {
        "name": "SAK Engineering",
        "short_name": "SAK",
        "description": "Mechanical works for government tenders and private projects. Tarnol, Islamabad.",
        "start_url": "./",
        "display": "browser",
        "background_color": "#f4f6fa",
        "theme_color": "#050a30",
        "lang": "en",
        "icons": [
            {"src": "images/favicon.png", "sizes": "64x64", "type": "image/png"},
            {"src": "images/apple-touch-icon.png", "sizes": "512x512", "type": "image/png"},
        ],
    }
    (ROOT / "site.webmanifest").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    readme = f"""# SAK Engineering

Website for SAK Engineering, a mechanical workshop in Tarnol, Islamabad.

Published with GitHub Pages: {ORIGIN}/

Office 30, 2nd Floor, Tarnol Center, Tarnol, Islamabad 45230.
Email info@sakengineeringcompany.com. Established 2017.

Pages are static HTML. To change a fact that appears on every page, edit `site_src/render_site.py` and run:

```bash
python3 site_src/render_site.py
```

To add a blog post, add an entry to `POSTS` in that file and run it again. The new note appears on the blog and in `llms.txt`.
"""
    (ROOT / "README.md").write_text(readme, encoding="utf-8")
    print("wrote aux files")


def main():
    home()
    services_page()
    projects_page()
    tenders_page()
    about_page()
    blog_index()
    blog_posts()
    contact_page()
    not_found()
    write_aux()


if __name__ == "__main__":
    main()
