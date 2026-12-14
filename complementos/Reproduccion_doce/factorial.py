"""Indicadores del factorial escalar a partir de los días reconstruidos por reproducir.py."""
import argparse
from itertools import combinations, product
from pathlib import Path

import pandas as pd

TIE_TOL = 1e-12  # µg/m³, criterio de empate entre receptores de la sección 6.6.3
POINTS = ["Los Bronces", "Piedra Carvajal", "Sulfatos", "La Paloma"]
TEMP = ["T_MINUS", "T_PLUS"]
WIND = ["WS_MINUS", "WS_PLUS"]
COMBINED = [f"{t}_{w}" for t, w in product(TEMP, WIND)]
SCALAR = ["BASE", *TEMP, *WIND, *COMBINED]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("diarios", type=Path, help="Diarios_cuatro_receptores.csv.gz")
    parser.add_argument("salida", type=Path, help="Directorio nuevo para los indicadores")
    parser.add_argument("--normalizados", type=Path, help="Tabla diaria de MP10 generada por normalizacion_mp10.py")
    args = parser.parse_args()
    keys = ["season", "pollutant", "receptor", "civil"]
    daily = pd.read_csv(args.diarios, usecols=keys + SCALAR).set_index(keys).sort_index()
    if not daily.index.is_unique or daily.isna().any().any():
        raise ValueError("Se requieren medias completas y claves únicas por día.")
    expected = list(product(["VERANO", "INVIERNO"], ["MP10", "MP25"]))
    if set(daily.index.droplevel(["receptor", "civil"])) != set(expected):
        raise ValueError("Se requieren las dos temporadas y las dos fracciones.")

    means, selection, interaction, orders = [], [], [], []
    for season, pollutant in expected:
        group = daily.loc[(season, pollutant)]
        count = 86 if season == "VERANO" else 90
        if set(group.index.get_level_values("receptor")) != set(POINTS):
            raise ValueError("La tabla no contiene los cuatro receptores esperados.")
        calendar = group.loc[POINTS[0]].index
        if len(calendar) != count or any(not group.loc[r].index.equals(calendar) for r in POINTS):
            raise ValueError("Se requieren las mismas fechas completas en los cuatro receptores.")
        for receptor in POINTS:
            series = group.loc[receptor]
            averages = series.mean()
            key = dict(temporada=season, fraccion=pollutant, receptor=receptor)
            for scenario, value in averages.items():
                means.append(dict(**key, escenario=scenario, media=value,
                                  cambio_pct=100*(value/averages.BASE-1)))
            day, peak_scenario = series.stack().idxmax()
            peak = series.at[day, peak_scenario]
            base = series.at[day, "BASE"]
            selection.append(dict(**key, dias=count, media_BASE=averages.BASE,
                                  escenario_media=averages.idxmax(), mayor_media=averages.max(),
                                  escenario_dia=peak_scenario, fecha=day, maximo_diario=peak,
                                  BASE_misma_fecha=base, cambio_diario_pct=100*(peak/base-1),
                                  abatimiento_equivalente_WS_MINUS_pct=100-7*averages.WS_MINUS/averages.BASE))
            for t, w in product(TEMP, WIND):
                scenario = f"{t}_{w}"
                delta = averages[scenario] - averages[t] - averages[w] + averages.BASE
                interaction.append(dict(**key, escenario=scenario, diferencia=delta,
                                        puntos_porcentuales_BASE=100*delta/averages.BASE))
        for a, b in combinations(POINTS, 2):
            gap = group.loc[a] - group.loc[b]
            for scenario in SCALAR[1:]:
                tied = gap.BASE.abs().le(TIE_TOL) | gap[scenario].abs().le(TIE_TOL)
                inverted = (gap[scenario] * gap.BASE < 0) & ~tied
                orders.append(dict(temporada=season, fraccion=pollutant, receptor_a=a,
                                   receptor_b=b, escenario=scenario,
                                   invierte_media=bool(gap[scenario].mean()*gap.BASE.mean()<0),
                                   dias_invertidos=int(inverted.sum()), dias_empatados=int(tied.sum())))
    tables = [("Medias", means), ("Seleccion", selection),
              ("Interacciones", interaction), ("Orden", orders)]
    if args.normalizados:
        index = ["season", "receptor", "civil"]
        normalized = pd.read_csv(args.normalizados, usecols=index + SCALAR).set_index(index).sort_index()
        ambient = daily.xs("MP10", level="pollutant").sort_index()
        if not normalized.index.equals(ambient.index) or normalized.isna().any().any():
            raise ValueError("Las fechas y los receptores del MP10 normalizado deben coincidir.")
        counts = []
        for row in selection:
            if row["fraccion"] == "MP10":
                key = (row["temporada"], row["receptor"])
                for scenario in dict.fromkeys(["BASE", row["escenario_media"], row["escenario_dia"]]):
                    counts.append(dict(site=key[1], season=key[0], scenario=scenario,
                                       n=row["dias"], OMS=int((ambient.loc[key, scenario]>45).sum()),
                                       Chile=int((normalized.loc[key, scenario]>130).sum())))
        tables.append(("Recuentos_MP10", counts))
    args.salida.mkdir(parents=True, exist_ok=False)
    for name, rows in tables:
        pd.DataFrame(rows).to_csv(args.salida/f"{name}.csv", index=False, lineterminator="\n")


if __name__ == "__main__":
    main()
