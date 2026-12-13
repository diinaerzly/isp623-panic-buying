ISP623 Panic Buying ABM - report charts (final)
Data: expA.csv, expB.csv, expC.csv, expD.csv (NetLogo 7.0.4), 50 runs per setting.
figA-figD: 300 dpi PNGs for the report.
summary_A-D.csv: n, mean, SD and 95% CI half-width (1.96*SD/sqrt(n)) per setting.
To recreate: pip install pandas numpy matplotlib, then run from the repo root:
  python make_charts.py Results Charts
