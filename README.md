# RF Monitor CDMX

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=flat&logo=python&logoColor=white) ![RTL-SDR](https://img.shields.io/badge/RTL--SDR-RF%20monitor-orange?style=flat) ![License](https://img.shields.io/badge/License-MIT-green?style=flat)


Monitor de frecuencias de radiofrecuencia (RF) en Ciudad de Mexico con RTL-SDR Blog V3. Registra actividad en bandas, guarda logs CSV y genera un dashboard HTML simple.

## Hardware
- RTL-SDR Blog V3
- Antena incluida o antena discono
- Computadora con Linux (Arch Linux / Ubuntu)

## Software
- GQRX, SDR++, OP25 (para escuchar)
- rtl_sdr / rtl_power (para escaneo)
- Python 3 para logs y dashboard

## Uso
python rf_monitor.py --freq 146.52 --duration 60 --output log.csv
python rf_monitor.py --scan --band 118-137 --step 0.025 --output scan.csv
python dashboard.py --input scan.csv --output dashboard.html

## Bandas comunes a monitorear (solo escucha pasiva, legal)
- 118-137 MHz: Aviacion civil
- 146-148 MHz: Radioaficionados 2m
- 430-440 MHz: Radioaficionados 70cm
- 851-869 MHz: Trunking / servicios (solo escucha, sin transmitir)

## Nota legal
Este proyecto es solo para recepcion pasiva con RTL-SDR. No transmite. Respeta la legislacion mexicana de telecomunicaciones.

## Autor
Luis Angel Benitez Guadarrama - Ingenieria en Gestion de TI, UVEG
Proyecto personal 2025-actualidad, objetivo: primer feed activo Broadcastify para CDMX.

## Licencia
MIT