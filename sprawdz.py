import os, re, requests
import system as s
U, K, G = (os.environ.get(n, "").strip() for n in ("SUPABASE_URL", "SUPABASE_SECRET_KEY", "GEMINI_API_KEY"))
print("istnieja:", bool(U), bool(K), bool(G))
print("URL ma format https://X.supabase.co:", bool(re.fullmatch(r"https://[a-z0-9]+\.supabase\.co/?", U)))
print("SECRET zaczyna sie od sb_secret_:", K.startswith("sb_secret_"), "| sb_publishable_:", K.startswith("sb_publishable_"), "| stary JWT:", K.startswith("eyJ"))
def t(nazwa, f):
    try:
        r = f(); 
        try: kod = r.json().get("code") or r.json().get("error", {}).get("status") if r.status_code >= 400 else ""
        except Exception: kod = "?"
        print(nazwa, r.status_code, kod); return r
    except Exception as e: print(nazwa, "WYJATEK", type(e).__name__)
for tab in ("kursy", "newsy"):
    t("supabase " + tab, lambda: requests.get(U.rstrip("/") + f"/rest/v1/{tab}?limit=1", headers={"apikey": K}, timeout=30))
t("gemini", lambda: requests.post(f"https://generativelanguage.googleapis.com/v1beta/models/{s.MODEL}:generateContent", headers={"x-goog-api-key": G}, json={"contents": [{"parts": [{"text": "Odpowiedz: ok"}]}]}, timeout=60))
t("nbp", lambda: requests.get("https://api.nbp.pl/api/cenyzlota/last/1/?format=json", timeout=30))
t("rss", lambda: requests.get(s.RSS, timeout=30))
try:
    n = s.pobierz_newsy(); print("newsy:", len(n), "od", n[-1]["data"], "do", n[0]["data"])
    for x in n:
        for k, (_, w) in s.SPOLKI.items():
            if re.search(w, x["tytul"] + " " + x["opis"], re.I): print("  pasuje", k, x["tytul"])
except Exception as e: print("rss WYJATEK", type(e).__name__)
