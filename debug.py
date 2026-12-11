import json, re, requests
UA = {"User-Agent": "AMD Investments research agustinmduarte@users.noreply.github.com"}
CIK = {"ORCL": 1341439, "CAT": 18230, "DE": 315189, "GM": 1467858, "F": 37996, "DLR": 1297996, "PCAR": 75362,
       "TTE": 879764, "VOD": 839923, "KKR": 1404912}
for t, c in CIK.items():
    try:
        j = requests.get(f"https://data.sec.gov/api/xbrl/companyfacts/CIK{c:010d}.json", headers=UA, timeout=60).json()
        out = []
        for tax, facts in j.get("facts", {}).items():
            for n, d in facts.items():
                if not re.search(r"Debt|Borrow|Notes|Loan|CommercialPaper", n) or re.search(r"Receivable|Interest|Expense|Proceeds|Repayment|Issuance|Payments|Fair|Maturit|Lease", n):
                    continue
                for u, arr in d.get("units", {}).items():
                    inst = [x for x in arr if "start" not in x and x.get("form") in ("10-K", "10-Q", "20-F", "40-F", "6-K")]
                    if not inst:
                        continue
                    x = max(inst, key=lambda x: (x["end"], x.get("filed", "")))
                    if x["end"] >= "2025-06-30":
                        out.append(f"{tax}:{n}={x['val']/1e6:.0f}@{x['end']}")
        s = " ; ".join(sorted(out))
        print(f"::warning title=deuda {t}::{s[:3800]}")
    except Exception as e:
        print(f"::warning title=deuda {t} error::{e}")
