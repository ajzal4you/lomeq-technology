#!/usr/bin/env python3
"""Generates the static LOMEQ site into <repo>/_new. Plain HTML output, no build step needed on Vercel."""
import json, os, sys

OUT = sys.argv[1]
SITE = "https://lomeqme.com"
PHONE1, PHONE1_T = "+971507802706", "+971 50 780 2706"
PHONE2, PHONE2_T = "+971542441755", "+971 54 244 1755"
WA = "https://wa.me/971507802706"

ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
I = {
 "phone": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg>',
 "mail": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>',
 "pin": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M12 21s-7-6.2-7-12a7 7 0 0 1 14 0c0 5.8-7 12-7 12z"/><circle cx="12" cy="9" r="2.5"/></svg>',
 "check": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><path d="m4 12 5 5L20 6"/></svg>',
 "shield": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M12 3 4 6v6c0 5 3.5 8 8 9 4.5-1 8-4 8-9V6z"/></svg>',
 "flow": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M4 7h12l-3-3M20 17H8l3 3"/></svg>',
 "cert": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><circle cx="12" cy="9" r="5"/><path d="m9 13-2 8 5-3 5 3-2-8"/></svg>',
 "wa": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.7 14.9L2 22l5.3-1.4A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3.1.8.8-3-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.3-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6a2.7 2.7 0 0 0 1.8-1.3 2.2 2.2 0 0 0 .1-1.3c0-.1-.2-.2-.4-.3z"/></svg>',
}

SERVICES = {
 "door-automation": dict(
   name="Door Automation", short="door automation", layer=5, where="Building doors",
   title="Security Door Automation Systems",
   lead="Automatic doors that keep high-traffic entrances moving while controlling who gets through — engineered for safety, access-control integration and Dubai's climate.",
   overview="Security, safety and seamless automatic operation of building entrances have become a crucial part of modern life. LOMEQ designs, installs and maintains door automation that integrates advanced technology to protect people and property while keeping traffic flowing smoothly.",
   img=None,
   products=[("Automatic sliding doors","Smooth, quiet operation for lobbies, malls, hospitals and other high-footfall entrances.",None),
             ("Swing door operators","Automation for new or existing swing doors, including accessible and back-of-house entrances.",None),
             ("Access-controlled entrances","Doors linked to card, biometric or intercom systems so only authorised people get through.",None)],
   benefits=[("shield","Enhanced security","State-of-the-art locking and access features protect against unauthorised entry."),
             ("flow","Seamless operation","Automated doors keep traffic moving smoothly and conveniently in busy areas."),
             ("cert","Safety compliance","Safety sensors help prevent accidents and support modern building standards.")],
   features=["Motion sensors for automatic opening and closing","Emergency fail-safe mechanisms","Access control integration","Durable and weather-resistant designs","Energy-efficient operation"],
   related=["entrance-control","steel-glass","maintenance-amc"]),
 "hvm-hydraulic": dict(
   name="HVM & Hydraulic", short="HVM solutions", layer=1, where="Perimeter",
   title="Hostile Vehicle Mitigation & Hydraulic Engineering",
   lead="Hydraulic bollards, road blockers and tyre killers that stop unauthorised vehicles at the perimeter — before they get anywhere near people or buildings.",
   overview="Hostile Vehicle Mitigation (HVM) is a protective security discipline focused on reducing the risks of vehicle-borne threats, from vandalism to sophisticated or aggressive attacks by determined criminals or terrorists. LOMEQ supplies, installs and maintains HVM systems that protect people and infrastructure while keeping authorised traffic flowing.",
   img="blocker-a.jpg",
   products=[("Hydraulic bollards","Automatic rising bollards that let authorised vehicles in and keep everything else out.","blocker-a.jpg"),
             ("Road blockers","Heavy-duty surface or shallow-mount blockers for high-security vehicle entrances.","blocker-b.jpg"),
             ("Tyre killers & barrier lines","Tyre killers, crash-rated gates and barriers, combined to suit the threat and the site.","hydro-b.jpg")],
   benefits=[("shield","Improved security","Measures designed to stop unauthorised vehicles before they can get close to people or buildings."),
             ("flow","Traffic management","Streamlined traffic flow and access control for high-security areas."),
             ("cert","Enhanced safety","Designed with recognised safety standards in mind to reduce the risk of vehicle-borne incidents.")],
   features=["Anti-ram barriers and bollards","Access control and monitoring systems","Crash-rated gates and fencing","Integration with advanced surveillance","Customisable solutions for diverse threats"],
   related=["gates-parking","entrance-control","maintenance-amc"]),
 "gates-parking": dict(
   name="Gates, Barriers & Parking", short="gates & parking", layer=2, where="Gate line & parking",
   title="Gates, Barriers & Parking Management",
   lead="Automatic gates, boom barriers and parking management systems that keep vehicle access controlled, recorded and moving.",
   overview="The gate line is where most vehicle traffic meets your security. LOMEQ installs and maintains sliding and swing gates, boom barriers and parking management systems for residential, commercial and industrial sites, integrated with your access control.",
   img="gate-a.jpg",
   products=[("Boom barriers","Fast, reliable barriers for car-park, compound and checkpoint entrances.","gate-a.jpg"),
             ("Sliding & swing gates","Automated gates built for daily use, from villas to industrial compounds.","gate-b.jpg"),
             ("Parking management","Barrier-controlled entry and exit with access integration for efficient car-park operations.","gate.jpg")],
   benefits=[("shield","Controlled access","Only authorised vehicles get through, with every entry under your control."),
             ("flow","Efficient operations","Faster entry and exit and less queuing at peak times."),
             ("cert","Built to last","Installed and maintained for heavy daily use and harsh conditions.")],
   features=["Sliding, swing and cantilever gate automation","Boom barriers for entry and exit lanes","Access control and intercom integration","Safety loops and photocells","Installation and maintenance of gates and barriers"],
   related=["hvm-hydraulic","entrance-control","maintenance-amc"]),
 "entrance-control": dict(
   name="Entrance Solutions", short="entrance solutions", layer=4, where="Lobby & entry points",
   title="Entrance Solutions",
   lead="Turnstiles, speed gates and access gates that manage the flow of people through offices, metro stations, airports, hotels and banks.",
   overview="Entrance Solutions are designed to regulate the flow of people, monitor access and manage entrances in premises such as offices, metro stations, airports, hotels and banks. Our systems provide secure, seamless access control matched to the needs of each facility.",
   img="entrance-b.jpg",
   products=[("Turnstiles","Full-height and waist-height turnstiles for efficient, secure pedestrian access.","entrance-a.jpg"),
             ("Speed gates & access gates","Glass speed gates for lobbies that need security without a hostile look.","entrance-b.jpg"),
             ("Sliding doors","Automatic doors for high-traffic areas, combining safety and convenience.",None)],
   benefits=[("shield","Stronger building security","Advanced access control at every pedestrian entry point."),
             ("flow","Efficient flow of people","Less congestion and fewer delays, even at peak times."),
             ("cert","Customised to the site","Configured for your industry, footfall and access-control system.")],
   features=["Full-height and waist-height turnstiles","Speed gates and swing gates","Accessible wide lanes","Card, QR and biometric reader integration","Installation and maintenance"],
   related=["door-automation","gates-parking","maintenance-amc"]),
 "steel-glass": dict(
   name="Steel, Aluminium & Glass", short="steel & glass", layer=6, where="Building fabric",
   title="Steel, Aluminium & Glass Solutions",
   lead="Custom-made steel, aluminium and glass products for security and industrial use in residential, commercial and industrial buildings.",
   overview="LOMEQ designs and installs a wide range of custom steel, aluminium and glass products for security, in residential, commercial and industrial applications. Each solution is made to the client's requirements, built to last, to work well and to look right.",
   img="stairs.jpg",
   products=[("Steel security doors","High-strength doors designed for maximum security in residential and commercial spaces.",None),
             ("Industrial partitions","Durable aluminium and steel partitions for organising industrial spaces.",None),
             ("Custom glass panels","Glass in steel and aluminium frames, for a modern look with security built in.","stairs.jpg")],
   benefits=[("shield","Security first","Products specified for strength and resistance to forced entry."),
             ("flow","Made to measure","Designed and fabricated to the exact needs of your site."),
             ("cert","Durable finish","Materials and finishes chosen for long life and low maintenance.")],
   features=["Design and installation of steel, aluminium and glass products","Security doors and frames","Partitions, railings and staircases","Glass balustrades and panels","Residential, commercial and industrial projects"],
   related=["door-automation","turnkey-mep","maintenance-amc"]),
 "turnkey-mep": dict(
   name="Turnkey, Civil & MEP", short="turnkey contracting", layer=0, where="Whole project",
   title="Turnkey, Civil, MEP & Electromechanical Works",
   lead="One contractor for the whole job, from civil works and cabling to electromechanical integration, so your security systems are installed right the first time.",
   overview="Security hardware depends on the civil works, power and cabling behind it. LOMEQ provides turnkey project contracting, with civil, MEP and cabling works and the electromechanical integration that brings everything together, giving you a single point of responsibility from start to finish.",
   img="electro.jpg",
   products=[("Turnkey contracting","Complete projects delivered under one contract, from design to handover.",None),
             ("Civil, MEP & cabling","Foundations, ducting, power and data cabling for security installations.","electro.jpg"),
             ("Electromechanical works","Integration of drives, controls and power so every system works together.","electrician.jpg")],
   benefits=[("shield","One point of responsibility","A single team accountable from groundworks to handover."),
             ("flow","Fewer interfaces","No gaps between the civil contractor, the electrician and the security supplier."),
             ("cert","Done right the first time","Civil and electrical work planned around the equipment it supports.")],
   features=["Turnkey project contracting","Civil works for bollards, blockers and gates","MEP and structured cabling","Electromechanical integration","Testing, commissioning and handover"],
   related=["hvm-hydraulic","gates-parking","maintenance-amc"]),
 "maintenance-amc": dict(
   name="Maintenance & AMC", short="AMC plans", layer=0, where="Every layer",
   title="Annual Maintenance Contracts (AMC)",
   lead="Planned maintenance and fast support for every security product we install, and for systems installed by others.",
   overview="Security systems only protect you if they work every time. LOMEQ's Annual Maintenance Contracts cover planned preventive maintenance, inspections and repairs for door automation, HVM, gates, barriers and entrance systems, helping to reduce downtime and extend equipment life.",
   img="electrician.jpg",
   products=[("Preventive maintenance","Scheduled inspections, servicing and adjustments to catch problems early.","electrician.jpg"),
             ("Breakdown support","Responsive call-outs and repairs to get systems back in service.",None),
             ("Upgrades & retrofits","Modernising older equipment, controls and safety devices.",None)],
   benefits=[("shield","Reliable protection","Systems kept in working order so they protect you when it matters."),
             ("flow","Less downtime","Planned servicing prevents most unexpected failures."),
             ("cert","Longer equipment life","Regular care protects your investment.")],
   features=["Annual Maintenance Contracting (AMC) for security products","Door automation, HVM, gates, barriers and turnstiles","Planned preventive maintenance visits","Repairs and spare parts","Service records for every visit"],
   related=["door-automation","hvm-hydraulic","entrance-control"]),
}

LAYERS = [
 dict(n="01", where="Perimeter", title="Stop hostile vehicles at the kerb", short="HVM", href="hvm-hydraulic.html",
      text="Hydraulic bollards, road blockers and tyre killers form the outer line, keeping vehicle-borne threats away from people and buildings.",
      items=["Hydraulic bollards","Road blockers","Tyre killers","Crash-rated gates"]),
 dict(n="02", where="Gate line", title="Control every vehicle that enters", short="gates & barriers", href="gates-parking.html",
      text="Automatic sliding and swing gates and boom barriers decide which vehicles get through, linked to your access control.",
      items=["Sliding & swing gates","Boom barriers","Access control integration","Safety loops & photocells"]),
 dict(n="03", where="Parking", title="Keep traffic moving inside", short="parking management", href="gates-parking.html",
      text="Parking management systems keep entry and exit efficient while keeping track of who is on site.",
      items=["Barrier-controlled entry & exit","Car-park access","Efficient operations"]),
 dict(n="04", where="Lobby", title="Manage the flow of people", short="entrance solutions", href="entrance-control.html",
      text="Turnstiles, speed gates and access gates let authorised people through quickly and stop everyone else.",
      items=["Turnstiles","Speed gates","Access gates","Reader integration"]),
 dict(n="05", where="Doors", title="Secure, automatic entrances", short="door automation", href="door-automation.html",
      text="Automatic doors with motion sensors, fail-safe mechanisms and access control keep the building open to the right people.",
      items=["Automatic sliding doors","Swing door operators","Fail-safe mechanisms","Access control"]),
 dict(n="06", where="Building fabric", title="Strength built into the building", short="steel & glass", href="steel-glass.html",
      text="Custom steel, aluminium and glass products, from security doors to glass panels and partitions, finish the envelope.",
      items=["Steel security doors","Industrial partitions","Custom glass panels"]),
]

NAV = [("index.html#services","Services","services"),("index.html#layers","How we protect","layers"),("about.html","About","about"),("contact.html","Contact","contact")]

def head(title, desc, path, extra=""):
    url = SITE + "/" + ("" if path == "index.html" else path.replace(".html",""))
    return f'''<!doctype html>
<html lang="en" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#121416">
<meta property="og:type" content="website">
<meta property="og:site_name" content="LOMEQ Technical Services">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/img/og.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="assets/img/favicon.png">
<link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..900&family=JetBrains+Mono:wght@500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/site.css">
{extra}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
'''

CUR = ' aria-current="page"'
def header(active):
    links = "".join(
        f'<a href="{h}"{CUR if k == active else ""}>{t}</a>' for h, t, k in NAV)
    return f'''<div class="topbar"><div class="wrap">
  <div class="tb-loc"><span class="dot" aria-hidden="true"></span>Security engineering · Dubai, UAE</div>
  <div class="tb-links"><a href="tel:{PHONE1}">{PHONE1_T}</a><a class="tb-mail" href="mailto:info@lomeqme.com">info@lomeqme.com</a></div>
</div></div>
<header class="site-header"><div class="wrap">
  <a class="brand" href="index.html" aria-label="LOMEQ Technical Services home"><img src="assets/img/logo-mark.png" alt="LOMEQ" width="600" height="200"><span class="brand-sub">Technical Services<br>Co. LLC</span></a>
  <button class="nav-toggle" aria-label="Menu" aria-expanded="false" aria-controls="nav"><span></span><span></span><span></span></button>
  <nav class="nav" id="nav" aria-label="Main">{links}<a class="btn" href="contact.html">Request a survey {ARROW}</a></nav>
</div></header>
'''

def cta_band():
    return f'''<div class="hazard" aria-hidden="true"></div>
<section class="cta-band"><div class="wrap">
  <div class="reveal">
    <p class="eyebrow">Start a project</p>
    <h2>Planning a new site or upgrading an entrance?</h2>
    <p class="lead" style="color:var(--muted-on-dark);margin-top:20px">Tell us what you need to protect. We'll visit the site, assess it and recommend the right mix of systems.</p>
    <div class="hero-ctas on-dark" style="margin-top:28px"><a class="btn btn-hazard" href="contact.html">Request a site survey {ARROW}</a></div>
  </div>
  <div class="contact-lines reveal">
    <a href="tel:{PHONE1}"><span><small>Call</small>{PHONE1_T}</span>{I["phone"]}</a>
    <a href="{WA}" target="_blank" rel="noopener"><span><small>WhatsApp</small>Chat with our team</span>{I["wa"]}</a>
    <a href="mailto:sales@lomeqme.com"><span><small>Email</small>sales@lomeqme.com</span>{I["mail"]}</a>
  </div>
</div></section>
'''

def footer():
    svc = "".join(f'<li><a href="{k}.html">{v["name"]}</a></li>' for k, v in SERVICES.items())
    return f'''<footer class="site-footer"><div class="wrap">
  <div class="foot-grid">
    <div>
      <img class="foot-logo" src="assets/img/logo-full.png" alt="LOMEQ Technical Services Co. LLC" width="640" height="276" loading="lazy">
      <p style="margin-top:22px;max-width:34ch">Security engineering in Dubai: we design, install and maintain systems from the perimeter to the front door.</p>
    </div>
    <div><h4>Services</h4><ul>{svc}</ul></div>
    <div><h4>Company</h4><ul><li><a href="index.html">Home</a></li><li><a href="index.html#layers">How we protect</a></li><li><a href="about.html">About us</a></li><li><a href="contact.html">Contact</a></li></ul></div>
    <div><h4>Contact</h4><ul>
      <li>Office LHEU-GF-079, Wafi Tower<br>Oud Metha, Dubai, UAE<br>PO Box 62838</li>
      <li><a href="tel:{PHONE1}">{PHONE1_T}</a><br><a href="tel:{PHONE2}">{PHONE2_T}</a></li>
      <li><a href="mailto:info@lomeqme.com">info@lomeqme.com</a><br><a href="mailto:sales@lomeqme.com">sales@lomeqme.com</a></li>
    </ul></div>
  </div>
  <div class="foot-bottom"><span>© <span data-year>2026</span> LOMEQ Technical Services Co. LLC. All rights reserved.</span><span>Dubai · United Arab Emirates</span></div>
</div></footer>
<a class="wa-float" href="{WA}" target="_blank" rel="noopener" aria-label="Chat on WhatsApp">{I["wa"]}</a>
<script src="assets/js/site.js" defer></script>
</body>
</html>
'''

JSONLD = json.dumps({
  "@context": "https://schema.org", "@type": "LocalBusiness",
  "name": "LOMEQ Technical Services Co. LLC", "url": SITE,
  "logo": SITE + "/assets/img/logo-full.png", "image": SITE + "/assets/img/og.jpg",
  "telephone": PHONE1_T, "email": "info@lomeqme.com",
  "address": {"@type": "PostalAddress", "streetAddress": "Office LHEU-GF-079, Wafi Tower, Oud Metha", "postOfficeBoxNumber": "62838", "addressLocality": "Dubai", "addressCountry": "AE"},
  "areaServed": "United Arab Emirates",
  "description": "Security engineering contractor: door automation, hostile vehicle mitigation, entrance control, gates, barriers, parking management, steel & glass and AMC.",
}, indent=1)

# ---------------------------------------------------------------- site plan SVG
def plan_svg():
    # zones in order of LAYERS (outer -> inner). Each zone: highlight shape + pin.
    Y = "var(--hazard)"
    def zone(i, hl, px, py, label):
        n = LAYERS[i]["n"]
        return f'''<g class="zone" tabindex="0" role="button" aria-label="Layer {n}: {LAYERS[i]['where']}">
  <g class="hl">{hl}</g>
  <g class="pin"><circle class="pulse" cx="{px}" cy="{py}" r="11" fill="none" stroke="{Y}" stroke-width="1.5"/><circle class="core" cx="{px}" cy="{py}" r="11" fill="#e6e3dc"/><text x="{px}" y="{py+3.5}" text-anchor="middle">{n}</text></g>
  <text class="lbl" x="{px+18}" y="{py+4}">{label}</text>
</g>'''
    hz = Y
    return f'''<svg class="plan" viewBox="0 0 640 560" role="img" aria-labelledby="planT">
<title id="planT">Top-down site plan showing six layers of protection from the road to the building</title>
<defs>
 <pattern id="hzp" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="5" height="10" fill="{hz}"/></pattern>
 <pattern id="grid" width="20" height="20" patternUnits="userSpaceOnUse"><path d="M20 0H0V20" fill="none" stroke="#1d2125" stroke-width="1"/></pattern>
</defs>
<rect width="640" height="560" fill="url(#grid)"/>
<!-- road -->
<rect x="0" y="488" width="640" height="56" fill="#1a1d21"/>
<line x1="0" y1="516" x2="640" y2="516" stroke="#3a3f45" stroke-width="2" stroke-dasharray="18 14"/>
<text class="lbl" x="16" y="536">Public road</text>
<!-- access road into site -->
<rect x="272" y="400" width="96" height="88" fill="#1a1d21"/>
<!-- perimeter fence -->
<rect x="40" y="36" width="560" height="404" fill="none" stroke="#4a5058" stroke-width="2" stroke-dasharray="4 6"/>
<!-- parking -->
<rect x="70" y="262" width="500" height="132" fill="#15181b" stroke="#2c3137"/>
<g stroke="#3a3f45" stroke-width="1.5">{''.join(f'<line x1="{x}" y1="262" x2="{x}" y2="306"/><line x1="{x}" y1="350" x2="{x}" y2="394"/>' for x in list(range(90,270,30))+list(range(390,570,30)))}</g>
<rect x="272" y="262" width="96" height="132" fill="#1a1d21"/>
<!-- plaza + building -->
<rect x="150" y="60" width="340" height="150" fill="#23282d" stroke="#4a5058" stroke-width="1.5"/>
<g fill="#2c3238">{''.join(f'<rect x="{x}" y="76" width="34" height="18"/>' for x in range(170,480,46))}</g>
<rect x="268" y="196" width="104" height="14" fill="#3b4148"/>
<text class="lbl" x="166" y="190">Building</text>

<!-- ZONE 1: perimeter HVM: bollards + blocker on access road -->
{zone(0,
  f'<rect x="268" y="440" width="104" height="22" fill="url(#hzp)" stroke="{hz}" stroke-width="2"/>'
  + ''.join(f'<circle cx="{x}" cy="452" r="6" fill="{hz}"/>' for x in (60,84,108,132,156,180,204,228,252,388,412,436,460,484,508,532,556,580)),
  320, 474, "Perimeter · HVM")}
<g fill="#6c7178">{''.join(f'<circle cx="{x}" cy="452" r="4"/>' for x in (60,84,108,132,156,180,204,228,252,388,412,436,460,484,508,532,556,580))}</g>
<rect x="276" y="446" width="88" height="12" fill="#3a3f45"/>

<!-- ZONE 2: gate line -->
{zone(1,
  f'<rect x="264" y="404" width="112" height="28" fill="none" stroke="{hz}" stroke-width="2.5"/><line x1="272" y1="418" x2="368" y2="418" stroke="{hz}" stroke-width="5"/>',
  420, 418, "Gate & barrier")}
<line x1="272" y1="418" x2="356" y2="418" stroke="#9aa0a6" stroke-width="3"/><rect x="356" y="412" width="12" height="12" fill="#9aa0a6"/>

<!-- ZONE 3: parking -->
{zone(2,
  f'<rect x="70" y="262" width="500" height="132" fill="rgba(242,194,48,.12)" stroke="{hz}" stroke-width="2"/>',
  104, 328, "Parking")}

<!-- ZONE 4: lobby turnstiles -->
{zone(3,
  f'<rect x="262" y="214" width="116" height="40" fill="rgba(242,194,48,.14)" stroke="{hz}" stroke-width="2"/>' + ''.join(f'<rect x="{x}" y="226" width="6" height="18" fill="{hz}"/>' for x in (276,300,324,348)),
  420, 236, "Entry control")}
<g fill="#7b8188">{''.join(f'<rect x="{x}" y="228" width="4" height="14"/>' for x in (277,301,325,349))}</g>

<!-- ZONE 5: doors -->
{zone(4,
  f'<rect x="266" y="192" width="108" height="22" fill="none" stroke="{hz}" stroke-width="2.5"/><line x1="268" y1="203" x2="372" y2="203" stroke="{hz}" stroke-width="4"/>',
  200, 160, "Automatic doors")}

<!-- ZONE 6: building fabric -->
{zone(5,
  f'<rect x="150" y="60" width="340" height="150" fill="rgba(242,194,48,.08)" stroke="{hz}" stroke-width="3"/>',
  510, 110, "Steel & glass")}
</svg>'''

def layers_section():
    items = "".join(
        f'<li><button role="tab" aria-selected="false" aria-controls="layer-panel"><span class="n">{l["n"]}</span>{l["title"].split(" ")[0]} {" ".join(l["title"].split(" ")[1:3])}<span class="where">{l["where"]}</span></button></li>'
        for l in LAYERS)
    # simpler tab labels
    names = ["Perimeter defence","Gate line","Parking","Entry control","Automatic doors","Building fabric"]
    items = "".join(
        f'<li role="presentation"><button role="tab" aria-selected="false" aria-controls="layer-panel"><span class="n">{l["n"]}</span>{names[i]}<span class="where">{l["where"]}</span></button></li>'
        for i, l in enumerate(LAYERS))
    return f'''<section class="layers on-dark pad grid-bg" id="layers" data-layers>
<div class="wrap">
  <div class="sec-head reveal">
    <div><p class="eyebrow">Layers of protection</p><h2>From the kerb<br>to the <span class="gold">front door.</span></h2></div>
    <p class="lead">Good security works in layers. Click a layer on the site plan to see the LOMEQ systems that protect it. We supply, install and maintain every one of them.</p>
  </div>
  <div class="layers-ui">
    <div class="plan-wrap reveal"><span class="legend">Site plan · not to scale</span>{plan_svg()}</div>
    <div class="reveal">
      <ul class="layer-list" role="tablist" aria-label="Protection layers">{items}</ul>
      <div class="layer-panel" id="layer-panel" role="tabpanel" aria-live="polite"></div>
    </div>
  </div>
</div>
<script type="application/json" id="layers-data">{json.dumps(LAYERS)}</script>
</section>
'''

# ---------------------------------------------------------------- home
def home():
    svc_cards = [
      ("door-automation","Door Automation","Automatic doors for secure, safe and seamless building entrances.",["Sliding","Swing","Access control"]),
      ("hvm-hydraulic","HVM & Hydraulic","Bollards, road blockers and tyre killers against vehicle-borne threats.",["Bollards","Road blockers","Tyre killers"]),
      ("entrance-control","Entrance Solutions","Turnstiles and speed gates that manage the flow of people.",["Turnstiles","Speed gates","Access gates"]),
      ("gates-parking","Gates, Barriers & Parking","Automatic gates, boom barriers and parking management systems.",["Gates","Barriers","Parking"]),
      ("steel-glass","Steel, Aluminium & Glass","Custom security doors, partitions and glass for every building type.",["Security doors","Partitions","Glass"]),
      ("turnkey-mep","Turnkey, Civil & MEP","Turnkey contracting with civil, MEP, cabling and electromechanical works.",["Turnkey","MEP","Cabling"]),
    ]
    cards = ""
    for i, (k, t, d, tags) in enumerate(svc_cards):
        cards += f'''<a class="svc reveal" href="{k}.html"><span class="num">{i+1:02d} / 07</span><span class="go">{ARROW}</span><h3>{t}</h3><p>{d}</p><div class="tags">{"".join(f"<span>{x}</span>" for x in tags)}</div></a>'''
    cards += f'''<a class="svc wide reveal" href="maintenance-amc.html" style="grid-column:span 12"><span class="num">07 / 07</span><span class="go">{ARROW}</span><h3>Annual Maintenance Contracts (AMC)</h3><p>Planned maintenance and fast support for door automation, HVM, gates, barriers and turnstiles, keeping every layer working when it matters.</p><div class="tags"><span>Preventive maintenance</span><span>Breakdown support</span><span>Upgrades</span></div></a>'''

    sectors = ["Offices","Metro stations","Airports","Hotels","Banks","Residential","Commercial","Industrial"]
    sl = "".join(f"<li>{s}</li>" for s in sectors)

    body = head("LOMEQ Technical Services | Security Engineering in Dubai, UAE",
                "LOMEQ designs, installs and maintains door automation, hostile vehicle mitigation (bollards, road blockers), entrance control, gates, barriers, parking systems and custom steel & glass in Dubai, UAE.",
                "index.html", f'<script type="application/ld+json">{JSONLD}</script>\n')
    body += header("home")
    body += f'''<main id="main">
<section class="hero grid-bg-light"><div class="wrap">
  <div>
    <p class="eyebrow reveal">Security engineering · Dubai, UAE</p>
    <h1 class="reveal">Secure every layer, from the <em>kerb</em> to the <em>door.</em></h1>
    <p class="lead reveal">LOMEQ designs, installs and maintains door automation, hostile vehicle mitigation, entrance control, gates, barriers and custom steel &amp; glass. One accountable contractor for your whole site.</p>
    <div class="hero-ctas reveal"><a class="btn" href="contact.html">Request a site survey {ARROW}</a><a class="btn btn-ghost" href="#layers">See how we protect a site</a></div>
    <div class="hero-meta reveal"><span><b>7</b> service lines</span><span><b>6</b> layers of protection</span><span><b>Design → Install → Maintain</b></span></div>
  </div>
  <div class="hero-visual reveal" aria-hidden="false">
    <span class="corner tl" aria-hidden="true"></span><span class="corner br" aria-hidden="true"></span>
    <div class="ph-main"><img src="assets/img/blocker-a.jpg" alt="Row of automatic hydraulic security bollards protecting a site entrance" width="1080" height="535" fetchpriority="high"></div>
    <div class="ph-sub"><img src="assets/img/entrance-b.jpg" alt="Glass speed gates controlling pedestrian access in a lobby" width="1080" height="535" loading="lazy"></div>
    <span class="stripe" aria-hidden="true"></span>
    <div class="spec-tag"><span class="k">Layer 01 · Perimeter</span><span class="v">Hydraulic bollards</span></div>
  </div>
</div></section>

<div class="sectors" aria-label="Sectors we serve"><div class="track"><ul>{sl}</ul><ul aria-hidden="true">{sl}</ul></div></div>

<section class="pad" id="services"><div class="wrap">
  <div class="sec-head reveal">
    <div><p class="eyebrow">What we do</p><h2>Security systems, <span class="gold">engineered</span> and maintained.</h2></div>
    <p class="lead">From turnkey projects to a single automatic door, our team handles the civil works, installation, integration and long-term maintenance of the systems that protect your people and property.</p>
  </div>
  <div class="svc-grid">{cards}</div>
</div></section>

{layers_section()}

<section class="pad"><div class="wrap">
  <div class="sec-head reveal">
    <div><p class="eyebrow">How we work</p><h2>One team, <span class="gold">start to finish.</span></h2></div>
    <p class="lead">No gaps between the civil contractor, the electrician and the security supplier. We take responsibility for the whole job.</p>
  </div>
  <div class="steps">
    <div class="step reveal"><h3>Site survey</h3><p>We visit the site, review the risks and traffic flows, and understand how the building is used.</p></div>
    <div class="step reveal"><h3>Design &amp; spec</h3><p>We recommend the right systems and specify the equipment, civil works and integration.</p></div>
    <div class="step reveal"><h3>Install</h3><p>Our teams carry out the civil, MEP, cabling and electromechanical works and install the equipment.</p></div>
    <div class="step reveal"><h3>Test &amp; hand over</h3><p>Every system is commissioned, tested and handed over with training for your team.</p></div>
    <div class="step reveal"><h3>Maintain</h3><p>AMC plans with planned maintenance and fast support keep every system reliable.</p></div>
  </div>
</div></section>

<section class="pad tint"><div class="wrap split">
  <div class="reveal">
    <div class="photo-frame"><img src="assets/img/hydro-b.jpg" alt="Road blocker and boom barrier at a secure vehicle entrance" width="1080" height="535" loading="lazy"><span class="cap">Road blocker + barrier · Vehicle checkpoint</span></div>
  </div>
  <div class="reveal">
    <p class="eyebrow">About LOMEQ</p>
    <h2>A trusted partner in <span class="gold">security.</span></h2>
    <p class="lead" style="margin-top:22px">LOMEQ provides engineering security solutions to clients across many industries. We're built on a commitment to innovation, excellence and customer satisfaction.</p>
    <p style="color:var(--muted)">Our mission: to help people and businesses protect what matters most to them, with premium security solutions they can rely on.</p>
    <div class="values"><div><b>Trust</b><span>We do what we say.</span></div><div><b>Respect</b><span>For people, sites and schedules.</span></div><div><b>Commitment</b><span>From survey to AMC.</span></div><div><b>Teamwork</b><span>One team, one goal.</span></div></div>
    <p style="margin-top:30px"><a class="link-arrow" href="about.html">More about us {ARROW}</a></p>
  </div>
</div></section>
</main>
'''
    body += cta_band() + footer()
    return body

# ---------------------------------------------------------------- service page
def door_demo():
    return '''<div class="door-demo" role="img" aria-label="Animated illustration of an automatic sliding door opening when its sensor detects a person">
<svg viewBox="0 0 520 300"><defs><clipPath id="opening"><rect x="20" y="40" width="480" height="230"/></clipPath></defs>
<rect x="0" y="0" width="520" height="300" fill="#0d0f11"/>
<rect x="14" y="20" width="492" height="22" fill="#2a2f35"/><circle cx="260" cy="31" r="5" fill="#f2c230"/>
<polygon class="beam" points="260,36 170,270 350,270" fill="rgba(242,194,48,.12)" stroke="rgba(242,194,48,.5)" stroke-dasharray="4 5"/>
<g clip-path="url(#opening)">
 <g class="leaf-l"><rect x="142" y="44" width="116" height="226" fill="rgba(160,190,210,.18)" stroke="#9aa0a6" stroke-width="3"/><line x1="246" y1="140" x2="246" y2="180" stroke="#9aa0a6" stroke-width="4"/></g>
 <g class="leaf-r"><rect x="262" y="44" width="116" height="226" fill="rgba(160,190,210,.18)" stroke="#9aa0a6" stroke-width="3"/><line x1="274" y1="140" x2="274" y2="180" stroke="#9aa0a6" stroke-width="4"/></g>
</g>
<rect x="20" y="44" width="122" height="226" fill="#1c2024" stroke="#33383e"/><rect x="378" y="44" width="122" height="226" fill="#1c2024" stroke="#33383e"/>
<line x1="0" y1="271" x2="520" y2="271" stroke="#4a5058" stroke-width="2"/>
<text x="20" y="292" font-family="JetBrains Mono, monospace" font-size="11" fill="#7b8087" letter-spacing="1.5">SENSOR · FAIL-SAFE · ACCESS CONTROL</text>
</svg></div>'''

def service_page(key):
    s = SERVICES[key]
    hero_img = (f'<div class="ph-img"><img src="assets/img/{s["img"]}" alt="{s["products"][0][0]} installed by LOMEQ" width="1080" height="535">'
                f'<span class="layer-chip">{("Layer 0"+str(s["layer"])+" · ") if s["layer"] else ""}{s["where"]}</span></div>') if s["img"] else door_demo()
    meter = ""
    if s["layer"]:
        meter = '<div class="layer-meter" aria-hidden="true">' + "".join(f'<span class="{"on" if i+1==s["layer"] else ""}"></span>' for i in range(6)) + f'</div><div class="layer-meter-label">Layer {s["layer"]:02d} of 6 · {s["where"]}</div>'
    else:
        meter = '<div class="layer-meter" aria-hidden="true">' + '<span class="on"></span>'*6 + f'</div><div class="layer-meter-label">Covers all 6 layers</div>'
    prods = ""
    for i, (t, d, im) in enumerate(s["products"]):
        img = f'<div class="pimg"><img src="assets/img/{im}" alt="{t}" loading="lazy" width="1080" height="535"></div>' if im else ""
        prods += f'<article class="product reveal{"" if im else " noimg"}">{img}<div class="pbody"><span class="num">{i+1:02d}</span><h3>{t}</h3><p>{d}</p></div></article>'
    bens = "".join(f'<div class="reveal"><span class="ic">{I[ic]}</span><b>{t}</b><p>{d}</p></div>' for ic, t, d in s["benefits"])
    feats = "".join(f'<li>{I["check"]}<span>{f}</span></li>' for f in s["features"])
    rel = "".join(f'<a href="{r}.html"><span><small>Related service</small>{SERVICES[r]["name"]}</span>{ARROW}</a>' for r in s["related"])
    body = head(f'{s["title"]} in Dubai | LOMEQ', s["lead"], f"{key}.html")
    body += header("services")
    body += f'''<main id="main">
<section class="page-hero grid-bg"><div class="wrap">
  <div>
    <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span>/</span><a href="index.html#services">Services</a><span>/</span><span>{s["name"]}</span></nav>
    <h1 style="font-size:clamp(40px,5.4vw,76px)">{s["title"]}</h1>
    <p class="lead">{s["lead"]}</p>
    <div class="hero-ctas on-dark" style="margin-top:30px"><a class="btn btn-hazard" href="contact.html">Get a quote {ARROW}</a><a class="btn btn-ghost" href="tel:{PHONE1}">Call {PHONE1_T}</a></div>
    {meter}
  </div>
  {hero_img}
</div></section>
<div class="hazard thin" aria-hidden="true"></div>

<section class="pad"><div class="wrap">
  <div class="sec-head reveal"><div><p class="eyebrow">Overview</p><h2>What we <span class="gold">supply &amp; install</span></h2></div><p class="lead">{s["overview"]}</p></div>
  <div class="products">{prods}</div>
</div></section>

<section class="pad on-dark"><div class="wrap">
  <div class="sec-head reveal"><div><p class="eyebrow">Why it matters</p><h2>Key benefits</h2></div><p class="lead">Installed, integrated and maintained by one team that's accountable for the whole system.</p></div>
  <div class="benefits">{bens}</div>
</div></section>

<section class="pad"><div class="wrap split">
  <div class="reveal"><p class="eyebrow">Capabilities</p><h2>Features &amp; <span class="gold">scope</span></h2><p class="lead" style="margin-top:20px">Every installation is specified for the site. Talk to us about your requirements and we'll recommend the right configuration.</p><p style="margin-top:28px"><a class="link-arrow" href="contact.html">Discuss your project {ARROW}</a></p></div>
  <ul class="checklist reveal">{feats}</ul>
</div></section>

<section class="pad-sm tint"><div class="wrap"><p class="eyebrow reveal">Explore more</p><div class="related reveal">{rel}</div></div></section>
</main>
'''
    body += cta_band() + footer()
    return body

# ---------------------------------------------------------------- about
def about():
    body = head("About LOMEQ | Security Engineering Contractor in Dubai",
                "LOMEQ Technical Services Co. LLC is a Dubai-based security engineering contractor providing door automation, HVM, entrance control, gates, barriers, steel & glass and maintenance.",
                "about.html")
    body += header("about")
    body += f'''<main id="main">
<section class="page-hero grid-bg"><div class="wrap">
  <div>
    <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span>/</span><span>About</span></nav>
    <h1 style="font-size:clamp(44px,6vw,84px)">Engineering <span class="gold">security</span> you can rely on.</h1>
    <p class="lead">LOMEQ Technical Services Co. LLC provides engineering security solutions to clients across many industries, from a single automatic door to complete turnkey projects.</p>
  </div>
  <div class="ph-img"><img src="assets/img/entrance-a.jpg" alt="Full-height turnstiles at a secure site entrance" width="1080" height="535"><span class="layer-chip">Est. in Dubai, UAE</span></div>
</div></section>
<div class="hazard thin" aria-hidden="true"></div>

<section class="pad"><div class="wrap split">
  <div class="reveal"><p class="eyebrow">Our story</p><h2>Built on <span class="gold">commitment.</span></h2></div>
  <div class="reveal">
    <p class="lead">LOMEQ is built on a commitment to innovation, excellence and customer satisfaction, and has become a trusted partner in the security industry.</p>
    <p style="color:var(--muted)">We cover the whole security envelope: hostile vehicle mitigation at the perimeter, gates and barriers, parking management, entrance control, door automation, and custom steel, aluminium and glass. Our turnkey, civil, MEP and electromechanical teams make sure everything is installed and integrated properly, and our AMC plans keep it working for years.</p>
  </div>
</div></section>

<section class="pad on-dark"><div class="wrap">
  <div class="sec-head reveal"><div><p class="eyebrow">Mission &amp; vision</p><h2>Protect what <span class="gold">matters most.</span></h2></div><p class="lead">We help individuals and businesses protect what matters most to them, delivering premium security solutions that keep our customers safe.</p></div>
  <div class="facts reveal"><div><b>7</b><span>Service lines, from HVM to AMC</span></div><div><b>6</b><span>Layers of protection, kerb to door</span></div><div><b>1</b><span>Accountable contractor, start to finish</span></div></div>
</div></section>

<section class="pad"><div class="wrap">
  <div class="sec-head reveal"><div><p class="eyebrow">Our values</p><h2>How we <span class="gold">work.</span></h2></div><p class="lead">Four values guide every survey, installation and service visit.</p></div>
  <div class="values reveal" style="margin-top:0">
    <div><b>Trust</b><span>Honest advice and transparent quotes. We recommend what the site actually needs.</span></div>
    <div><b>Respect</b><span>For our clients, their sites, their schedules and the people who use their buildings.</span></div>
    <div><b>Commitment</b><span>We stay with the project from survey and installation through to long-term maintenance.</span></div>
    <div><b>Teamwork</b><span>Civil, MEP and security specialists working as one team.</span></div>
  </div>
</div></section>
</main>
'''
    body += cta_band() + footer()
    return body

# ---------------------------------------------------------------- contact
def contact():
    opts = "".join(f'<label><input type="checkbox" name="service" value="{v["name"]}"><span>{v["name"]}</span></label>' for v in SERVICES.values())
    body = head("Contact LOMEQ | Request a Security Site Survey in Dubai",
                "Contact LOMEQ Technical Services in Dubai for door automation, HVM bollards and road blockers, turnstiles, gates, barriers, steel & glass and AMC. Call +971 50 780 2706.",
                "contact.html", f'<script type="application/ld+json">{JSONLD}</script>\n')
    body += header("contact")
    body += f'''<main id="main">
<section class="page-hero grid-bg"><div class="wrap" style="grid-template-columns:1fr">
  <div>
    <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span>/</span><span>Contact</span></nav>
    <h1 style="font-size:clamp(44px,6vw,84px)">Let's secure <span class="gold">your site.</span></h1>
    <p class="lead">Tell us about your project and we'll arrange a site survey. For anything urgent, call or WhatsApp us.</p>
  </div>
</div></section>
<div class="hazard thin" aria-hidden="true"></div>

<section class="pad"><div class="wrap contact-grid">
  <div class="reveal">
    <div class="info-card">
      <div>{I["phone"]}<div><small>Call us</small><a href="tel:{PHONE1}">{PHONE1_T}</a><br><a href="tel:{PHONE2}">{PHONE2_T}</a></div></div>
      <div>{I["mail"]}<div><small>Email</small><a href="mailto:info@lomeqme.com">info@lomeqme.com</a><br><a href="mailto:sales@lomeqme.com">sales@lomeqme.com</a></div></div>
      <div>{I["pin"]}<div><small>Office</small>Office LHEU-GF-079, Wafi Tower<br>Oud Metha, Dubai, UAE · PO Box 62838</div></div>
      <div>{I["wa"]}<div><small>WhatsApp</small><a href="{WA}" target="_blank" rel="noopener">Chat with our team</a></div></div>
    </div>
    <div class="map"><iframe title="LOMEQ office location, Wafi Tower, Dubai" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://maps.google.com/maps?q=Wafi%20Tower%2C%20Oud%20Metha%2C%20Dubai&z=15&output=embed"></iframe></div>
  </div>

  <form class="form reveal" data-enquiry novalidate>
    <p class="eyebrow">Project enquiry</p>
    <h2 style="font-size:clamp(28px,3vw,40px);margin-bottom:26px">Request a site survey</h2>
    <div class="row">
      <div class="field"><label for="f-name">Full name *</label><input id="f-name" name="name" required autocomplete="name"></div>
      <div class="field"><label for="f-company">Company</label><input id="f-company" name="company" autocomplete="organization"></div>
    </div>
    <div class="row">
      <div class="field"><label for="f-phone">Phone *</label><input id="f-phone" name="phone" type="tel" required autocomplete="tel" placeholder="+971"></div>
      <div class="field"><label for="f-email">Email</label><input id="f-email" name="email" type="email" autocomplete="email"></div>
    </div>
    <div class="field"><label for="f-loc">Site location</label><input id="f-loc" name="location" placeholder="e.g. Business Bay, Dubai"></div>
    <div class="field"><label>Interested in</label><div class="chips">{opts}</div></div>
    <div class="field"><label for="f-msg">Project details *</label><textarea id="f-msg" name="message" required placeholder="What do you need to secure? Number of entrances, timeline, anything else we should know."></textarea></div>
    <div class="form-actions">
      <button class="btn" type="submit">Send by email {ARROW}</button>
      <button class="btn btn-wa" type="button" data-wa>{I["wa"]} Send on WhatsApp</button>
    </div>
    <p class="form-note">Both buttons open your email app or WhatsApp with your details filled in, ready to send.</p>
  </form>
</div></section>
</main>
'''
    body += footer()
    return body

def notfound():
    body = head("Page not found | LOMEQ", "The page you were looking for could not be found.", "404.html")
    body += header("")
    body += f'''<main id="main"><section class="page-hero grid-bg" style="min-height:60vh"><div class="wrap" style="grid-template-columns:1fr">
<div><p class="eyebrow">Error 404</p><h1>Access <span class="gold">denied.</span></h1><p class="lead">Only joking: this page simply doesn't exist. Let's get you back inside.</p>
<div class="hero-ctas on-dark" style="margin-top:28px"><a class="btn btn-hazard" href="index.html">Back to home {ARROW}</a><a class="btn btn-ghost" href="contact.html">Contact us</a></div></div></div></section></main>'''
    body += footer()
    return body

pages = {"index.html": home(), "about.html": about(), "contact.html": contact(), "404.html": notfound()}
for k in SERVICES: pages[f"{k}.html"] = service_page(k)
for name, html in pages.items():
    with open(os.path.join(OUT, name), "w") as f: f.write(html)

# sitemap + robots
urls = [""] + [p[:-5] for p in pages if p not in ("index.html", "404.html")]
with open(os.path.join(OUT, "sitemap.xml"), "w") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
            "".join(f"  <url><loc>{SITE}/{u}</loc></url>\n" for u in urls) + "</urlset>\n")
with open(os.path.join(OUT, "robots.txt"), "w") as f:
    f.write(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
# vercel: clean URLs + redirects from old pages so existing links keep working
with open(os.path.join(OUT, "vercel.json"), "w") as f:
    json.dump({"cleanUrls": True, "redirects": [
        {"source": "/doorautomation", "destination": "/door-automation", "permanent": True},
        {"source": "/doorautomation.html", "destination": "/door-automation", "permanent": True},
        {"source": "/hvm", "destination": "/hvm-hydraulic", "permanent": True},
        {"source": "/hvm.html", "destination": "/hvm-hydraulic", "permanent": True},
        {"source": "/Entrance", "destination": "/entrance-control", "permanent": True},
        {"source": "/Entrance.html", "destination": "/entrance-control", "permanent": True},
        {"source": "/steel", "destination": "/steel-glass", "permanent": True},
        {"source": "/steel.html", "destination": "/steel-glass", "permanent": True},
        {"source": "/services", "destination": "/#services", "permanent": True},
        {"source": "/services.html", "destination": "/#services", "permanent": True},
        {"source": "/service-details", "destination": "/#services", "permanent": True},
        {"source": "/service-details.html", "destination": "/#services", "permanent": True},
        {"source": "/projects", "destination": "/", "permanent": True},
        {"source": "/projects.html", "destination": "/", "permanent": True},
        {"source": "/project-details.html", "destination": "/", "permanent": True},
        {"source": "/blog", "destination": "/", "permanent": True},
        {"source": "/blog.html", "destination": "/", "permanent": True},
        {"source": "/blog-details.html", "destination": "/", "permanent": True},
        {"source": "/starter-page.html", "destination": "/", "permanent": True}
    ]}, f, indent=2)
print("built", len(pages), "pages")
