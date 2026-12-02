"""Map pins for towns: every event whose course has no pin gets its town's pin instead.

Runs in the build after scripts/geocode.py (which pins courses). Uses OpenStreetMap's Nominatim
(one request a second, a real User-Agent) and saves the result in raw/venues.json -> coords, keyed by
the town as it appears in the event's location ("Wood Dale, IL"). Fix a wrong pin by editing that entry.
"""
import csv, json, os, time, urllib.parse, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UA = "caroline-career-dashboard/1.0 (personal project; github.com)"


def lookup(q):
    url = "https://nominatim.openstreetmap.org/search?" + urllib.parse.urlencode({"q": q, "format": "json", "limit": 1})
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=30) as r:
        res = json.loads(r.read().decode())
    return (round(float(res[0]["lat"]), 4), round(float(res[0]["lon"]), 4), res[0].get("display_name", "")) if res else None


def main():
    vp = os.path.join(ROOT, "raw", "venues.json")
    v = json.load(open(vp, encoding="utf-8"))
    coords = v.setdefault("coords", {})
    todo = set()
    for e in csv.DictReader(open(os.path.join(ROOT, "data", "events.csv"), encoding="utf-8")):
        loc = (e.get("location") or "").strip()
        if e.get("lat") or not loc or loc in coords or loc in ("United States", "USA"): continue
        todo.add(loc)
    for loc in sorted(todo):
        q = loc if "," in loc or loc.split()[-1] not in ("IL", "FL", "TX") else loc[:-3] + ", " + loc[-2:]
        hit = lookup(q + ("" if any(w in q for w in ("Puerto Rico", "Bahamas", "Spain", "Morocco")) else ", USA") if "," in q else q)
        time.sleep(1.1)
        if hit:
            coords[loc] = [hit[0], hit[1]]
            print(f"  + {loc}: {hit[0]}, {hit[1]}  ({hit[2][:70]})")
        else:
            print(f"  ? {loc}: not found")
    with open(vp, "w", encoding="utf-8") as f:
        json.dump(v, f, ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
