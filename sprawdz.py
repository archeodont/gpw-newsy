import json, requests, os, system as s
for t, o in (("kursy", "data.desc,symbol"), ("newsy", "dodano.desc")):
    r = requests.get(os.environ["SUPABASE_URL"].strip().rstrip("/") + "/rest/v1/" + t, params={"select": "*", "order": o, "limit": 12}, headers={"apikey": os.environ["SUPABASE_SECRET_KEY"].strip(), "Prefer": "count=exact"}, timeout=30)
    print("DANE", t, r.headers["content-range"], json.dumps(r.json(), ensure_ascii=False))
