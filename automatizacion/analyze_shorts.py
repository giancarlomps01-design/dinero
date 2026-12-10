#!/usr/bin/env python3
"""Summarize OniBlends Shorts CSV data using only the Python standard library."""

import argparse
import csv
import statistics
from pathlib import Path

NUMERIC_FIELDS = {
    "visualizaciones": "Visualizaciones",
    "engaged_views": "Engaged views",
    "stayed_to_watch_pct": "Se quedaron a mirar (%)",
    "duracion_media_visualizacion_segundos": "Duración media (s)",
    "porcentaje_medio_visto": "Porcentaje medio visto (%)",
    "me_gusta": "Me gusta",
    "comentarios": "Comentarios",
    "compartidos": "Compartidos",
    "suscriptores_obtenidos": "Suscriptores obtenidos",
}


def number(value):
    if value is None or value.strip() == "":
        return None
    try:
        return float(value.strip().replace(",", "."))
    except ValueError:
        return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", default="analitica/short-performance-template.csv",
                        help="Ruta al CSV de métricas exportadas/cargadas manualmente")
    parser.add_argument("--days", type=int, default=7,
                        help="Ventana de antigüedad a resumir (default: 7)")
    args = parser.parse_args()

    path = Path(args.csv)
    if not path.exists():
        raise SystemExit(f"No existe el archivo: {path}")

    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))

    rows = [
        row for row in rows
        if number(row.get("days_since_publish")) is not None
        and int(number(row.get("days_since_publish"))) == args.days
        and (row.get("plataforma") or "").strip().lower() == "youtube"
    ]

    if not rows:
        print(f"No hay registros de YouTube con days_since_publish={args.days}.")
        print("Cargá los datos de YouTube Studio en el CSV y volvé a ejecutar.")
        return

    print(f"ONIBLENDS — RESUMEN A {args.days} DÍAS")
    print(f"Registros: {len(rows)}")
    if len(rows) < 5:
        print("Muestra pequeña: interpretar como orientación, no como tendencia.")

    for field, label in NUMERIC_FIELDS.items():
        values = [number(row.get(field)) for row in rows]
        values = [value for value in values if value is not None]
        if values:
            print(f"- {label}: mediana {statistics.median(values):.1f} | "
                  f"promedio {statistics.mean(values):.1f} | "
                  f"registros {len(values)}")

    ranked = []
    for row in rows:
        views = number(row.get("visualizaciones"))
        title = (row.get("titulo") or row.get("video_id") or "Sin título").strip()
        if views is not None:
            ranked.append((views, title))

    if ranked:
        print("\nVIDEOS CON MÁS VISUALIZACIONES EN ESTA VENTANA")
        for views, title in sorted(ranked, reverse=True)[:5]:
            print(f"- {title}: {views:.0f}")

    print("\nNota: comparar ventanas equivalentes y Shorts de duración/tema similares.")
    print("Este resumen no descarga datos ni se conecta a cuentas: usa el CSV local.")


if __name__ == "__main__":
    main()
