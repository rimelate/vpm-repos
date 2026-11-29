"""Merge each tool's own VPM listing into one shared listing. Python 3.10+, standard library only."""
import argparse
import json
from pathlib import Path
import shutil
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
LISTING = {
    "name": "rimerime",
    "id": "io.github.rimelate.vpm-repos",
    "url": "https://rimelate.github.io/vpm-repos/index.json",
    "author": "rimelate",
}
ALLOWED_PREFIX = "https://raw.githubusercontent.com/rimelate/"


def fetch(url):
    if not url.startswith(ALLOWED_PREFIX):
        raise ValueError("Unexpected listing URL: " + url)
    request = urllib.request.Request(url, headers={"User-Agent": "vpm-repos-builder", "Cache-Control": "no-cache"})
    with urllib.request.urlopen(request, timeout=60) as response:
        return json.loads(response.read().decode("utf-8-sig"))


def merge(sources, download):
    packages = {}
    for source in sources["packages"]:
        package_id = source["id"]
        listing = download(source["listing"])
        found = listing.get("packages", {})
        # A tool listing may only contribute its own package.
        if set(found) != {package_id}:
            raise ValueError("Listing must contain only " + package_id + ": " + source["listing"])
        versions = found[package_id].get("versions", {})
        if not versions:
            raise ValueError("No versions in " + source["listing"])
        for version, manifest in versions.items():
            if manifest.get("name") != package_id or manifest.get("version") != version:
                raise ValueError("Manifest mismatch: " + package_id + " " + version)
            if not manifest.get("url", "").startswith("https://github.com/rimelate/"):
                raise ValueError("Unexpected download URL: " + package_id + " " + version)
        packages[package_id] = {"versions": versions}
    return dict(LISTING, packages=packages)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    sources = json.loads((ROOT / "sources.json").read_text(encoding="utf-8"))
    listing = merge(sources, fetch)
    args.output.mkdir(parents=True, exist_ok=True)
    for path in (ROOT / "site").iterdir():
        shutil.copy2(path, args.output / path.name)
    (args.output / "index.json").write_text(json.dumps(listing, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (args.output / ".nojekyll").write_text("", encoding="utf-8")
    print("Merged", len(listing["packages"]), "packages")


if __name__ == "__main__":
    main()
