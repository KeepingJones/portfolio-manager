"""
Seed: imports all holdings from the Pilling & Co client report
(MRS VERA LAWSON HADDLETON, portfolio 000167550, period ending 07/05/2026).

Run from the portfolio-manager root:
  python seed_portfolio.py

All prices and book costs are from the PDF report (in GBP).
For gilts: last_price = PDF clean price / 100 (per GBP1 nominal face).
"""
import sqlite3
import os
from datetime import datetime, timezone

DB_PATH = os.path.join(os.path.dirname(__file__), "portfolio.db")
NOW = datetime.now(timezone.utc).isoformat()

# (name, isin, ticker, asset_type, units, book_cost_per_unit,
#  currency, t212_ticker, category, notes,
#  last_price, last_price_currency, last_price_source)

POSITIONS = [
    # UK Government Gilts
    (
        "UK Gov 4% Bds 22/10/2031", "GB00BPSNBF73", None,
        "bond", 14976.00, 14997.09 / 14976.00,
        "GBP", None, "income", "4% Treasury Gilt, maturity Oct 2031",
        97.55 / 100, "GBP", "pdf_import",
    ),
    (
        "UK Gov 4.5% Bds 07/06/2028", "GB00BMF9LG83", None,
        "bond", 23798.43, 24251.62 / 23798.43,
        "GBP", None, "income", "4.5% Treasury Gilt, maturity Jun 2028",
        100.26 / 100, "GBP", "pdf_import",
    ),
    (
        "UK Gov 4.625% Bds 31/01/2034", "GB00BPJJKN53", None,
        "bond", 14726.00, 14999.73 / 14726.00,
        "GBP", None, "income", "4.625% Treasury Gilt, maturity Jan 2034",
        99.17 / 100, "GBP", "pdf_import",
    ),
    (
        "UK Gov 6% Snr Bds 07/12/2028", "GB0002404191", None,
        "bond", 21949.00, 24268.73 / 21949.00,
        "GBP", None, "income", "6% Treasury Gilt, maturity Dec 2028",
        104.17 / 100, "GBP", "pdf_import",
    ),

    # Bond / Credit Funds (OEICs)
    (
        "L&G Strategic Bond I GBP Dis", "GB00B87HPZ69", None,
        "oeic", 46301.592, 25282.86 / 46301.592,
        "GBP", None, "income", None,
        0.54, "GBP", "pdf_import",
    ),
    (
        "Man GLG Sterling Corp Bond Pro D Dis", "GB00BG5ZXZ00", None,
        "oeic", 24812.205, 25390.05 / 24812.205,
        "GBP", None, "income", None,
        1.03, "GBP", "pdf_import",
    ),
    (
        "Premier Miton Strat Mthly Income Bd C Dis", "GB00B6ZH5J60", None,
        "oeic", 26500.9947, 25549.99 / 26500.9947,
        "GBP", None, "income", None,
        0.98, "GBP", "pdf_import",
    ),
    (
        "Nomura Corp Hybrid Bond R GBP Hgd Acc", "IE000G69IJR0", None,
        "oeic", 66.8741, 7500.03 / 66.8741,
        "GBP", None, "income", "Accumulation unit; reinvests income",
        116.18, "GBP", "pdf_import",
    ),

    # Investment Trusts
    (
        "Sequoia Economic Infrastructure Income Fund", "GG00BV54HY67", "SEQI.L",
        "investment_trust", 13391.00, 10224.60 / 13391.00,
        "GBP", None, "income", None,
        0.78, "GBP", "pdf_import",
    ),
    (
        "TwentyFour Income Fund Ltd", "GG00B90J5Z95", "TFIF.L",
        "investment_trust", 5510.00, 6025.44 / 5510.00,
        "GBP", None, "income", None,
        1.07, "GBP", "pdf_import",
    ),
    (
        "TwentyFour Select Monthly Income Fund", "GB00BF0G3Q60", "SMIF.L",
        "investment_trust", 11293.00, 10084.59 / 11293.00,
        "GBP", None, "income", None,
        0.85, "GBP", "pdf_import",
    ),
    (
        "SDCL Efficiency Income Trust Plc", "GB00BGHVZM47", "SEIT.L",
        "investment_trust", 13448.00, 7496.34 / 13448.00,
        "GBP", None, "income", None,
        0.43, "GBP", "pdf_import",
    ),
    (
        "Real Estate Credit Investments Ltd", "GB00B0HW5366", "RECI.L",
        "investment_trust", 3981.00, 4997.64 / 3981.00,
        "GBP", None, "income", None,
        1.17, "GBP", "pdf_import",
    ),
    (
        "BlackRock World Mining Trust Plc", "GB0005774855", "BRWM.L",
        "investment_trust", 1957.00, 10220.95 / 1957.00,
        "GBP", None, "income", None,
        9.84, "GBP", "pdf_import",
    ),
    (
        "Schroder Japan Trust Plc", "GB0008022849", "SJG.L",
        "investment_trust", 2881.00, 7494.20 / 2881.00,
        "GBP", None, "growth", None,
        3.56, "GBP", "pdf_import",
    ),
    (
        "JPMorgan Global Growth & Income Plc", "GB00BYZF5W92", "JGGI.L",
        "investment_trust", 2579.00, 15330.54 / 2579.00,
        "GBP", None, "income", None,
        5.92, "GBP", "pdf_import",
    ),
    (
        "Lindsell Train Investment Trust", "GB00BNKDVV71", "LTI.L",
        "investment_trust", 700.00, 5837.92 / 700.00,
        "GBP", None, "growth", None,
        6.00, "GBP", "pdf_import",
    ),

    # OEICs / Unit Trusts
    (
        "JO Hambro UK Equity Income IP Dis", "GB00B95FCK64", None,
        "oeic", 10437.59, 14999.99 / 10437.59,
        "GBP", None, "income", None,
        1.75, "GBP", "pdf_import",
    ),
    (
        "WS Ardtur Continental European I Inc", "GB00B3Q2J367", None,
        "oeic", 3319.19, 10916.75 / 3319.19,
        "GBP", None, "growth", None,
        4.20, "GBP", "pdf_import",
    ),
    (
        "Artemis Global Income Fund I Dis", "GB00B5N99561", None,
        "oeic", 17471.91, 24999.99 / 17471.91,
        "GBP", None, "income", None,
        2.38, "GBP", "pdf_import",
    ),

    # UK Equities
    (
        "Babcock International Group Ord", "GB0009697037", "BAB.L",
        "stock", 2008.00, 12497.90 / 2008.00,
        "GBP", None, "growth", None,
        11.00, "GBP", "pdf_import",
    ),
    (
        "BAE Systems Ord", "GB0002634946", "BA.L",
        "stock", 1388.00, 13389.12 / 1388.00,
        "GBP", None, "growth", None,
        19.92, "GBP", "pdf_import",
    ),
    (
        "Reckitt Benckiser Group Ord", "GB00B24CGK77", "RKT.L",
        "stock", 158.00, 7539.68 / 158.00,
        "GBP", None, "growth", None,
        46.86, "GBP", "pdf_import",
    ),
    (
        "Telecom Plus Ord", "GB0008794710", "TEP.L",
        "stock", 343.00, 7025.01 / 343.00,
        "GBP", None, "income", None,
        10.92, "GBP", "pdf_import",
    ),
    (
        "National Grid Ord", "GB00BDR05C01", "NG.L",
        "stock", 1055.00, 10619.55 / 1055.00,
        "GBP", None, "income", None,
        12.73, "GBP", "pdf_import",
    ),
    (
        "SSE Plc Ord", "GB0007908733", "SSE.L",
        "stock", 561.00, 9412.60 / 561.00,
        "GBP", None, "income", None,
        24.82, "GBP", "pdf_import",
    ),
    (
        "United Utilities Group Plc Ord", "GB00B39J2M42", "UU.L",
        "stock", 2985.00, 28658.97 / 2985.00,
        "GBP", None, "income", None,
        14.04, "GBP", "pdf_import",
    ),
    (
        "HSBC Holdings Plc Ord", "GB0005405286", "HSBA.L",
        "stock", 2383.00, 11169.06 / 2383.00,
        "GBP", None, "income", None,
        13.22, "GBP", "pdf_import",
    ),
    (
        "NatWest Group Plc Ord", "GB00BM8PJY71", "NWG.L",
        "stock", 2805.00, 11276.51 / 2805.00,
        "GBP", None, "income", None,
        5.71, "GBP", "pdf_import",
    ),
    (
        "Aviva Plc Ord", "GB00BPQY8M80", "AV.L",
        "stock", 4615.00, 21759.72 / 4615.00,
        "GBP", None, "income", None,
        6.22, "GBP", "pdf_import",
    ),
    (
        "Legal & General Group Ord", "GB0005603997", "LGEN.L",
        "stock", 4429.00, 9918.75 / 4429.00,
        "GBP", None, "income", None,
        2.51, "GBP", "pdf_import",
    ),
    (
        "Prudential Plc Ord", "GB0007099541", "PRU.L",
        "stock", 278.00, 2999.08 / 278.00,
        "GBP", None, "income", None,
        11.68, "GBP", "pdf_import",
    ),
    (
        "Abrdn Plc Ord (Standard Life)", "GB00BJ0LCK95", "ABDN.L",
        "stock", 1472.00, 7495.49 / 1472.00,
        "GBP", None, "income", "Formerly Standard Life Aberdeen",
        7.67, "GBP", "pdf_import",
    ),
    (
        "M&G Plc Ord", "GB00BKFB1C65", "MNG.L",
        "stock", 1831.00, 2982.63 / 1831.00,
        "GBP", None, "income", None,
        3.04, "GBP", "pdf_import",
    ),
    (
        "Shell Plc Ord", "GB00BP6MXD84", "SHEL.L",
        "stock", 889.00, 16004.58 / 889.00,
        "GBP", None, "income", None,
        31.19, "GBP", "pdf_import",
    ),
]

INSERT_SQL = """
INSERT INTO positions
  (name, isin, ticker, asset_type, units, book_cost_per_unit,
   currency, t212_ticker, category, notes,
   last_price, last_price_currency, last_price_source, last_price_at,
   created_at, updated_at)
VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
"""


def seed():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA foreign_keys = ON")

    conn.executescript("""
        CREATE TABLE IF NOT EXISTS positions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            isin TEXT,
            ticker TEXT,
            asset_type TEXT NOT NULL,
            units REAL NOT NULL DEFAULT 0,
            book_cost_per_unit REAL NOT NULL DEFAULT 0,
            currency TEXT NOT NULL DEFAULT 'GBP',
            t212_ticker TEXT,
            category TEXT NOT NULL DEFAULT 'growth',
            notes TEXT,
            last_price REAL,
            last_price_currency TEXT,
            last_price_source TEXT,
            last_price_at TEXT,
            created_at TEXT NOT NULL DEFAULT (datetime('now')),
            updated_at TEXT NOT NULL DEFAULT (datetime('now'))
        );
        CREATE TABLE IF NOT EXISTS dividend_events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            position_id INTEGER NOT NULL REFERENCES positions(id) ON DELETE CASCADE,
            ex_date TEXT, pay_date TEXT,
            amount_per_unit REAL NOT NULL,
            currency TEXT NOT NULL DEFAULT 'GBP',
            div_type TEXT NOT NULL DEFAULT 'ordinary',
            source TEXT,
            created_at TEXT NOT NULL DEFAULT (datetime('now'))
        );
        CREATE TABLE IF NOT EXISTS received_dividends (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            position_id INTEGER NOT NULL REFERENCES positions(id) ON DELETE CASCADE,
            pay_date TEXT NOT NULL,
            amount REAL NOT NULL,
            currency TEXT NOT NULL DEFAULT 'GBP',
            notes TEXT,
            created_at TEXT NOT NULL DEFAULT (datetime('now'))
        );
    """)

    inserted = 0
    skipped = 0
    for row in POSITIONS:
        name = row[0]
        isin = row[1]
        existing = conn.execute(
            "SELECT id FROM positions WHERE isin=? OR (isin IS NULL AND name=?)",
            (isin, name),
        ).fetchone()
        if existing:
            print(f"  SKIP  {name}")
            skipped += 1
            continue

        conn.execute(INSERT_SQL, (
            row[0], row[1], row[2], row[3], row[4], row[5],
            row[6], row[7], row[8], row[9],
            row[10], row[11], row[12], NOW,
            NOW, NOW,
        ))
        print(f"  ADD   {name}")
        inserted += 1

    conn.commit()
    conn.close()
    print(f"\nDone: {inserted} inserted, {skipped} skipped.")
    if inserted:
        print("\nTip: start the server then hit Refresh Prices + Fetch All Dividends in the UI.")


if __name__ == "__main__":
    seed()
