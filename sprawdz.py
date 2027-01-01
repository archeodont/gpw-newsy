import re, requests, xml.etree.ElementTree as ET
import system as s
N = r"\b(orlen|pko\b|pzu\b|kghm|cd projekt|pekao|allegro|dino\b|lpp\b|żabk|budimex|mbank|alior|kruk\b|pge\b|tauron|santander|erste|inpost|jsw\b|enea\b|ccc\b|modivo|xtb\b|asseco|11 bit|gpw\b|wig20)"
for u in (s.RSS, "https://www.bankier.pl/rss/gielda.xml", "https://www.bankier.pl/rss/wiadomosci.xml", "https://www.bankier.pl/rss/firma.xml", "https://www.bankier.pl/rss/espi.xml"):
    try:
        r = requests.get(u, timeout=20); it = list(ET.fromstring(r.content).iter("item"))
        print(u, r.status_code, len(it), it[-1].findtext("pubDate"), it[0].findtext("pubDate"))
        for x in it:
            t = (x.findtext("title") or "") + " " + re.sub("<[^>]+>", " ", x.findtext("description") or "")
            m = set(z.lower() for z in re.findall(N, t, re.I))
            if m: print("   ", m, x.findtext("title")[:110], "| opis", len(x.findtext("description") or ""))
    except Exception as e: print(u, type(e).__name__, getattr(locals().get("r"), "status_code", ""))
