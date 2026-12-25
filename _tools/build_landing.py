"""Build the search landing pages (one topic per page, English + Swahili).

Run from the repository root:  python3 _tools/build_landing.py

Each page has its own title, description, heading, photos and FAQ, so
Google can rank it for that topic. Only facts confirmed by GWAM go here.
"""
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://gwamholdingstz.com/"
MAIN_WA = "255679801826"
SHOP_WA = "255769819037"

PAGES = [
    {
        "slug": "drone-spraying-tanzania", "lang": "en", "pair": "unyunyiziaji-droni-tanzania",
        "title": "Drone Spraying Services in Tanzania | GWAM",
        "desc": "Agricultural drone spraying anywhere in Tanzania: fertilizers, insecticides and boosters, about 200 to 300 acres a day, with GWAM's trained operator.",
        "eyebrow": "Farm Services · Drone spraying",
        "h1": "Drone spraying for farms across Tanzania",
        "lead": "GWAM sprays fertilizers, insecticides and boosters by agricultural drone, with our own trained operator. We work anywhere in Tanzania.",
        "facts": ["About 200 to 300 acres a day", "Anywhere in Tanzania", "Trained GWAM operator", "Fertilizer licence"],
        "sections": [
            ("What we spray", ["Fertilizers", "Insecticides", "Boosters"]),
            ("How it works", [
                "Tell us your location, crop and farm size on WhatsApp.",
                "We confirm the price and a date. Please book at least one week ahead.",
                "Our operator comes to your farm and sprays.",
            ]),
            ("Also from GWAM Farm Services", ["Tractor services", "Rice paddy planting", "Harvesting", "Soil testing", "Grain moisture testing"]),
        ],
        "photos": [("images/rentals/drone-operator.jpg", "GWAM operator preparing a spray drone in the field", "Our operator with the spray drone"),
                   ("images/rentals/spray-drone.jpg", "Agricultural spray drone ready for take-off on a farm", "Spray drone ready for take-off")],
        "faq": [
            ("How many acres can the drone spray in a day?", "About 200 to 300 acres a day, depending on site conditions and how easy the site is to reach."),
            ("What is the smallest farm you work on?", "Our farm services are for farms of 100 acres or more. Smaller farms can still book, but the price per acre is higher."),
            ("Do I supply the fertilizer and chemicals?", "Both options are available. You can supply your own, or we can supply them. GWAM holds a fertilizer licence and our team is trained."),
            ("How far ahead should I book?", "Please book at least one week ahead, so we have time to prepare."),
            ("How much does drone spraying cost?", "The price depends on your farm size, location and what is sprayed. Send us the details on WhatsApp and we will give you a price."),
            ("Can I rent the drone?", "Yes. Our spray drone can be rented with our operator, anywhere in Tanzania."),
        ],
        "wa": MAIN_WA, "wa_msg": "Hello GWAM, I'd like a price for drone spraying.",
        "cta": "Get a drone spraying price", "more": ("./#farming", "See all GWAM farm services"),
        "service": "Agricultural drone spraying",
    },
    {
        "slug": "unyunyiziaji-droni-tanzania", "lang": "sw", "pair": "drone-spraying-tanzania",
        "title": "Huduma ya Kunyunyizia kwa Droni Tanzania | GWAM",
        "desc": "Unyunyiziaji wa mashamba kwa droni popote Tanzania: mbolea, viuatilifu na virutubisho, takriban ekari 200 hadi 300 kwa siku, na mwendeshaji wa GWAM.",
        "eyebrow": "Huduma za Kilimo · Kunyunyizia kwa droni",
        "h1": "Kunyunyizia kwa droni kwa mashamba kote Tanzania",
        "lead": "GWAM inanyunyizia mbolea, viuatilifu na virutubisho kwa droni ya kilimo, na mwendeshaji wetu aliyepata mafunzo. Tunafanya kazi popote Tanzania.",
        "facts": ["Takriban ekari 200 hadi 300 kwa siku", "Popote Tanzania", "Mwendeshaji wa GWAM", "Leseni ya mbolea"],
        "sections": [
            ("Tunachonyunyizia", ["Mbolea", "Viuatilifu", "Virutubisho"]),
            ("Jinsi tunavyofanya kazi", [
                "Tuambie mahali, zao na ukubwa wa shamba kwa WhatsApp.",
                "Tunathibitisha bei na tarehe. Tafadhali agiza angalau wiki moja kabla.",
                "Mwendeshaji wetu anakuja shambani kwako na kunyunyizia.",
            ]),
            ("Pia kutoka Huduma za Kilimo za GWAM", ["Huduma za trekta", "Kupanda mpunga", "Kuvuna", "Kupima udongo", "Kupima unyevu wa nafaka"]),
        ],
        "photos": [("images/rentals/drone-operator.jpg", "Mwendeshaji wa GWAM akiandaa droni ya kunyunyizia shambani", "Mwendeshaji wetu na droni ya kunyunyizia"),
                   ("images/rentals/spray-drone.jpg", "Droni ya kilimo ya kunyunyizia tayari kuruka shambani", "Droni ya kunyunyizia tayari kuruka")],
        "faq": [
            ("Droni inanyunyizia ekari ngapi kwa siku?", "Takriban ekari 200 hadi 300 kwa siku, kutegemea hali ya eneo na urahisi wa kulifikia."),
            ("Shamba dogo kabisa mnalolihudumia ni la ukubwa gani?", "Huduma zetu za kilimo ni kwa mashamba ya ekari 100 au zaidi. Mashamba madogo yanaweza kuagiza pia, lakini bei kwa ekari ni ya juu zaidi."),
            ("Je, mimi ndiye nalete mbolea na dawa?", "Njia zote mbili zinawezekana. Unaweza kuleta zako mwenyewe, au sisi tukakuletea. GWAM ina leseni ya mbolea na timu yetu imepata mafunzo."),
            ("Niagize mapema kiasi gani?", "Tafadhali agiza angalau wiki moja kabla, ili tupate muda wa kujiandaa."),
            ("Kunyunyizia kwa droni kunagharimu kiasi gani?", "Bei inategemea ukubwa wa shamba, mahali na kinachonyunyiziwa. Tutumie maelezo kwa WhatsApp nasi tutakupa bei."),
            ("Naweza kukodisha droni?", "Ndiyo. Droni yetu ya kunyunyizia inakodishwa pamoja na mwendeshaji wetu, popote Tanzania."),
        ],
        "wa": MAIN_WA, "wa_msg": "Habari GWAM, naomba bei ya kunyunyizia kwa droni.",
        "cta": "Pata bei ya kunyunyizia kwa droni", "more": ("sw.html#farming", "Tazama huduma zote za kilimo za GWAM"),
        "service": "Kunyunyizia mashamba kwa droni",
    },
    {
        "slug": "sewing-machines-dar-es-salaam", "lang": "en", "pair": "cherehani-dar-es-salaam",
        "title": "Sewing Machines in Dar es Salaam | GWAM Tailoring",
        "desc": "New industrial and domestic sewing machines in Dar es Salaam: JUKE, Kingafire, overlock, zigzag and treadle machines, with a 6-month warranty, spare parts and training.",
        "eyebrow": "GWAM Tailoring · Sewing machines",
        "h1": "Sewing machines in Dar es Salaam",
        "lead": "GWAM Tailoring sells new industrial and domestic sewing machines from many brands, with a 6-month warranty. We deliver in Dar es Salaam and to transport agents for the rest of Tanzania and East Africa.",
        "facts": ["New machines only", "6-month warranty", "Setup and training available", "Spare parts in stock"],
        "sections": [
            ("Machines we sell", ["JUKE 8700 and 8700D industrial machines", "JUKE 747 overlock", "JUKE 20U43 zigzag", "Kingafire 81 overlock", "Treadle machines with stand", "Any other model on request"]),
            ("Also at GWAM Tailoring", ["Sewing machine spare parts", "Golden Eagle overlock knives", "Threads, zippers, needles and buttons", "Lace and trims", "GWAM shoulder pads and tailor's chalk"]),
            ("Pay the way that suits you", ["M-Pesa, Mixx by Yas and Airtel Money", "Bank transfer", "Bank cards at our shop (swipe or tap)"]),
        ],
        "photos": [("images/sewing/juke-8700d.jpg", "JUKE 8700D industrial sewing machine", "JUKE 8700D"),
                   ("images/sewing/juke-747-overlock.jpg", "JUKE 747 overlock machine", "JUKE 747 overlock"),
                   ("images/sewing/juke-20u43-zigzag.jpg", "JUKE 20U43 zigzag sewing machine", "JUKE 20U43 zigzag"),
                   ("images/sewing/treadle-machine.jpg", "Treadle sewing machine on its stand in the GWAM Tailoring shop", "Treadle machine with stand")],
        "faq": [
            ("Is there a warranty?", "Yes. Our new sewing machines come with a 6-month warranty."),
            ("Do you sell used machines?", "No, we only sell new machines."),
            ("Can you set up the machine and train us?", "Yes. We can set up your machine and train you or your staff. This is charged to the customer."),
            ("Do you sell spare parts?", "Yes. Tell us your machine model and the part you need, and we will check for you."),
            ("Do you deliver outside Dar es Salaam?", "We deliver within Dar es Salaam. For the rest of Tanzania and East Africa, we hand your order to your transport agent in Dar es Salaam."),
            ("How much is a sewing machine?", "Prices depend on the model. Send us the model you want on WhatsApp and we will give you a price."),
        ],
        "wa": SHOP_WA, "wa_msg": "Hello GWAM Tailoring, I'd like a price for a sewing machine.",
        "cta": "Ask for a sewing machine price", "more": ("https://gwamtailoring.com/", "See all GWAM Tailoring products"),
        "service": "Sewing machine sales",
    },
    {
        "slug": "cherehani-dar-es-salaam", "lang": "sw", "pair": "sewing-machines-dar-es-salaam",
        "title": "Cherehani Dar es Salaam | GWAM Tailoring",
        "desc": "Cherehani mpya za viwandani na za nyumbani Dar es Salaam: JUKE, Kingafire, overlock, zigzag na za kukanyaga, zenye dhamana ya miezi 6, vipuri na mafunzo.",
        "eyebrow": "GWAM Tailoring · Cherehani",
        "h1": "Cherehani Dar es Salaam",
        "lead": "GWAM Tailoring inauza cherehani mpya za viwandani na za nyumbani za aina nyingi, zenye dhamana ya miezi 6. Tunaleta ndani ya Dar es Salaam na kwa mawakala wa usafirishaji kwa Tanzania nzima na Afrika Mashariki.",
        "facts": ["Cherehani mpya tu", "Dhamana ya miezi 6", "Kufunga na mafunzo", "Vipuri vinapatikana"],
        "sections": [
            ("Cherehani tunazouza", ["JUKE 8700 na 8700D za viwandani", "JUKE 747 overlock", "JUKE 20U43 zigzag", "Kingafire 81 overlock", "Cherehani za kukanyaga na meza zake", "Modeli nyingine yoyote kwa oda"]),
            ("Pia GWAM Tailoring", ["Vipuri vya cherehani", "Visu vya overlock vya Golden Eagle", "Nyuzi, zipu, sindano na vifungo", "Lesi na mapambo", "Pedi za mabega na chaki ya fundi ya GWAM"]),
            ("Lipa kwa njia inayokufaa", ["M-Pesa, Mixx by Yas na Airtel Money", "Uhamisho wa benki", "Kadi za benki dukani kwetu (telezesha au gusa)"]),
        ],
        "photos": [("images/sewing/juke-8700d.jpg", "Cherehani ya viwandani JUKE 8700D", "JUKE 8700D"),
                   ("images/sewing/juke-747-overlock.jpg", "Mashine ya overlock JUKE 747", "JUKE 747 overlock"),
                   ("images/sewing/juke-20u43-zigzag.jpg", "Cherehani ya zigzag JUKE 20U43", "JUKE 20U43 zigzag"),
                   ("images/sewing/treadle-machine.jpg", "Cherehani ya kukanyaga na meza yake dukani GWAM Tailoring", "Cherehani ya kukanyaga")],
        "faq": [
            ("Kuna dhamana?", "Ndiyo. Cherehani zetu mpya zina dhamana ya miezi 6."),
            ("Mnauza cherehani zilizotumika?", "Hapana, tunauza cherehani mpya tu."),
            ("Mnaweza kufunga cherehani na kutufundisha?", "Ndiyo. Tunaweza kukufungia cherehani na kukufundisha wewe au wafanyakazi wako. Gharama hulipwa na mteja."),
            ("Mnauza vipuri?", "Ndiyo. Tuambie modeli ya cherehani yako na kipuri unachohitaji, nasi tutakuangalizia."),
            ("Mnaleta nje ya Dar es Salaam?", "Tunaleta ndani ya Dar es Salaam. Kwa Tanzania nzima na Afrika Mashariki, tunamkabidhi wakala wako wa usafirishaji hapa Dar es Salaam oda yako."),
            ("Cherehani ni bei gani?", "Bei inategemea modeli. Tutumie modeli unayotaka kwa WhatsApp nasi tutakupa bei."),
        ],
        "wa": SHOP_WA, "wa_msg": "Habari GWAM Tailoring, naomba bei ya cherehani.",
        "cta": "Uliza bei ya cherehani", "more": ("https://gwamtailoring.com/sw.html", "Tazama bidhaa zote za GWAM Tailoring"),
        "service": "Uuzaji wa cherehani",
    },
]

UI = {
    "en": {"home": "index.html", "home_label": "GWAM home", "faq": "Questions customers ask", "call": "Call or WhatsApp",
           "other": "Kiswahili", "photos": "Photos", "hours": "Monday – Saturday, 8:00 am – 6:00 pm", "rights": "All rights reserved."},
    "sw": {"home": "sw.html", "home_label": "Mwanzo wa GWAM", "faq": "Maswali ambayo wateja huuliza", "call": "Piga simu au WhatsApp",
           "other": "English", "photos": "Picha", "hours": "Jumatatu – Jumamosi, saa 2:00 asubuhi – saa 12:00 jioni", "rights": "Haki zote zimehifadhiwa."},
}

CSS = """
:root{--brown:#5a3820;--brown-dark:#2e1a0e;--gold:#c39347;--cream:#fbf6ec;--ink:#2b1d14;--muted:#6b5a4c;--line:#e8dcc8}
*{box-sizing:border-box}body{margin:0;font-family:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;color:var(--ink);background:var(--cream);line-height:1.6}
.wrap{max-width:1000px;margin:0 auto;padding:0 16px}
header{background:var(--brown-dark);color:#fff}header .wrap{display:flex;align-items:center;justify-content:space-between;height:60px;gap:12px}
.logo{font-weight:800;font-size:1.35rem;letter-spacing:.04em;color:#fff;text-decoration:none;line-height:1.1}.logo small{display:block;font-size:.6rem;letter-spacing:.14em;text-transform:uppercase;color:var(--gold)}
.lang{color:#fff;border:1px solid rgba(255,255,255,.35);border-radius:999px;padding:6px 12px;text-decoration:none;font-weight:700;font-size:.85rem}
.hero{background:linear-gradient(135deg,var(--brown-dark),var(--brown));color:#fff;padding:48px 0 40px}
.eyebrow{color:var(--gold);font-weight:700;text-transform:uppercase;letter-spacing:.08em;font-size:.8rem}
h1{font-size:clamp(1.9rem,5vw,2.8rem);line-height:1.15;margin:6px 0 14px}.hero p{font-size:1.1rem;max-width:680px;opacity:.93;margin:0 0 22px}
.facts{list-style:none;margin:0 0 24px;padding:0;display:flex;flex-wrap:wrap;gap:8px}.facts li{border:1px solid rgba(195,147,71,.7);border-radius:999px;padding:6px 12px;font-weight:600;font-size:.9rem}
.btn{display:inline-flex;align-items:center;padding:12px 20px;border-radius:999px;font-weight:700;text-decoration:none;background:var(--gold);color:var(--brown-dark)}
.btn.alt{background:none;border:2px solid #fff;color:#fff;margin-left:8px}
main section{padding:36px 0 8px}h2{font-size:1.5rem;margin:0 0 14px}
.cols{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:14px}
.box{background:#fff;border:1px solid var(--line);border-radius:14px;padding:20px}.box h3{margin:0 0 8px;font-size:1.1rem}.box ul,.box ol{margin:0;padding-left:20px}.box li{margin:4px 0}
.photos{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:12px}.photos figure{margin:0;border-radius:14px;overflow:hidden;position:relative;background:#ddd}
.photos img{display:block;width:100%;aspect-ratio:4/3;object-fit:cover}.photos figcaption{position:absolute;left:0;right:0;bottom:0;padding:22px 10px 8px;color:#fff;font-size:.88rem;font-weight:600;background:linear-gradient(transparent,rgba(0,0,0,.65))}
details{background:#fff;border:1px solid var(--line);border-radius:12px;padding:14px 18px;margin-bottom:10px}summary{font-weight:700;cursor:pointer}details p{margin:8px 0 0;color:var(--muted)}
.cta{background:var(--brown-dark);color:#fff;border-radius:16px;padding:26px;margin:36px 0}.cta h2{color:var(--gold)}.cta p{margin:0 0 16px}.cta a.more{color:#fff}
footer{background:#1f1108;color:rgba(255,255,255,.75);padding:20px 0;font-size:.9rem}footer a{color:var(--gold)}
@media(max-width:560px){.btn.alt{margin:10px 0 0}}
"""


def esc(t):
    return html.escape(t, quote=True)


def build(p):
    ui = UI[p["lang"]]
    other = next(x for x in PAGES if x["slug"] == p["pair"])
    en = p if p["lang"] == "en" else other
    sw = other if p["lang"] == "en" else p
    url = f"{SITE}{p['slug']}.html"
    wa = f"https://wa.me/{p['wa']}?text=" + html.escape(__import__("urllib.parse").parse.quote(p["wa_msg"]))
    facts = "".join(f"<li>{esc(f)}</li>" for f in p["facts"])
    secs = "".join(
        f'<div class="box"><h3>{esc(h)}</h3><{"ol" if len(items) == 3 and items[0].endswith(".") else "ul"}>'
        + "".join(f"<li>{esc(i)}</li>" for i in items)
        + f'</{"ol" if len(items) == 3 and items[0].endswith(".") else "ul"}></div>'
        for h, items in p["sections"])
    photos = "".join(f'<figure><img src="{s}" alt="{esc(a)}" loading="lazy"><figcaption>{esc(c)}</figcaption></figure>' for s, a, c in p["photos"])
    faq = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in p["faq"])
    ld = [
        {"@context": "https://schema.org", "@type": "Service", "name": p["service"], "description": p["desc"],
         "areaServed": {"@type": "Country", "name": "Tanzania"}, "url": url,
         "provider": {"@type": "LocalBusiness", "name": "GWAM", "url": SITE, "telephone": "+" + p["wa"],
                      "address": {"@type": "PostalAddress", "addressLocality": "Dar es Salaam", "addressCountry": "TZ"}}},
        {"@context": "https://schema.org", "@type": "FAQPage",
         "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p["faq"]]},
    ]
    more_href, more_label = p["more"]
    page = f"""<!doctype html>
<html lang="{p['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(p['title'])}</title>
<meta name="description" content="{esc(p['desc'])}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="en" href="{SITE}{en['slug']}.html">
<link rel="alternate" hreflang="sw" href="{SITE}{sw['slug']}.html">
<meta property="og:type" content="website">
<meta property="og:title" content="{esc(p['title'])}">
<meta property="og:description" content="{esc(p['desc'])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}{p['photos'][0][0]}">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%232e1a0e'/%3E%3Ctext x='32' y='45' font-family='Arial,sans-serif' font-weight='800' font-size='38' fill='%23c39347' text-anchor='middle'%3EG%3C/text%3E%3C/svg%3E">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<style>{CSS}</style>
</head>
<body>
<header><div class="wrap"><a class="logo" href="{ui['home']}" aria-label="{esc(ui['home_label'])}">GWAM<small>{'Excellent quality' if p['lang'] == 'en' else 'Ubora wa hali ya juu'}</small></a><a class="lang" href="{other['slug']}.html" hreflang="{other['lang']}" lang="{other['lang']}">{ui['other']}</a></div></header>
<main>
<div class="hero"><div class="wrap">
<div class="eyebrow">{esc(p['eyebrow'])}</div>
<h1>{esc(p['h1'])}</h1>
<p>{esc(p['lead'])}</p>
<ul class="facts">{facts}</ul>
<a class="btn" href="{wa}" target="_blank" rel="noopener">{esc(p['cta'])}</a><a class="btn alt" href="{more_href}">{esc(more_label)}</a>
</div></div>
<div class="wrap">
<section><div class="cols">{secs}</div></section>
<section><h2>{ui['photos']}</h2><div class="photos">{photos}</div></section>
<section><h2>{ui['faq']}</h2>{faq}</section>
<div class="cta"><h2>{esc(p['cta'])}</h2><p>{ui['call']}: +{p['wa'][:3]} {p['wa'][3:6]} {p['wa'][6:9]} {p['wa'][9:]} · {ui['hours']}</p>
<a class="btn" href="{wa}" target="_blank" rel="noopener">WhatsApp</a> &nbsp; <a class="more" href="{more_href}">{esc(more_label)} &rarr;</a></div>
</div>
</main>
<footer><div class="wrap">&copy; GWAM, Dar es Salaam, Tanzania. {ui['rights']} · <a href="{ui['home']}">gwamholdingstz.com</a></div></footer>
</body>
</html>
"""
    (ROOT / f"{p['slug']}.html").write_text(page, encoding="utf-8")
    print("Wrote", p["slug"] + ".html")


for p in PAGES:
    build(p)
