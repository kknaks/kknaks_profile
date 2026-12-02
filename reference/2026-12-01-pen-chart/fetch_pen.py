import json, os, sys, urllib.request, urllib.parse, unicodedata
env = dict(l.strip().split("=",1) for l in open(os.path.expanduser("~/.config/day/kos-test-account.env")) if "=" in l and not l.startswith("#"))
EMAIL, PW = env["KOS_TEST_EMAIL"], env["KOS_TEST_PASSWORD"]
API, WEB = "https://api.kos-solution.com", "https://app.kos-solution.com"
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/150.0.0.0 Safari/537.36 (local-ref)"
OUT = sys.argv[1]; TID = sys.argv[2]; os.makedirs(os.path.join(OUT, "images"), exist_ok=True)
def post(path, body, uri, token=None):
    h = {"User-Agent": UA, "Origin": WEB, "kos-client-uri": uri, "Content-Type": "application/json"}
    if token: h["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(f"{API}/{path}", data=json.dumps(body).encode(), headers=h, method="POST")
    with urllib.request.urlopen(req, timeout=30) as r: return json.load(r)
tok = post("common/v1/user/commands/sign-in", {"email": EMAIL, "password": PW}, f"{WEB}/auth/sign-in")["data"]["token"]
try:
    tenants = post("common/v1/tenant/queries/get-user-tenants", {}, f"{WEB}/hospital/select", tok)["data"]
    for t in tenants: print("tenant", t.get("id"), t.get("name"))
    demo = [t for t in tenants if t.get("id") == TID]
    assert len(demo) == 1, "tenant missing"
    tid = TID; base = f"tenants/{tid}/"; uri = f"{WEB}/{tid}"
    tpl = post(base+"image/agreement-template/v1/queries/get-agreement-templates", {}, uri, tok)
    cat = post(base+"image/agreement-template/v1/queries/get-agreement-template-categories", {}, uri, tok)
    json.dump({"tenant": {"id": tid, "row": demo[0]}, "categories": cat["data"], "templates": tpl["data"]},
              open(os.path.join(OUT, "catalog.json"), "w"), ensure_ascii=False, indent=2)
    print("categories", len(cat["data"]), "templates", len(tpl["data"]))
    for t in tpl["data"]:
        url = post(base+"image/v1/commands/generate-signed-urls-with-param", {"fileNames": [t["fileName"]]}, uri, tok)["data"][0]
        dst = os.path.join(OUT, "images", unicodedata.normalize("NFC", t["fileName"]))
        req = urllib.request.Request(url, headers={"User-Agent": UA, "Referer": WEB + "/"})
        with urllib.request.urlopen(req, timeout=60) as r, open(dst, "wb") as f: f.write(r.read())
        print("ok", t["categoryTitle"], t["title"], os.path.getsize(dst))
finally:
    act = post("common/user/v1/queries/get-active-sign-ins", {"email": EMAIL, "password": PW}, f"{WEB}/auth/active-sign-in-limit")["data"]
    for a in act:
        if (a.get("userAgent") or "").endswith("(local-ref)"):
            post("common/user/v1/commands/revoke-active-sign-in", {"email": EMAIL, "password": PW, "signInId": a["id"]}, f"{WEB}/auth/active-sign-in-limit")
            print("revoked own sign-in", a["id"])
    print("active sign-ins left", len(act) - sum((a.get("userAgent") or "").endswith("(local-ref)") for a in act))
