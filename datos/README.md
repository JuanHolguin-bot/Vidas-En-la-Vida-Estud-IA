# Datos del Data Tank

Todos los datos son abiertos y reales. Se descargaron el 4 de diciembre de 2026 y se limpiaron para el taller (nombres unificados, tildes corregidas, columnas en español). Las tarjetas de cada encargo, en la carpeta `encargos/`, tienen el diccionario completo.

| Carpeta | Archivos | Fuente original |
|---|---|---|
| `aire/` | `aire_pm25_diario.csv`, `aire_pm25_horario.csv`, `estaciones.csv` | SIATA – Área Metropolitana del Valle de Aburrá. PM2.5 horario de la red de calidad del aire, julio 2023 – julio 2024 (`siata.gov.co/EntregaData1/Datos_SIATA_Aire_pm25.json`). Solo datos válidos. |
| `metro/` | `metro_pasajeros_mensual.csv` | MEData – Alcaldía de Medellín, "Pasajeros movilizados mensual Metro de Medellín", 2011–2020. |
| `vias/` | `vias_incidentes_2015_2019.csv`, `vias_incidentes_2019.csv`, `vias_resumen_mensual_2015_2019.csv` | MEData – Alcaldía de Medellín, Secretaría de Movilidad, "Incidentes viales". |
| `saber11/` | `saber11_medellin_2022.csv`, `saber11_medellin_2022_muestra10k.csv` | ICFES, "Resultados únicos Saber 11" (datos.gov.co, `kgxf-xxbe`), colegios de Medellín, periodo 2022-2. Datos anónimos; se reemplazó la fecha de nacimiento por la edad. |

**Uso:** con fines educativos. Si publicas resultados, cita la fuente original.
