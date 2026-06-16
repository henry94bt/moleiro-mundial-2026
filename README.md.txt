# ⚽ El mejor que se queda en casa

> Análisis de datos sobre Alberto Moleiro y los jóvenes extremos y mediapuntas
> que sí fueron convocados al Mundial 2026. Pipeline en Python + dashboard en Power BI.

![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![Power BI](https://img.shields.io/badge/Power%20BI-dashboard-F2C811?logo=powerbi&logoColor=black)
![Fuente](https://img.shields.io/badge/datos-FBref%20vía%20soccerdata-D85A30)

## El proyecto

España empató 0-0 con Cabo Verde en su debut en el Mundial 2026 y De la Fuente
habló de falta de "faceta finalizadora". Mientras tanto, uno de los jóvenes
atacantes más productores de la temporada se quedó fuera de la lista: **Alberto
Moleiro**.

Este proyecto no defiende una opinión, plantea una pregunta con datos:
**¿dónde encaja Moleiro entre los jóvenes ofensivos que sí van al Mundial?**

![Dashboard](dashboard.png)

## El hallazgo

En este grupo de jóvenes extremos y mediapuntas, Moleiro es **tercero en
acciones de gol (15: 10 goles + 5 asistencias)**, por detrás solo de Lamine
Yamal —una anomalía generacional— y Kenan Yıldız. Y por delante de **los tres
españoles de su perfil convocados** por De la Fuente: Nico Williams, Jesús
Rodríguez y Yeremi Pino. Además, lo logra siendo **el que más minutos juega** del
grupo, lo que da más valor a su ritmo sostenido.

> Los datos no eligen convocatorias ni lo pretenden. Pero abren debates.

## Cómo está hecho

1. **Extracción** (Python): `comparativa_moleiro_fbref.py` saca la producción en
   club de la temporada 2025/26 desde **FBref** usando la librería `soccerdata`.
2. **Datos**: se exportan a `comparativa_moleiro.csv`.
3. **Visualización**: dashboard de una página en **Power BI** (tarjetas, barras
   de G+A, dispersión minutos vs ritmo y tabla con formato condicional).

## Reproducir

```bash
pip install soccerdata
python comparativa_moleiro_fbref.py
```

Genera `comparativa_moleiro.csv`, que alimenta el dashboard.

## Estructura