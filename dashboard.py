#!/usr/bin/env python3
import argparse, csv, collections
from datetime import datetime

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--input",required=True)
    ap.add_argument("--output",default="dashboard.html")
    args=ap.parse_args()
    rows=list(csv.DictReader(open(args.input)))
    freqs=collections.Counter(r["frequency_mhz"] for r in rows)
    html=f"""<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><title>RF Monitor CDMX</title>
<style>body{{font-family:system-ui;background:#111827;color:#e5e7eb;padding:2rem}}table{{border-collapse:collapse}}th,td{{border:1px solid #374151;padding:.4rem}}</style></head>
<body><h1>RF Monitor CDMX</h1><p>Registros: {len(rows)} | Generado: {datetime.now().isoformat(timespec='seconds')}</p>
<h2>Frecuencias registradas</h2><table><tr><th>Frecuencia MHz</th><th>Registros</th></tr>
"""
    for f,c in freqs.most_common(20):
        html+=f"<tr><td>{f}</td><td>{c}</td></tr>"
    html+="</table><p>Proyecto: Luis Angel Benitez Guadarrama - RTL-SDR</p></body></html>"
    open(args.output,"w").write(html)
    print(f"Dashboard: {args.output}")

if __name__=="__main__":
    main()
