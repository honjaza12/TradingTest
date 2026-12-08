

import numpy as np
import sqlite3                           #SQL 
import yfinance as yf                    #Yahoo Finance data z burzy
import pandas as pd                      #Manipulace s tabulkami
import matplotlib.pyplot as plt          #Vykreslovací knihovna
import matplotlib.dates as mdates        #Manipulace s daty



ticker = "^GSPC"                         #S&P 500 index
start_date = "2024-01-01"    #Y-M-D      #Od kdy
end_date = "2026-12-01"                  #Do kdy


info = yf.Ticker(ticker).info
asset_name = info.get("shortName", ticker)


raw_data = yf.download(ticker, period="max", interval="1d", progress=False)
raw_data = raw_data.reset_index()
if isinstance(raw_data.columns, pd.MultiIndex):
    raw_data.columns = [col[0] for col in raw_data.columns]


conn = sqlite3.connect("market.db")
raw_data.to_sql("stock_prices", conn, if_exists="replace", index=False)


#filtrování období a výpočet průměrné Close ceny za kalendářní měsíc

sql_query = """
SELECT 
    strftime('%Y-%m', Date) AS Month,
    AVG(Close) AS Avg_Close
FROM stock_prices
WHERE DATE(Date) BETWEEN ? AND ?
GROUP BY Month
ORDER BY Month ASC;
"""



df = pd.read_sql_query(sql_query, conn, params=(start_date, end_date))
conn.close()


################################################Vykreslení grafu##################################################################


# Převod textového měsíce ('YYYY-MM') na datum prvního dne v měsíci pro osu X
df["Month_Date"] = pd.to_datetime(df["Month"] + "-01")

# Vykreslení grafu s měsíčními průměry
fig, ax = plt.subplots(figsize=(12, 6))

ax.plot(
    df["Month_Date"],
    df["Avg_Close"],
    marker="x",
    color="#1f77b4",
    linestyle="None",
    #linewidth=2,
    label="Průměrná měsíční cena (Close)",
)

ax.set_title(f"Měsíční průměr ceny {asset_name} ({start_date} až {end_date})")
ax.set_ylabel("Průměrná cena (USD)")
ax.set_xlabel("Kalendářní měsíc")


#########################################################Exponenciální fit + výpočet trendu#########################################

# Formátování popisků na ose X jako Rok-Měsíc
ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y-%m"))
plt.xticks(rotation=45)

ax.legend()
ax.grid(True, alpha=0.3)

t = np.arange(len(df))
log_prices = np.log(df["Avg_Close"])

# Lineární fit logaritmů
slope, intercept = np.polyfit(t, log_prices, 1)
exp_fit = np.exp(intercept + slope * t)

# Přepočet ročního trendu v %
annual_growth = (np.exp(slope * 12) - 1) * 100

ax.plot(
    df["Month_Date"],
    exp_fit,
    linestyle="--",
    color="#df0bdf",
    linewidth=2,
    label=f"Exponenciální fit (trend: {annual_growth:.1f} % / rok)",
)
ax.legend()






plt.tight_layout()
plt.show()
