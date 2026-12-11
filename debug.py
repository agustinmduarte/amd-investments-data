import yfinance as yf
for t in ("GGAL", "BMA", "BBAR", "SUPV", "ITUB", "JPM", "GGAL.BA"):
    try:
        tk = yf.Ticker(t)
        inc, bs = tk.income_stmt, tk.balance_sheet
        qi, qb = tk.quarterly_income_stmt, tk.quarterly_balance_sheet
        ni = {str(c)[:10]: inc.loc["Net Income Common Stockholders", c] for c in inc.columns} if "Net Income Common Stockholders" in inc.index else {}
        eq = {str(c)[:10]: bs.loc["Stockholders Equity", c] for c in bs.columns} if "Stockholders Equity" in bs.index else {}
        qni = {str(c)[:10]: qi.loc["Net Income Common Stockholders", c] for c in qi.columns} if "Net Income Common Stockholders" in qi.index else {}
        qeq = {str(c)[:10]: qb.loc["Stockholders Equity", c] for c in qb.columns} if "Stockholders Equity" in qb.index else {}
        f = lambda d: {k: (round(float(v) / 1e9, 1) if v == v else None) for k, v in d.items()}
        print(f"::warning title=roe {t}::NI {f(ni)} EQ {f(eq)} qNI {f(qni)} qEQ {f(qeq)} cur {tk.info.get('financialCurrency')} roe {tk.info.get('returnOnEquity')}")
    except Exception as e:
        print(f"::warning title=roe {t} error::{e}")
