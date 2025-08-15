import os
import requests
from bs4 import BeautifulSoup
from pathlib import Path

DATA_DIR = Path(__file__).parent / "dataset"
DATA_DIR.mkdir(exist_ok=True)

def save_text(content, filename):
    path = DATA_DIR / filename
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Saved: {path.resolve()}")

def fetch_and_save(url, filename, parser="html.parser"):
    try:
        r = requests.get(url, verify=False, timeout=15, headers={"User-Agent": "Mozilla/5.0"})
        r.raise_for_status()
        soup = BeautifulSoup(r.content, parser)
        text = soup.get_text(separator="\n", strip=True)
        if text.strip():
            save_text(text, filename)
        else:
            print(f"No text extracted from {url}")
    except requests.exceptions.SSLError as ssl_err:
        print(f"SSL error fetching {url}: {ssl_err}")
    except Exception as e:
        print(f"Failed to fetch {url}: {e}")

LAWS = {
    "constitution.txt": "https://pakistani.org/pakistan/constitution/",
    "ppc.txt": "https://pakistani.org/pakistan/legislation/1860/actXLVof1860.html",
    "crpc.txt": "https://pakistani.org/pakistan/legislation/1898/actVof1898.html",
    "qso.txt": "https://pakistani.org/pakistan/legislation/1984/qanun.html",
}

for fname, url in LAWS.items():
    fetch_and_save(url, fname)

fetch_and_save("https://punjablaws.gov.pk/laws/2304.html", "punjab_rent_act.txt")

SC_URL = "https://paklii.org/pk/cases/PKSC/2024/"
try:
    resp = requests.get(SC_URL, verify=False, timeout=15, headers={"User-Agent": "Mozilla/5.0"})
    resp.raise_for_status()
    soup = BeautifulSoup(resp.content, "html.parser")
    for a in soup.select("a[href$='.html']"):
        case_url = SC_URL + a["href"]
        fname = f"sc_{a.text.strip().replace('/', '_')}.txt"
        fetch_and_save(case_url, fname)
except Exception as e:
    print(f"Failed to fetch SC index: {e}")

print("\nCorpus download complete. Files in 'dataset/' folder:")
for f in DATA_DIR.iterdir():
    print(" -", f.name)
