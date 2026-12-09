"""Back up the Macro Deck profile into this folder (Python 3 stdlib only).

Usage (credentials only through the environment, never stored):

    MD_USER=<user> MD_PASS=<password> python backup.py [--host http://127.0.0.1:8193]

Writes:
  <profile>.macroDeckProfile  the host's own export (folders, widgets, used icons; no secrets)
  content.json                the same export's JSON, indented, for readable diffs
  bound_variables.json        integration variables bound from catalogs (not part of the export)
  user_variables.json         variables created by hand or by flows (e.g. media_playing)
  automations.json            automations (not part of the export)
  focus_rules.json            folders opened on focus of an application (not part of the export)
"""
import argparse
import io
import json
import os
import re
import urllib.request
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))


def call(base, method, path, token=None, body=None, raw=False):
    headers = {"Content-Type": "application/json"}
    if token:
        headers["Authorization"] = "Bearer " + token
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(base + path, data=data, method=method, headers=headers)
    with urllib.request.urlopen(req, timeout=120) as r:
        return (r.read(), r.headers) if raw else json.load(r)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--host", default="http://127.0.0.1:8193")
    base = ap.parse_args().host.rstrip("/")
    token = call(base, "POST", "/api/auth/login", body={
        "username": os.environ["MD_USER"], "password": os.environ["MD_PASS"], "scope": "admin"})["accessToken"]

    for p in call(base, "GET", "/api/profiles", token)["profiles"]:
        blob, headers = call(base, "POST", "/api/profiles/%s/export" % p["id"], token,
                             {"includeIcons": True, "includeSecrets": False}, raw=True)
        m = re.search(r'filename=([^;]+)', headers.get("Content-Disposition", ""))
        name = m.group(1).strip('"') if m else p["name"] + ".macroDeckProfile"
        with open(os.path.join(HERE, name), "wb") as f:
            f.write(blob)
        content = json.loads(zipfile.ZipFile(io.BytesIO(blob)).read("content.json"))
        with open(os.path.join(HERE, "content.json"), "w", encoding="utf-8", newline="\n") as f:
            json.dump(content, f, indent=1, ensure_ascii=False, sort_keys=True)
            f.write("\n")
        print("profile", p["name"], "->", name, len(blob), "bytes")

    v = call(base, "GET", "/api/variables", token)
    bound = sorted(({"name": x["name"], "integrationId": x["ownerIntegrationId"],
                     "resourceId": x["dynamicResourceId"], "type": x["type"]}
                    for x in (v.get("variables", v) if isinstance(v, dict) else v)
                    if x.get("dynamicResourceId")), key=lambda x: x["name"])
    with open(os.path.join(HERE, "bound_variables.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(bound, f, indent=1)
        f.write("\n")
    print("bound variables", len(bound))

    user = sorted(({"name": x["name"], "type": x["type"], "scope": x["scope"]}
                   for x in (v.get("variables", v) if isinstance(v, dict) else v)
                   if x.get("classification") == "user"), key=lambda x: x["name"])
    dump("user_variables.json", user)

    autos = [{"name": a["name"], "description": a.get("description"), "enabled": a.get("enabled"),
              "flows": json.loads(a["flows"])}
             for a in call(base, "GET", "/api/automations", token)["automations"]]
    dump("automations.json", sorted(autos, key=lambda a: a["name"]))

    rules = [{k: r.get(k) for k in ("folderName", "folderId", "applicationIdentity", "identityKind",
                                    "deviceName", "deviceId", "returnOnFocusLoss", "enabled")}
             for r in call(base, "GET", "/api/folders/focus-rules", token)["rules"]]
    dump("focus_rules.json", sorted(rules, key=lambda r: (r["folderName"], r["applicationIdentity"])))
    print("user variables", len(user), "automations", len(autos), "focus rules", len(rules))


def dump(name, data):
    with open(os.path.join(HERE, name), "w", encoding="utf-8", newline="\n") as f:
        json.dump(data, f, indent=1, ensure_ascii=False)
        f.write("\n")


if __name__ == "__main__":
    main()
