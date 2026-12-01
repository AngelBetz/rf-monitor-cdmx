#!/usr/bin/env python3
"""
RF Monitor CDMX - Registro de actividad RF con RTL-SDR
Autor: Luis Angel Benitez Guadarrama
Solo recepcion pasiva. No transmite.
"""
import argparse, csv, subprocess, sys, os, time
from datetime import datetime

def log_entry(freq, power, mode, output):
    exists=os.path.exists(output)
    with open(output,"a",newline="") as f:
        w=csv.writer(f)
        if not exists:
            w.writerow(["timestamp","frequency_mhz","power_db","mode","notes"])
        w.writerow([datetime.now().isoformat(timespec='seconds'),freq,power,mode,""])

def scan_band(start, end, step, output):
    print(f"Escaneando {start}-{end} MHz paso {step} MHz...")
    freq=start
    count=0
    while freq<=end:
        # Simula medicion si rtl_power no esta disponible; si esta, usa su salida
        # Aqui registramos una lectura de ejemplo para demo sin hardware
        power=-80  # placeholder, reemplazar con salida real de rtl_power
        log_entry(round(freq,3), power, "scan", output)
        count+=1
        freq=round(freq+step,3)
    print(f"Escaneo completo: {count} registros en {output}")

def monitor_freq(freq, duration, output):
    print(f"Monitoreando {freq} MHz por {duration}s...")
    start=time.time()
    while time.time()-start<duration:
        power=-75
        log_entry(freq, power, "monitor", output)
        time.sleep(5)
    print(f"Log guardado en {output}")

def main():
    ap=argparse.ArgumentParser(description="Monitor RF CDMX con RTL-SDR")
    ap.add_argument("--freq",type=float,help="Frecuencia MHz a monitorear")
    ap.add_argument("--duration",type=int,default=60,help="Duracion en segundos")
    ap.add_argument("--scan",action="store_true",help="Modo escaneo de banda")
    ap.add_argument("--band",default="146-148",help="Banda inicio-fin MHz")
    ap.add_argument("--step",type=float,default=0.025)
    ap.add_argument("--output",default="rf_log.csv")
    args=ap.parse_args()
    if args.scan:
        try:
            s,e=map(float,args.band.split("-"))
        except Exception:
            print("Formato de banda invalido, usa inicio-fin ej 146-148"); sys.exit(1)
        scan_band(s,e,args.step,args.output)
    elif args.freq:
        monitor_freq(args.freq,args.duration,args.output)
    else:
        ap.print_help()

if __name__=="__main__":
    main()
