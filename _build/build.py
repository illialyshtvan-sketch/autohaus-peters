#!/usr/bin/env python3
"""Builds the static site for Autohaus Peters.

Run from the repository root:  python3 _build/build.py
All texts live in this file. Edit, run, commit.

Before launch: set BASE to the real domain and PREVIEW = False.
For the booking form via Web3Forms: put the access key into FORM_KEY.
"""
import json, os, html
from urllib.parse import urlparse

# ---------------------------------------------------------------- settings
BASE = "https://illialyshtvan-sketch.github.io/autohaus-peters"  # no trailing slash
PREVIEW = True            # True = noindex on every page (until the own domain is live)
FORM_ENDPOINT = "https://api.web3forms.com/submit"
FORM_KEY = ""             # Web3Forms access key, tied to the workshop's e-mail. Empty = mailto fallback.

B = {  # business data; items marked TODO in the Impressum must be confirmed by the owner
    "name": "Autohaus Peters",
    "legal": "Autohaus Peters und Rohr GbR",
    "street": "Waterstroate 22", "zip": "48231", "city": "Warendorf",
    "phone": "02581 / 789 46 70", "tel": "+4925817894670",
    "mail": "info@autohauspeters.com",
    "maps": "https://www.google.com/maps/search/?api=1&query=Autohaus+Peters+und+Rohr+Waterstroate+22+48231+Warendorf",
}
HOURS = [("Montag – Freitag", "08:00 – 19:00"), ("Samstag", "08:00 – 15:00"), ("Sonntag", "geschlossen")]
TUEV = [("Montag", "09:00 Uhr"), ("Mittwoch", "09:00 Uhr"), ("Freitag", "14:30 Uhr")]
SERVICE_OPTIONS = ["Inspektion & Wartung", "Reparatur (alle Fabrikate)", "HU/AU (TÜV)", "Reifenservice & Einlagerung",
                   "Klimaservice", "Karosserie & Glas", "Hol- und Bringservice", "Neu- und Gebrauchtwagen",
                   "Hochzeitsfahrzeug", "Sonstiges"]

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE_PATH = urlparse(BASE).path.rstrip("/") + "/"
esc = html.escape


# ---------------------------------------------------------------- services (one page each)
SERVICES = [
 dict(slug="inspektion-warendorf", nav="Inspektion & Wartung", option="Inspektion & Wartung", img="mechanic",
  alt="Kfz-Mechaniker arbeitet im Motorraum eines Autos",
  title="Inspektion in Warendorf – alle Marken | Autohaus Peters",
  desc="Inspektion nach Herstellervorgaben für alle Marken, ohne Verlust der Herstellergarantie. Freie Kfz-Meisterwerkstatt in Warendorf. Jetzt Termin anfragen.",
  h1="Inspektion & Wartung in Warendorf",
  lead="Wir warten Ihr Fahrzeug nach den Vorgaben des Herstellers – vom Kleinwagen bis zum Transporter. Ihre Herstellergarantie bleibt dabei erhalten.",
  intro="Eine regelmäßige Inspektion hält Ihr Auto zuverlässig und sicher und erhält seinen Wert. Als freie Kfz-Meisterwerkstatt arbeiten wir an allen Marken nach Herstellervorgaben – Sie müssen dafür nicht in die Vertragswerkstatt.",
  items=["Inspektion nach Serviceheft und Herstellervorgaben", "Ölwechsel und Filterwechsel", "Prüfung von Bremsen, Fahrwerk, Beleuchtung und Flüssigkeiten", "Dokumentation der Arbeiten im Serviceheft"],
  boxes=[("Ohne Garantieverlust", "Wartung nach Herstellervorgaben mit passenden Teilen erhält Ihre Herstellergarantie – auch in einer freien Werkstatt."),
         ("Alle Fabrikate", "Ob VW, Opel, Ford, BMW, Mercedes oder Audi: Wir warten alle Marken und Fahrzeugtypen.")],
  faq=[("Verliere ich die Herstellergarantie, wenn ich nicht in der Vertragswerkstatt warten lasse?",
        "Nein. Nach EU-Recht bleibt die Garantie erhalten, wenn die Wartung nach Herstellervorgaben und mit geeigneten Teilen durchgeführt wird. Genau so arbeiten wir."),
       ("Wann ist die nächste Inspektion fällig?",
        "Das legt der Hersteller fest, meist nach Zeit oder Kilometern. Ihre Serviceanzeige im Cockpit oder das Serviceheft zeigt den Termin an. Im Zweifel schauen wir für Sie nach."),
       ("Kann ich mein Auto abholen lassen?",
        "Ja. Auf Wunsch holen wir Ihr Auto ab und bringen es nach der Inspektion zurück. Sprechen Sie uns einfach bei der Terminanfrage darauf an.")]),
 dict(slug="tuev-warendorf", nav="HU/AU (TÜV)", option="HU/AU (TÜV)", img="brakes",
  alt="Bremsscheibe und Bremssattel an einem aufgebockten Auto",
  title="TÜV in Warendorf: HU/AU direkt im Haus | Autohaus Peters",
  desc="HU und AU direkt in unserer Werkstatt in Warendorf: dreimal pro Woche, Mo und Mi 9 Uhr, Fr 14:30 Uhr. Mängel beheben wir gleich vor Ort. Termin anfragen.",
  h1="HU/AU (TÜV) in Warendorf – direkt in unserer Werkstatt",
  lead="Haupt- und Abgasuntersuchung ohne Umweg zur Prüfstelle: Die Prüfung findet dreimal pro Woche direkt bei uns im Haus statt.",
  intro="Sie bringen Ihr Auto zu uns, die Hauptuntersuchung (HU) und die Abgasuntersuchung (AU) finden direkt in unserer Werkstatt statt. Werden Mängel festgestellt, können wir sie gleich bei uns beheben – ohne zweiten Weg.",
  items=["Hauptuntersuchung (HU) und Abgasuntersuchung (AU) im Haus", "Behebung festgestellter Mängel direkt in unserer Werkstatt", "Für Pkw und Transporter aller Marken"],
  boxes=[("Bitte mitbringen", "Die Zulassungsbescheinigung Teil I (Fahrzeugschein) und, falls vorhanden, den letzten HU-Bericht.")],
  tuev=True,
  faq=[("Wie oft muss mein Auto zur HU?",
        "Ein neuer Pkw muss nach 36 Monaten zur ersten Hauptuntersuchung, danach alle 24 Monate. Den Termin sehen Sie auf der Prüfplakette am hinteren Kennzeichen."),
       ("Muss ich vorher einen Termin vereinbaren?",
        "Am besten ja. Die Prüfung findet montags und mittwochs um 9:00 Uhr und freitags um 14:30 Uhr statt. Fragen Sie einfach online oder telefonisch an."),
       ("Was passiert, wenn Mängel gefunden werden?",
        "Bei erheblichen Mängeln gibt es keine neue Plakette, bis sie behoben sind. Die Nachprüfung muss innerhalb eines Monats erfolgen. Die Reparatur übernehmen wir direkt bei uns.")]),
 dict(slug="autoreparatur-warendorf", nav="Reparatur", option="Reparatur (alle Fabrikate)", img="mechanic",
  alt="Kfz-Mechaniker bei der Fehlersuche am Motor",
  title="Autoreparatur in Warendorf – alle Marken | Autohaus Peters",
  desc="Reparatur aller Fabrikate in Warendorf: Fehlerdiagnose, Motor, Bremsen, Fahrwerk und Elektrik. Freie Kfz-Meisterwerkstatt Autohaus Peters. Jetzt anfragen.",
  h1="Autoreparatur in Warendorf – alle Marken",
  lead="Ob Warnleuchte, Geräusch oder Defekt: Wir finden die Ursache und reparieren herstellerspezifisch – vom Kleinwagen bis zum Transporter.",
  intro="Als freie Kfz-Meisterwerkstatt reparieren wir Fahrzeuge aller Marken nach Herstellervorgaben. Konkrete Kosten nennen wir Ihnen, nachdem wir Ihr Fahrzeug geprüft haben.",
  items=["Fehlerdiagnose, zum Beispiel bei leuchtender Motorkontrollleuchte", "Reparaturen an Motor und Abgasanlage", "Bremsen, Fahrwerk und Lenkung", "Elektrik und Beleuchtung"],
  boxes=[("Kosten nach Prüfung", "Jeder Schaden ist anders. Nach der Prüfung Ihres Fahrzeugs nennen wir Ihnen die konkreten Kosten."),
         ("Hol- und Bringservice", "Ihr Auto fährt nicht mehr gut? Auf Wunsch holen wir es ab und bringen es repariert zurück.")],
  faq=[("Die Motorkontrollleuchte leuchtet – kann ich noch fahren?",
        "Leuchtet sie gelb, sollten Sie bald in die Werkstatt kommen. Blinkt sie oder leuchtet sie rot, halten Sie an und rufen Sie uns an."),
       ("Reparieren Sie wirklich alle Marken?",
        "Ja. Wir arbeiten an Fahrzeugen aller Marken und Typen, vom Kleinwagen bis zum Transporter."),
       ("Was kostet die Reparatur?",
        "Das hängt von Fahrzeug und Schaden ab. Nach der Prüfung Ihres Fahrzeugs nennen wir Ihnen die konkreten Kosten.")]),
 dict(slug="reifenwechsel-warendorf", nav="Reifenservice", option="Reifenservice & Einlagerung", img=None, icon="tyre",
  title="Reifenwechsel Warendorf & Einlagerung | Autohaus Peters",
  desc="Reifenwechsel, Wuchten und sichere Einlagerung Ihrer Räder in Warendorf. Kfz-Meisterwerkstatt Autohaus Peters. Termin für den Räderwechsel anfragen.",
  h1="Reifenwechsel & Einlagerung in Warendorf",
  lead="Wechsel, Wuchten und sichere Einlagerung Ihrer Räder – damit Sie zu jeder Jahreszeit mit den richtigen Reifen unterwegs sind.",
  intro="Zweimal im Jahr steht der Räderwechsel an. Wir wechseln Ihre Räder, wuchten sie aus und lagern die gerade nicht benötigten Räder auf Wunsch sicher bei uns ein.",
  items=["Räderwechsel Sommer / Winter", "Auswuchten der Räder", "Sichere Einlagerung Ihrer Räder", "Sichtprüfung von Profil und Zustand"],
  boxes=[("Rechtzeitig planen", "Vor dem ersten Frost und im Frühjahr sind Termine schnell vergeben. Fragen Sie frühzeitig an.")],
  faq=[("Wann sollte ich auf Winterreifen wechseln?",
        "Als Faustregel gilt „von O bis O“: von Oktober bis Ostern. In Deutschland gilt eine situative Winterreifenpflicht – bei Glätte, Schnee oder Eis sind Winter- oder Ganzjahresreifen mit Alpine-Symbol Pflicht."),
       ("Wie viel Profil brauchen meine Reifen?",
        "Gesetzlich vorgeschrieben sind mindestens 1,6 mm. Für Winterreifen empfehlen Fachleute deutlich mehr, etwa 4 mm."),
       ("Können Sie meine Räder einlagern?",
        "Ja, wir lagern Ihre Räder sicher bei uns ein. Beim nächsten Wechsel sind sie direkt da.")]),
 dict(slug="klimaservice-warendorf", nav="Klimaservice", option="Klimaservice", img=None, icon="snow",
  title="Klimaservice in Warendorf | Autohaus Peters",
  desc="Klimaanlagen-Service in Warendorf: Prüfung, Desinfektion und Befüllung für alle Marken. Kfz-Meisterwerkstatt Autohaus Peters. Termin anfragen.",
  h1="Klimaservice in Warendorf",
  lead="Prüfung, Desinfektion und Befüllung Ihrer Klimaanlage – für volle Kühlleistung und frische Luft im Auto.",
  intro="Eine Klimaanlage verliert mit der Zeit Kältemittel, und im System können sich Keime ansammeln. Wir prüfen Ihre Anlage, desinfizieren sie und füllen sie wieder auf.",
  items=["Prüfung der Klimaanlage", "Desinfektion des Systems", "Befüllung mit Kältemittel"],
  boxes=[("Typische Anzeichen", "Die Anlage kühlt nicht mehr richtig, die Scheiben beschlagen schneller oder es riecht unangenehm aus der Lüftung.")],
  faq=[("Wie oft braucht die Klimaanlage einen Service?",
        "Regelmäßig – spätestens, wenn die Kühlleistung nachlässt oder es aus der Lüftung unangenehm riecht."),
       ("Warum riecht meine Klimaanlage?",
        "Häufig sind Keime und Feuchtigkeit im System die Ursache. Eine Desinfektion schafft hier Abhilfe."),
       ("Machen Sie den Klimaservice für alle Marken?",
        "Ja, wir arbeiten an Fahrzeugen aller Marken.")]),
 dict(slug="karosserie-warendorf", nav="Karosserie & Glas", option="Karosserie & Glas", img="detailing",
  alt="Mitarbeiter poliert die Motorhaube eines dunklen Autos",
  title="Karosserie & Glas in Warendorf | Autohaus Peters",
  desc="Karosserie-Instandsetzung und Glasreparatur in Warendorf: von Kratzern bis Unfallschaden, Steinschlag in der Frontscheibe. Jetzt anfragen.",
  h1="Karosserie & Glasreparatur in Warendorf",
  lead="Von Kratzern bis zum Unfallschaden: Wir setzen die Karosserie Ihres Fahrzeugs instand und reparieren Glasschäden.",
  intro="Ein Kratzer beim Parken, eine Delle oder ein Unfallschaden: Wir setzen die Karosserie Ihres Autos wieder instand. Auch bei Schäden an der Verglasung, etwa einem Steinschlag in der Frontscheibe, sind Sie bei uns richtig.",
  items=["Kratzer und Dellen", "Instandsetzung nach Unfallschäden", "Glasreparatur, zum Beispiel nach Steinschlag"],
  boxes=[("Steinschlag nicht aufschieben", "Ein kleiner Steinschlag kann sich zu einem Riss ausbreiten. Dann ist oft ein Scheibentausch nötig statt einer Reparatur.")],
  faq=[("Muss ich einen Steinschlag sofort reparieren lassen?",
        "Je früher, desto besser. Ein kleiner Steinschlag lässt sich oft noch reparieren. Breitet er sich zu einem Riss aus, muss die Scheibe meist getauscht werden."),
       ("Was kostet die Reparatur eines Karosserieschadens?",
        "Das hängt vom Schaden ab. Nach der Prüfung Ihres Fahrzeugs nennen wir Ihnen die konkreten Kosten."),
       ("Kann ich mit einem Unfallschaden noch fahren?",
        "Wenn Beleuchtung, Bremsen oder Lenkung betroffen sind, nicht. Rufen Sie uns im Zweifel an, wir beraten Sie.")]),
 dict(slug="hol-und-bringservice", nav="Hol- & Bringservice", option="Hol- und Bringservice", img=None, icon="car",
  title="Hol- und Bringservice Warendorf | Autohaus Peters",
  desc="Keine Zeit für die Werkstatt? Wir holen Ihr Auto in Warendorf und Umgebung ab und bringen es nach Inspektion oder Reparatur zurück. Jetzt anfragen.",
  h1="Hol- und Bringservice: Wir holen Ihr Auto ab",
  lead="Sie haben keine Zeit für den Weg zur Werkstatt? Wir holen Ihr Auto ab und bringen es nach getaner Arbeit zurück. Sie verlieren keine Zeit.",
  intro="Ob Inspektion, Reparatur oder HU/AU: Auf Wunsch übernehmen wir den Weg zur Werkstatt für Sie. Abholzeit und Ort stimmen wir direkt mit Ihnen ab.",
  steps=[("Termin anfragen", "Online oder telefonisch – sagen Sie uns, was gemacht werden soll und wo wir das Auto abholen."),
         ("Wir holen ab", "Zur vereinbarten Zeit holen wir Ihr Auto ab und bringen es in unsere Werkstatt."),
         ("Wir bringen zurück", "Nach getaner Arbeit bringen wir Ihr Auto zurück.")],
  items=None, boxes=[("Für alle Leistungen", "Den Hol- und Bringservice können Sie mit jeder unserer Leistungen kombinieren.")],
  faq=[("Für welche Leistungen gibt es den Hol- und Bringservice?",
        "Für alle: Inspektion, Reparatur, HU/AU, Reifenwechsel und mehr."),
       ("Wie vereinbare ich die Abholung?",
        "Fragen Sie über das Formular oder telefonisch an. Abholzeit und Ort stimmen wir dann direkt mit Ihnen ab.")]),
 dict(slug="hochzeitsauto-warendorf", nav="Hochzeitsauto", option="Hochzeitsfahrzeug", img=None, icon="heart",
  title="Hochzeitsauto in Warendorf: Buick LeSabre | Autohaus Peters",
  desc="Ein amerikanischer Klassiker für Ihren großen Tag: Buick LeSabre als Hochzeitsauto in Warendorf – auch für Jubiläum oder Abiball. Jetzt anfragen.",
  h1="Hochzeitsauto in Warendorf: Buick LeSabre",
  lead="Ein amerikanischer Klassiker für Ihren großen Tag – für Hochzeit, Jubiläum, Abiball oder einfach so.",
  intro="Wenn Sie für einen besonderen Anlass ein besonderes Auto suchen: Unser Buick LeSabre ist ein echter Klassiker. Fragen Sie Ihren Wunschtermin unverbindlich an.",
  items=["Hochzeit", "Jubiläum", "Abiball", "oder einfach so"],
  boxes=[("Unverbindlich anfragen", "Nennen Sie uns Datum und Anlass. Wir melden uns mit allen Details zurück.")],
  faq=[("Wie früh sollte ich das Hochzeitsauto anfragen?",
        "So früh wie möglich – besonders für Termine in der Hochzeitssaison im Sommer."),
       ("Wie frage ich an?",
        "Über das Formular auf dieser Seite oder telefonisch. Nennen Sie uns Datum und Anlass.")]),
]

ICONS = {
 "tyre": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="3.5"/><path d="M12 3v5.5M12 15.5V21M3 12h5.5M15.5 12H21"/>',
 "snow": '<path d="M12 2v20M4 7l16 10M20 7L4 17M9 3.5l3 2.5 3-2.5M9 20.5l3-2.5 3 2.5"/>',
 "car": '<path d="M3 13l2-6h14l2 6v5h-3m-12 0H3v-5m0 0h18M7 18a2 2 0 104 0 2 2 0 00-4 0zm6 0a2 2 0 104 0 2 2 0 00-4 0"/>',
 "heart": '<path d="M12 20s-7-4.5-9-9a4.8 4.8 0 019-2.6A4.8 4.8 0 0121 11c-2 4.5-9 9-9 9z"/>',
}
def icon(name, size=20):
    return f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="#ff4d5e" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>'

IMG_SIZE = {"hero": (1600, 1067), "mechanic": (820, 1230), "brakes": (820, 1025), "detailing": (820, 1025), "lounge": (1400, 788)}
def img(r, name, alt, cls="", lazy=True, extra=""):
    w, h = IMG_SIZE[name]
    return (f'<img src="{r}img/{name}.webp" width="{w}" height="{h}" alt="{esc(alt)}"'
            + (' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"') + (f' class="{cls}"' if cls else "") + extra + ">")


# ---------------------------------------------------------------- shared parts
def business_schema():
    return {
        "@type": "AutoRepair", "@id": BASE + "/#business",
        "name": B["name"], "legalName": B["legal"], "url": BASE + "/",
        "telephone": B["tel"], "email": B["mail"], "image": BASE + "/img/og.jpg",
        "address": {"@type": "PostalAddress", "streetAddress": B["street"], "postalCode": B["zip"], "addressLocality": B["city"], "addressRegion": "Nordrhein-Westfalen", "addressCountry": "DE"},
        "openingHoursSpecification": [
            {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "08:00", "closes": "19:00"},
            {"@type": "OpeningHoursSpecification", "dayOfWeek": "Saturday", "opens": "08:00", "closes": "15:00"}],
        "areaServed": {"@type": "City", "name": "Warendorf"},
        "hasMap": B["maps"],
    }

def faq_schema(faq):
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}

def crumbs_schema(items):
    return {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(items)]}


def header(r, current):
    svc_links = "".join(f'<a href="{r}{s["slug"]}/"{" aria-current=page" if current == s["slug"] else ""}>{esc(s["nav"])}</a>' for s in SERVICES)
    msvc = "".join(f'<a href="{r}{s["slug"]}/">{esc(s["nav"])}</a>' for s in SERVICES)
    cur = lambda k: ' aria-current="page"' if current == k else ""
    return f'''<a class="skip" href="#inhalt">Zum Inhalt springen</a>
<header class="hdr"><div class="wrap">
  <a class="logo" href="{r or './'}" aria-label="Autohaus Peters, Startseite"><i></i>PETERS<small>AUTOHAUS</small></a>
  <nav class="nav" aria-label="Hauptmenü">
    <details class="dd"><summary>Leistungen</summary><div class="menu">{svc_links}</div></details>
    <a href="{r}#werkstatt">Werkstatt</a>
    <a href="{r}kontakt/"{cur("kontakt")}>Kontakt</a>
    <a class="tel" href="tel:{B["tel"]}">{B["phone"]}</a>
    <a class="btn" href="{r}#termin">Termin anfragen</a>
  </nav>
  <details class="mnav"><summary>Menü</summary><div class="panel">
    <a href="{r or './'}">Startseite</a><b>Leistungen</b>{msvc}<b>Mehr</b><a href="{r}#werkstatt">Werkstatt</a><a href="{r}kontakt/">Kontakt &amp; Anfahrt</a><a href="{r}#termin">Termin anfragen</a><a href="tel:{B["tel"]}">Anrufen: {B["phone"]}</a>
  </div></details>
</div></header>'''


def footer(r):
    svc = "".join(f'<li><a href="{r}{s["slug"]}/">{esc(s["nav"])}</a></li>' for s in SERVICES)
    hours = "".join(f"<li>{d}: {t}</li>" for d, t in HOURS)
    return f'''<footer class="foot"><div class="wrap">
  <div class="cols4">
    <div><h3>Autohaus Peters</h3><ul><li>Freie Kfz-Meisterwerkstatt &amp; Autohaus</li><li>{B["street"]}, {B["zip"]} {B["city"]}</li><li><a href="tel:{B["tel"]}">{B["phone"]}</a></li><li><a href="mailto:{B["mail"]}">{B["mail"]}</a></li></ul></div>
    <div><h3>Leistungen</h3><ul>{svc}</ul></div>
    <div><h3>Öffnungszeiten</h3><ul>{hours}</ul></div>
    <div><h3>Service</h3><ul><li><a href="{r}#termin">Termin anfragen</a></li><li><a href="{r}kontakt/">Kontakt &amp; Anfahrt</a></li><li><a href="{r}impressum/">Impressum</a></li><li><a href="{r}datenschutz/">Datenschutz</a></li></ul></div>
  </div>
  <div class="base"><span>© 2026 {B["name"]}, {B["city"]}</span><span>Diese Website verwendet keine Cookies.</span></div>
</div></footer>
<nav class="mbar" aria-label="Schnellkontakt"><a href="tel:{B["tel"]}">Anrufen</a><a href="{B["maps"]}" target="_blank" rel="noopener">Route</a><a class="main" href="{r}#termin">Termin anfragen</a></nav>'''


def booking(r, preselect=None, heading="Termin anfragen", lead=None, eyebrow="Termin"):
    lead = lead or "Schicken Sie uns Ihre Anfrage – wir melden uns zur Bestätigung telefonisch bei Ihnen. Lieber direkt sprechen? Rufen Sie uns an."
    opts = "".join(f'<option{" selected" if o == preselect else ""}>{esc(o)}</option>' for o in SERVICE_OPTIONS)
    hours = " · ".join(f"{d} {t}" for d, t in HOURS[:2]).replace("Montag – Freitag", "Mo–Fr").replace("Samstag", "Sa")
    tuev = " · ".join(f"{d[:2]} {t.replace(' Uhr','')}" for d, t in TUEV)
    ep = f' data-endpoint="{FORM_ENDPOINT}" data-key="{FORM_KEY}"' if FORM_KEY else ""
    return f'''<section class="sec book alt" id="termin"><div class="wrap grid">
  <div>
    <p class="eyebrow">{eyebrow}</p>
    <h2>{heading}</h2>
    <p class="lead">{lead}</p>
    <div class="contacts">
      <div><span>Telefon</span><b><a href="tel:{B["tel"]}">{B["phone"]}</a></b></div>
      <div><span>E-Mail</span><b><a href="mailto:{B["mail"]}">{B["mail"]}</a></b></div>
      <div><span>Adresse</span><b><a href="{B["maps"]}" target="_blank" rel="noopener">{B["street"]}, {B["zip"]} {B["city"]}</a></b></div>
      <div><span>Öffnungszeiten</span><b>{hours} · So geschlossen</b></div>
      <div><span>HU/AU im Haus</span><b>{tuev} Uhr</b></div>
    </div>
  </div>
  <form class="form" id="bform" novalidate data-mail="{B["mail"]}" data-tel="{B["tel"]}" data-tel-label="{B["phone"]}"{ep}>
    <div class="two">
      <label>Name<input name="name" autocomplete="name" maxlength="60" required></label>
      <label>Telefon<input name="phone" type="tel" autocomplete="tel" inputmode="tel" placeholder="z. B. 0170 …" maxlength="24" required></label>
    </div>
    <div class="two">
      <label>Fahrzeug<input name="car" placeholder="z. B. VW Golf, 2018" maxlength="60" required></label>
      <label>Leistung<select name="service">{opts}</select></label>
    </div>
    <div class="two">
      <label>Wunschtermin <small>(optional)</small><input name="date" type="date"></label>
      <label>Uhrzeit <small>(optional)</small><select name="time"></select></label>
    </div>
    <label>Anmerkung <small>(optional)</small><textarea name="note" maxlength="600" placeholder="Was ist zu tun? Hol- und Bringservice gewünscht?"></textarea></label>
    <input class="hp" type="text" name="botcheck" tabindex="-1" autocomplete="off" aria-hidden="true">
    <label class="check"><input type="checkbox" name="consent" required><span>Ich bin einverstanden, dass meine Angaben zur Bearbeitung der Anfrage verwendet werden. Mehr in der <a href="{r}datenschutz/">Datenschutzerklärung</a>.</span></label>
    <div class="err" id="ferr" role="alert"></div>
    <button class="btn" type="submit">Anfrage senden</button>
    <div class="ok" id="fok" role="status"></div>
  </form>
</div></section>'''


def faq_block(faq, title="Häufige Fragen"):
    items = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in faq)
    return f'<section class="sec"><div class="wrap"><p class="eyebrow">FAQ</p><h2>{title}</h2><div class="faq">{items}</div></div></section>'


def page(slug, title, desc, body, schema=None, r=None, og_type="website", noindex=False):
    if r is None:
        r = "../" if slug else ""
    url = BASE + "/" + (slug + "/" if slug else "")
    graph = [business_schema()] + (schema or [])
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, separators=(",", ":"))
    robots = "noindex, nofollow" if (PREVIEW or noindex) else "index, follow"
    return f'''<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#0b0b0d">
<link rel="icon" href="{r}favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{r}apple-touch-icon.png">
<meta property="og:type" content="{og_type}">
<meta property="og:locale" content="de_DE">
<meta property="og:site_name" content="{B["name"]} Warendorf">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}/img/og.jpg">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="{r}assets/fonts/unbounded-latin-600-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{r}assets/fonts/manrope-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{r}assets/css/site.css">
<script type="application/ld+json">{ld}</script>
</head>
<body>
{header(r, slug)}
<main id="inhalt">
{body}
</main>
{footer(r)}
<script src="{r}assets/js/site.js" defer></script>
</body>
</html>
'''


# ---------------------------------------------------------------- home
def home():
    r = ""
    tiles = [
        ("inspektion-warendorf", "mechanic", "Kfz-Mechaniker arbeitet im Motorraum", "Inspektion &amp; Reparatur", "Wartung und Reparatur aller Fabrikate, vom Kleinwagen bis zum Transporter.", "alle Fabrikate"),
        ("tuev-warendorf", "brakes", "Bremsscheibe und Bremssattel", "HU/AU (TÜV)", "Haupt- und Abgasuntersuchung direkt bei uns im Haus, dreimal pro Woche.", "Mo · Mi · Fr"),
        ("karosserie-warendorf", "detailing", "Karosserie eines dunklen Autos wird poliert", "Karosserie &amp; Glas", "Von Kratzern bis Unfallschaden: Instandsetzung der Karosserie und Glasreparatur.", "Karosserie · Glas"),
    ]
    tiles_html = "".join(f'<a class="tile" href="{s}/">{img(r, im, alt)}<div class="in"><h3>{h}</h3><p>{p}</p><span class="pr">{tag} →</span></div></a>' for s, im, alt, h, p, tag in tiles)
    tiles_html += (f'<a class="tile plain" href="hol-und-bringservice/"><span class="ico">{icon("car")}</span><div class="in"><h3>Hol- &amp; Bringservice</h3>'
                   '<p>Wir holen Ihr Auto ab und bringen es zurück. Sie verlieren keine Zeit.</p><span class="pr">auf Wunsch →</span></div></a>')
    rows = [
        ("autoreparatur-warendorf/", "Reparatur aller Fabrikate", "herstellerspezifisch, vom Kleinwagen bis zum Transporter", "alle Marken"),
        ("tuev-warendorf/", "Haupt- und Abgasuntersuchung (HU/AU)", "direkt bei uns im Haus", "Mo · Mi · Fr"),
        ("inspektion-warendorf/", "Inspektion &amp; Kundendienst", "Wartung nach Herstellervorgaben, ohne Garantieverlust", "auf Anfrage"),
        ("reifenwechsel-warendorf/", "Reifenservice &amp; Einlagerung", "Wechsel, Wuchten und sichere Einlagerung Ihrer Räder", "saisonal"),
        ("klimaservice-warendorf/", "Klimaanlagen-Service", "Prüfung, Desinfektion und Befüllung", "auf Anfrage"),
        ("karosserie-warendorf/", "Karosserie &amp; Glasreparatur", "von Kratzern bis Unfallschaden", "auf Anfrage"),
        ("#termin", "Neu- und Gebrauchtwagen", "Beratung und Verkauf zu fairen Konditionen", "vor Ort"),
        ("hol-und-bringservice/", "Hol- und Bringservice", "wir holen Ihr Auto ab und bringen es zurück", "auf Wunsch"),
        ("hochzeitsauto-warendorf/", "Hochzeitsfahrzeug Buick LeSabre", "Klassiker für Hochzeit, Jubiläum, Abiball oder einfach so", "auf Anfrage"),
    ]
    rows_html = "".join(f'<a class="prow" href="{h}"><div><b>{t}</b><span>{s}</span></div><em>{e}</em></a>' for h, t, s, e in rows)
    faq = [
        ("Reparieren Sie alle Automarken?", "Ja. Als freie Kfz-Meisterwerkstatt arbeiten wir an Fahrzeugen aller Marken und Typen, vom Kleinwagen bis zum Transporter."),
        ("Verliere ich die Herstellergarantie, wenn ich nicht in der Vertragswerkstatt warten lasse?", "Nein. Wartung nach Herstellervorgaben mit geeigneten Teilen erhält Ihre Garantie – auch bei uns als freier Werkstatt."),
        ("Wann ist die HU/AU bei Ihnen möglich?", "Die Haupt- und Abgasuntersuchung findet direkt bei uns statt: montags und mittwochs um 9:00 Uhr, freitags um 14:30 Uhr. Am besten fragen Sie vorab einen Termin an."),
        ("Bieten Sie einen Hol- und Bringservice an?", "Ja. Auf Wunsch holen wir Ihr Auto ab und bringen es nach getaner Arbeit zurück."),
        ("Wann haben Sie geöffnet?", "Montag bis Freitag von 8:00 bis 19:00 Uhr und samstags von 8:00 bis 15:00 Uhr. Sonntags ist geschlossen."),
    ]
    body = f'''<section class="hero">
  {img(r, "hero", "Sportwagen mit Scheinwerfern im Dunkeln vor rotem Licht", lazy=False)}
  <div class="wrap">
    <p class="eyebrow">Ihr Auto. Unsere Leidenschaft.</p>
    <h1>Kfz-Meisterwerkstatt in Warendorf</h1>
    <p class="lead">Freie Werkstatt und Autohaus an der Waterstroate: Reparatur aller Fabrikate, HU/AU direkt im Haus sowie Neu- und Gebrauchtwagen. Auf Wunsch holen und bringen wir Ihr Auto.</p>
    <div class="cta"><a class="btn" href="#termin">Termin anfragen</a><a class="btn line" href="tel:{B["tel"]}">Anrufen: {B["phone"]}</a></div>
    <div class="facts">
      <div><b>Alle</b><span>Marken und Fabrikate</span></div>
      <div><b>HU/AU</b><span>direkt im Haus</span></div>
      <div><b>3×</b><span>TÜV pro Woche (Mo · Mi · Fr)</span></div>
      <div><b>08–19</b><span>Mo–Fr, Sa 08–15 Uhr</span></div>
    </div>
  </div>
</section>

<section class="sec" id="leistungen"><div class="wrap">
  <p class="eyebrow">Leistungen</p>
  <h2>Alles rund ums Auto an einem Ort</h2>
  <p class="lead">Wir arbeiten herstellerspezifisch und nach Vorgaben und kümmern uns um Ihr Fahrzeug, damit Sie sicher unterwegs sind.</p>
  <div class="svc-grid">{tiles_html}</div>
</div></section>

<section class="sec alt" id="werkstatt"><div class="wrap split">
  <div class="ph">{img(r, "lounge", "Symbolbild: Kundenbereich mit Blick in die Werkstatt")}</div>
  <div>
    <p class="eyebrow">Willkommen bei Peters</p>
    <h2>Zuverlässigkeit und Sicherheit für Ihr Fahrzeug</h2>
    <p class="lead">Als freie Kfz-Meisterwerkstatt und Autohaus führen wir Arbeiten an allen Fahrzeugtypen qualitätsgerecht und herstellerspezifisch durch.</p>
    <ul class="ticks">
      <li>Reparatur und Wartung aller Marken nach Herstellervorgaben</li>
      <li>Haupt- und Abgasuntersuchung direkt bei uns</li>
      <li>Neu- und Gebrauchtwagen zu fairen Konditionen</li>
      <li>Hol- und Bringservice: Sie verlieren keine Zeit</li>
    </ul>
  </div>
</div></section>

<section class="sec" id="angebot"><div class="wrap">
  <p class="eyebrow">Angebot</p>
  <h2>Alle Leistungen im Überblick</h2>
  <p class="lead">Konkrete Kosten nennen wir Ihnen nach Prüfung Ihres Fahrzeugs.</p>
  <div class="ptable">{rows_html}</div>
</div></section>

<section class="sec alt" id="ablauf"><div class="wrap">
  <p class="eyebrow">So läuft's ab</p>
  <h2>In drei Schritten zum fertigen Auto</h2>
  <div class="steps">
    <div class="step"><h3>Termin anfragen</h3><p>Online in einer Minute oder telefonisch unter {B["phone"]}. Wir bestätigen den Termin telefonisch.</p></div>
    <div class="step"><h3>Prüfung &amp; Kosten</h3><p>Wir prüfen Ihr Fahrzeug und nennen Ihnen die konkreten Kosten.</p></div>
    <div class="step"><h3>Auto abholen</h3><p>Sie holen Ihr Auto ab – oder wir bringen es Ihnen mit unserem Hol- und Bringservice zurück.</p></div>
  </div>
</div></section>

<section class="sec"><div class="wrap">
  <div class="band">
    <div><h2>Was unsere Kunden sagen</h2><p>Lesen Sie die Bewertungen unserer Kunden auf Google – und teilen Sie nach Ihrem Besuch gern Ihre eigene Erfahrung.</p></div>
    <a class="btn line" href="{B["maps"]}" target="_blank" rel="noopener">Bewertungen auf Google</a>
  </div>
</div></section>

{faq_block(faq)}

{booking(r, lead="Ihre Anfrage geht direkt an unsere Werkstatt, das Team bestätigt den Termin telefonisch. Lieber direkt sprechen? Rufen Sie uns an.", heading="Termin in einer Minute")}'''
    return page("", "Kfz-Werkstatt Warendorf – Autohaus Peters | TÜV im Haus",
                "Freie Kfz-Meisterwerkstatt in Warendorf: Reparatur aller Marken, Inspektion, HU/AU im Haus (Mo, Mi, Fr), Hol- und Bringservice. Termin online anfragen.",
                body, [faq_schema(faq)], r=r)


# ---------------------------------------------------------------- service page
def service(s):
    r = "../"
    url = f'{BASE}/{s["slug"]}/'
    pic = (f'<div class="ph">{img(r, s["img"], s["alt"], lazy=False)}</div>' if s.get("img")
           else f'<div class="ph plain">{icon(s["icon"], 96)}</div>')
    parts = []
    if s.get("items"):
        lis = "".join(f"<li>{esc(i)}</li>" for i in s["items"])
        parts.append(f'<div class="box"><h3>Das gehört dazu</h3><ul class="ticks">{lis}</ul></div>')
    for h, p in s.get("boxes", []):
        parts.append(f'<div class="box{" hl" if not parts else ""}"><h3>{esc(h)}</h3><p>{esc(p)}</p></div>')
    if s.get("tuev"):
        t = "".join(f"<li><span>{d}</span><b>{tt}</b></li>" for d, tt in TUEV)
        parts.insert(0, f'<div class="box hl"><h3>Prüftermine bei uns</h3><p>Die HU/AU findet direkt in unserer Werkstatt statt:</p><ul class="times">{t}</ul></div>')
    steps = ""
    if s.get("steps"):
        steps = '<div class="steps">' + "".join(f'<div class="step"><h3>{esc(a)}</h3><p>{esc(b)}</p></div>' for a, b in s["steps"]) + "</div>"
    others = "".join(f'<a href="../{o["slug"]}/">{esc(o["nav"])}</a>' for o in SERVICES if o["slug"] != s["slug"])
    body = f'''<div class="wrap crumbs"><a href="../">Startseite</a><span>/</span>{esc(s["nav"])}</div>
<section class="phead"><div class="wrap grid">
  <div>
    <p class="eyebrow">Autohaus Peters · Warendorf</p>
    <h1>{esc(s["h1"])}</h1>
    <p class="lead">{esc(s["lead"])}</p>
    <div class="cta"><a class="btn" href="#termin">Termin anfragen</a><a class="btn line" href="tel:{B["tel"]}">Anrufen: {B["phone"]}</a></div>
  </div>
  {pic}
</div></section>
<section class="sec alt"><div class="wrap">
  <p class="lead" style="margin-top:0;color:var(--ink);font-size:18px">{esc(s["intro"])}</p>
  {steps}
  <div class="cols">{"".join(parts)}</div>
</div></section>
{faq_block(s["faq"])}
{booking(r, preselect=s["option"])}
<section class="sec" style="padding-top:0"><div class="wrap"><p class="eyebrow" style="margin-top:56px">Weitere Leistungen</p><div class="more">{others}</div></div></section>'''
    schema = [
        {"@type": "Service", "name": s["h1"], "serviceType": s["nav"], "url": url, "provider": {"@id": BASE + "/#business"}, "areaServed": {"@type": "City", "name": "Warendorf"}, "description": s["lead"]},
        crumbs_schema([("Startseite", BASE + "/"), (s["nav"], url)]),
        faq_schema(s["faq"]),
    ]
    return page(s["slug"], s["title"], s["desc"], body, schema)


# ---------------------------------------------------------------- contact
def kontakt():
    r = "../"
    hours = "".join(f"<li><span>{d}</span><b>{t}</b></li>" for d, t in HOURS)
    tuev = "".join(f"<li><span>{d}</span><b>{t}</b></li>" for d, t in TUEV)
    body = f'''<div class="wrap crumbs"><a href="../">Startseite</a><span>/</span>Kontakt</div>
<section class="phead"><div class="wrap">
  <p class="eyebrow">Kontakt &amp; Anfahrt</p>
  <h1>So erreichen Sie Autohaus Peters in Warendorf</h1>
  <p class="lead">Sie finden uns an der Waterstroate 22 in Warendorf. Rufen Sie an, schreiben Sie uns oder fragen Sie direkt online einen Termin an.</p>
  <div class="cols">
    <div class="box hl"><h3>Adresse</h3><p>{B["name"]}<br>{B["street"]}<br>{B["zip"]} {B["city"]}</p><div class="cta"><a class="btn" href="{B["maps"]}" target="_blank" rel="noopener">Route in Google Maps</a></div></div>
    <div class="box"><h3>Telefon &amp; E-Mail</h3><p><a href="tel:{B["tel"]}">{B["phone"]}</a><br><a href="mailto:{B["mail"]}">{B["mail"]}</a></p></div>
    <div class="box"><h3>Öffnungszeiten</h3><ul class="times">{hours}</ul></div>
    <div class="box"><h3>HU/AU im Haus</h3><ul class="times">{tuev}</ul></div>
  </div>
</div></section>
{booking(r, heading="Termin anfragen")}'''
    return page("kontakt", "Kontakt & Anfahrt – Autohaus Peters Warendorf",
                "Autohaus Peters, Waterstroate 22, 48231 Warendorf. Telefon 02581 / 789 46 70. Öffnungszeiten Mo–Fr 8–19 Uhr, Sa 8–15 Uhr. Route und Terminanfrage.",
                body, [crumbs_schema([("Startseite", BASE + "/"), ("Kontakt", BASE + "/kontakt/")])])


# ---------------------------------------------------------------- legal
TODO = lambda t: f'<mark class="todo">{t}</mark>'

def impressum():
    body = f'''<div class="wrap crumbs"><a href="../">Startseite</a><span>/</span>Impressum</div>
<section class="phead"><div class="wrap"><div class="prose">
<h1>Impressum</h1>
<h2>Angaben gemäß § 5 DDG</h2>
<p>{TODO("Autohaus Peters und Rohr GbR")}<br>{B["street"]}<br>{B["zip"]} {B["city"]}</p>
<p>Vertreten durch die Gesellschafter: {TODO("Eugen Peters, [weitere Gesellschafter]")}</p>
<h2>Kontakt</h2>
<p>Telefon: {B["phone"]}<br>E-Mail: {B["mail"]}</p>
<h2>Umsatzsteuer-ID</h2>
<p>Umsatzsteuer-Identifikationsnummer gemäß § 27a Umsatzsteuergesetz: {TODO("DE …")}</p>
<h2>Berufsbezeichnung und berufsrechtliche Regelungen</h2>
<p>Berufsbezeichnung: {TODO("Kraftfahrzeugtechnikermeister")} (verliehen in der Bundesrepublik Deutschland)<br>
Zuständige Kammer: {TODO("Handwerkskammer Münster, Bismarckallee 1, 48151 Münster")}<br>
Eintragung in die Handwerksrolle: {TODO("Nr. …")}<br>
Es gilt die Handwerksordnung (HwO), einsehbar unter <a href="https://www.gesetze-im-internet.de/hwo/" target="_blank" rel="noopener">gesetze-im-internet.de</a>.</p>
<h2>Verantwortlich für den Inhalt nach § 18 Abs. 2 MStV</h2>
<p>{TODO("Eugen Peters")}, Anschrift wie oben</p>
<h2>Verbraucherstreitbeilegung</h2>
<p>Wir sind nicht bereit und nicht verpflichtet, an Streitbeilegungsverfahren vor einer Verbraucherschlichtungsstelle teilzunehmen.</p>
<h2>Bildnachweise</h2>
<p>Fotos: Unsplash sowie KI-generierte Symbolbilder.</p>
</div></div></section>'''
    return page("impressum", "Impressum – Autohaus Peters Warendorf", "Impressum von Autohaus Peters, Kfz-Meisterwerkstatt und Autohaus in Warendorf.", body, noindex=True)


def datenschutz():
    body = f'''<div class="wrap crumbs"><a href="../">Startseite</a><span>/</span>Datenschutz</div>
<section class="phead"><div class="wrap"><div class="prose">
<h1>Datenschutzerklärung</h1>
<p>Stand: {TODO("Dezember 2026")}</p>

<h2>1. Verantwortlicher</h2>
<p>{TODO("Autohaus Peters und Rohr GbR, vertreten durch Eugen Peters")}<br>{B["street"]}, {B["zip"]} {B["city"]}<br>Telefon: {B["phone"]}<br>E-Mail: {B["mail"]}</p>

<h2>2. Überblick</h2>
<p>Wir verarbeiten personenbezogene Daten nur, soweit dies für den Betrieb dieser Website und die Bearbeitung Ihrer Anfragen erforderlich ist. Diese Website setzt keine Cookies, verwendet keine Analyse- oder Werbedienste und lädt keine Schriften oder Karten von Servern Dritter.</p>

<h2>3. Hosting</h2>
<p>Diese Website wird bei {TODO("GitHub Pages, einem Dienst der GitHub Inc., 88 Colin P Kelly Jr St, San Francisco, CA 94107, USA")} gehostet. Beim Aufruf der Website verarbeitet der Hoster technisch notwendige Daten (z. B. IP-Adresse, Datum und Uhrzeit des Abrufs, aufgerufene Seite, Browsertyp) in Server-Logfiles, um die Website auszuliefern und ihre Sicherheit zu gewährleisten. Rechtsgrundlage ist Art. 6 Abs. 1 lit. f DSGVO; unser berechtigtes Interesse liegt in einer sicheren und stabilen Bereitstellung der Website. {TODO("Datenübermittlung in die USA: Angaben zum EU-US Data Privacy Framework des Hosters prüfen; nach Umzug auf eigenen Hoster diesen Abschnitt anpassen.")}</p>

<h2>4. Kontaktaufnahme und Terminanfrage</h2>
<p>Wenn Sie uns per Telefon, E-Mail oder über das Formular kontaktieren, verarbeiten wir Ihre Angaben (Name, Telefonnummer, Fahrzeug, gewünschte Leistung, Wunschtermin, Anmerkung) zur Bearbeitung Ihrer Anfrage und zur Terminvereinbarung. Rechtsgrundlage ist Art. 6 Abs. 1 lit. b DSGVO (Anbahnung bzw. Durchführung eines Vertrags) sowie Ihre Einwilligung nach Art. 6 Abs. 1 lit. a DSGVO, die Sie jederzeit mit Wirkung für die Zukunft widerrufen können.</p>
<p>{TODO("Übermittlung des Formulars: Derzeit öffnet das Formular Ihr eigenes E-Mail-Programm und die Anfrage wird als E-Mail an uns gesendet. Wird ein Formulardienst (z. B. Web3Forms) eingesetzt, hier Anbieter, Sitz und Rechtsgrundlage ergänzen.")}</p>
<p>Wir löschen Ihre Angaben, sobald sie für die Bearbeitung nicht mehr erforderlich sind, sofern keine gesetzlichen Aufbewahrungspflichten (z. B. nach Handels- und Steuerrecht) entgegenstehen.</p>

<h2>5. Links zu Google Maps</h2>
<p>Auf dieser Website binden wir keine Karten ein. Über den Link „Route“ bzw. „Bewertungen auf Google“ gelangen Sie zu Google Maps. Erst durch Ihren Klick werden Daten an Google übermittelt; dort gilt die Datenschutzerklärung von Google.</p>

<h2>6. Ihre Rechte</h2>
<p>Sie haben das Recht auf Auskunft (Art. 15 DSGVO), Berichtigung (Art. 16), Löschung (Art. 17), Einschränkung der Verarbeitung (Art. 18), Datenübertragbarkeit (Art. 20) sowie Widerspruch gegen die Verarbeitung (Art. 21 DSGVO). Eine erteilte Einwilligung können Sie jederzeit widerrufen. Wenden Sie sich dazu an die oben genannten Kontaktdaten.</p>
<p>Sie haben außerdem das Recht, sich bei einer Datenschutz-Aufsichtsbehörde zu beschweren. Zuständig ist die Landesbeauftragte für Datenschutz und Informationsfreiheit Nordrhein-Westfalen (LDI NRW).</p>
</div></div></section>'''
    return page("datenschutz", "Datenschutzerklärung – Autohaus Peters Warendorf", "Datenschutzerklärung von Autohaus Peters in Warendorf.", body, noindex=True)


def notfound():
    r = BASE_PATH  # absolute paths: 404 is served at any depth
    body = f'''<section class="phead"><div class="wrap">
  <p class="eyebrow">Fehler 404</p>
  <h1>Diese Seite gibt es nicht.</h1>
  <p class="lead">Vielleicht hat sich die Adresse geändert. Hier geht es weiter:</p>
  <div class="cta"><a class="btn" href="{r}#termin">Termin anfragen</a><a class="btn line" href="{r}">Zur Startseite</a><a class="btn line" href="tel:{B["tel"]}">Anrufen: {B["phone"]}</a></div>
</div></section>'''
    out = page("404", "Seite nicht gefunden – Autohaus Peters", "Diese Seite wurde nicht gefunden.", body, r=r, noindex=True)
    return out.replace(f'<link rel="canonical" href="{BASE}/404/">\n', "")


# ---------------------------------------------------------------- write
def write(path, text):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(text)

def main():
    write("index.html", home())
    for s in SERVICES:
        write(f'{s["slug"]}/index.html', service(s))
    write("kontakt/index.html", kontakt())
    write("impressum/index.html", impressum())
    write("datenschutz/index.html", datenschutz())
    write("404.html", notfound())
    urls = [""] + [s["slug"] + "/" for s in SERVICES] + ["kontakt/"]
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
          + "".join(f"  <url><loc>{BASE}/{u}</loc></url>\n" for u in urls) + "</urlset>\n")
    write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")
    print("built", len(urls) + 3, "pages; PREVIEW =", PREVIEW, "; form:", "Web3Forms" if FORM_KEY else "mailto")

if __name__ == "__main__":
    main()
