"""
Moleiro: el mejor que se queda en casa — comparativa Mundial 2026 (v3, FBref)
-----------------------------------------------------------------------------
Cambios respecto a v2:
- norm() arregla la "i" sin punto turca (Yildiz ya empareja).
- Target "Pino" en vez de "Yeremy Pino" (grafia de FBref).
- Se anaden xG y xAG (rendimiento esperado) si FBref los trae.

Instalar:  pip install soccerdata   (ya hecho)
Ejecutar:  python comparativa_moleiro_fbref.py
"""

import unicodedata
from datetime import date

import pandas as pd
import soccerdata as sd

# ----------------------- Config -----------------------
SEASON = "2526"
LEAGUES = "Big 5 European Leagues Combined"  # mas rapido que las 5 por separado
TOURNAMENT_DATE = date(2026, 6, 11)

TARGETS = [
    "Moleiro",
    "Lamine Yamal",
    "Nico Williams",
    "Pino",            # antes "Yeremy Pino"; FBref usa otra grafia
    "Jesus Rodriguez",
    "Desire Doue",
    "Kenan Yildiz",    # la "i" sin punto ya se normaliza
]

MARKET_VALUES = {}  # opcional: {"Moleiro": 40, "Lamine Yamal": 200, ...} en millones EUR

OUTPUT_CSV = "comparativa_moleiro.csv"


# --------------------- Utilidades ---------------------
def norm(s):
    s = str(s).replace("\u0131", "i").replace("\u0130", "i")  # turco: i sin punto
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return s.lower().strip()


def find_col(cols, *needles):
    for c in cols:
        cl = str(c).lower()
        if all(n.lower() in cl for n in needles):
            return c
    return None


# ------------------------ Carga -----------------------
fbref = sd.FBref(leagues=LEAGUES, seasons=SEASON)
stats = fbref.read_player_season_stats(stat_type="standard").reset_index()
stats.columns = [
    "_".join(str(x) for x in c if x and str(x) != "") if isinstance(c, tuple) else c
    for c in stats.columns
]

col_player = "player" if "player" in stats.columns else find_col(stats.columns, "player")
col_team = "team" if "team" in stats.columns else find_col(stats.columns, "team")
col_min = find_col(stats.columns, "playing", "min")
col_gls = find_col(stats.columns, "performance", "gls")
col_ast = find_col(stats.columns, "performance", "ast")
col_xg = find_col(stats.columns, "expected", "xg")
col_xag = find_col(stats.columns, "expected", "xag")

# ------------------ Emparejar jugadores ---------------
stats["_norm"] = stats[col_player].map(norm)
rows = []
for t in TARGETS:
    hits = stats[stats["_norm"].str.contains(norm(t), na=False)]
    if hits.empty:
        print(f"  [aviso] sin coincidencia para: {t}")
        continue
    best = hits.sort_values(col_min, ascending=False).iloc[0]
    print(f"  ok: '{t}' -> {best[col_player]} ({best[col_team]})")
    rows.append({"target": t, **best.to_dict()})

m = pd.DataFrame(rows)

# ------------------- Montar tabla ---------------------
out = pd.DataFrame()
out["jugador"] = m[col_player]
out["club"] = m[col_team]
out["minutos"] = m[col_min]
out["goles"] = m[col_gls]
out["asistencias"] = m[col_ast]
out["G+A"] = out["goles"] + out["asistencias"]
out["G+A_por_90"] = (out["G+A"] * 90 / out["minutos"]).where(out["minutos"] > 0).round(2)

if col_xg and col_xag:
    out["xG"] = pd.to_numeric(m[col_xg], errors="coerce").round(2)
    out["xAG"] = pd.to_numeric(m[col_xag], errors="coerce").round(2)
    # diferencia goles reales vs esperados: + = rinde por encima de lo esperado
    out["dif_goles_vs_xG"] = (out["goles"] - out["xG"]).round(2)

if MARKET_VALUES:
    out["valor_mill_eur"] = m["target"].map(MARKET_VALUES)

# orden por produccion total (no por per-90), que es la lectura honesta y mas justa
out = out.sort_values("G+A", ascending=False)

print("\n=== COMPARATIVA (temporada actual, club) ===")
print(out.to_string(index=False))

out.to_csv(OUTPUT_CSV, index=False)
print(f"\nGuardado -> {OUTPUT_CSV}  (listo para Power BI)")