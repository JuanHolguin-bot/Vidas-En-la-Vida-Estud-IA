Qué predice	La proporción de incidentes con gravedad "Con muertos" para una combinación de clase de incidente, mes y año. No predice sobre incidentes individuales.
Tipo de modelo	Regresión logística binomial (con conteos como pesos). Línea de partida: tabla de proporciones por clase. (Planeado, no ejecutado.)
Datos de entrenamiento	vias_resumen_mensual_2015_2019 (Google Sheets), rango A1:F668, es decir 667 filas de datos más el encabezado. Periodo según el nombre del archivo: 2015 a 2019. Solo se revisaron directamente las filas hasta noviembre de 2016. PENDIENTE: confirmar periodo completo y filas usadas tras la limpieza.
Datos de prueba	PENDIENTE. Propuesta: separación temporal (entrenar con 2015 a 2018 y probar con 2019), no aleatoria, para evitar que meses vecinos se filtren entre entrenamiento y prueba.
Métrica	PENDIENTE. Propuesta: error absoluto medio (MAE) de la proporción mensual de muertos por clase, y AUC si se modela a nivel de incidente.
Comparado con	PENDIENTE. Líneas base propuestas: (1) proporción global constante; (2) proporción histórica por clase de incidente.
Qué contienen los datos

Cada fila es un conteo mensual por clase de incidente y gravedad, no un incidente individual.

fecha: primer día del mes.
anio, mes: derivados de fecha.
clase_incidente: Atropello, Caída de ocupante, Choque, Incendio, Otro, Volcamiento.
gravedad: Con muertos, Con heridos, Solo daños.
incidentes: número de incidentes de esa combinación.

Las combinaciones ausentes se interpretan como cero.

Para qué sirve
Comparar qué clases de incidente tienen mayor proporción de casos con muertos.
Ver si esa proporción cambia entre meses o años.
Servir como referencia descriptiva para priorizar preguntas de análisis.
Para qué NO debe usarse
No sirve para decidir sobre una persona, un conductor, un vehículo o un tramo concreto.
No prueba causas: una diferencia entre clases no explica por qué ocurre.
No permite hablar de hora ni de lugar: los datos no tienen esas columnas. Cualquier afirmación sobre horas pico, barrios o vías no está respaldada por este archivo.
No debe usarse para estimar el riesgo individual de una persona que viaja o camina por la ciudad.
Limitaciones conocidas
Sin hora ni lugar. El modelo pedido originalmente (clase, hora y lugar) no se puede construir con este archivo. Haría falta la base a nivel de incidente.
Datos agregados. Se pierde la variación dentro de cada mes y no hay información de cada caso.
Eventos raros. Las muertes son pocas por celda (a menudo entre 1 y 20 al mes), por lo que las proporciones mensuales son ruidosas, sobre todo en clases como Caída de ocupante, Volcamiento e Incendio.
Clases con muy pocos casos. "Incendio" aparece en pocos meses con 1 o 2 incidentes; sus proporciones no son estables.
Definición de gravedad no confirmada. Parece que cada incidente cuenta en una sola categoría (probablemente la más alta), pero hay que verificarlo en la documentación de la fuente.
Posibles cambios de registro. Variaciones entre años pueden reflejar cambios en cómo se registran los incidentes y no cambios reales. PENDIENTE de revisar.
Periodos atípicos. PENDIENTE: revisar si hay meses fuera de patrón en 2015 a 2019 (por ejemplo, filas faltantes o picos).
Cómo usamos la IA
Qué hizo Claude: leyó la hoja mediante el conector de Google Drive, explicó las columnas, propuso las fórmulas de SUMIFS para calcular el porcentaje de incidentes con muertos por clase, señaló que el archivo no tiene hora ni lugar, y redactó este borrador de ficha.
