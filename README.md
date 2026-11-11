# Revenue Dashboard · Stay U-nique

Dashboard de revenue de Stay U-nique: pick-up de GBV, ocupación, canales y alertas por mercado, barrio y tipología.

## Qué muestra

Se abre en una portada con el índice. Desde ahí, una barra lateral fija (que se puede esconder) permite navegar entre las páginas:

1. **Home** (en prueba), con los filtros del GBV Tracker y dos pestañas: **Resumen de cartera** (atajos que se renuevan con la fecha —mes actual, próximo, actual + siguiente, últimos 3— o rango Desde/Hasta con meses pasados; gráficos por día, semana o mes; tarjetas de acción; GBV, ocupación, ADR, RevPAR y bloqueos vs año pasado al mismo día y vs cierre del año pasado; gráficos por noche; resumen por mercado; semanas críticas y mayores movimientos) y **Presentación de resultados** (formato de la hoja Cartera: meses con atajos que se renuevan —anterior + actual + siguiente, actual, próximo, últimos 3— o rango Desde/Hasta con meses pasados; Revenue, ocupación, ADR y RevPAR vs semana pasada (LW), columnas opcionales de año pasado y metas por mercado y edificio, cargadas pegando filas o escribiéndolas en la tabla; filas Mercado › Edificio › Tipología › Unidad).
2. **GBV Tracker**: métricas GBV, ocupación y ADR. La ocupación se calcula sobre noches disponibles (capacidad menos bloqueos de propietario, mantenimiento y otros). Tarjeta de disponibilidad real (noches libres, bloqueos por tipo). Curva de pick-up por mes de estancia con año pasado, cierre, proyección y meta (línea fija), con barras de noches bloqueadas por día del mes (por tipo), tabla por mes con noches bloqueadas (desglose por tipo al pasar el mouse) y noches libres, y mapas de calor de pick-up (GBV, OCC o ADR) y ocupación a 40 semanas, con vista Tipología › Edificio o Barrio › Tipología.
3. **Channel Distribution** (modelo), con dos pestañas: **Distribución por canal** y **Calculadora de paridad** (comisión, markup y promociones por OTA). La distribución usa los filtros del GBV Tracker. Periodo de estancia (próximos 30 o 90 días, o un mes). Mix de GBV por canal hoy vs año pasado al mismo día, rendimiento por canal (reservas, noches, GBV, participación, ADR bruto, comisión, ADR neto, antelación, estancia media, cancelación), mix por mes de estancia, composición del GBV (donas por tipología y por ciudad o barrio, para todos o un canal), pick-up por canal con el detalle de las reservas que entraron, y comisiones editables. Canal y comisiones simulados.
4. **Action Alerts**, con dos pestañas:
   - **Ocupación vs meta**: usa los mismos filtros del GBV Tracker. Metas base por semana (entre semana y fin de semana) más un ajuste por ciudad y tipología. Escala de señales explicada (▼▼ Bajar mucho … ▲▲ Subir mucho), lista "Qué hacer primero" con los rangos fuera de meta, matriz de señales por semana (todas las noches, entre semana o fin de semana) y reservas nuevas lejanas (filtro por mes de check-in y orden por check-in, creación, GBV o antelación). Desde una prioridad o una señal se salta a Rate Monitoring filtrado y enfocado en esas fechas; en foco, la tarifa sugerida sigue la señal de ocupación de cada semana.
   - **Rate Monitoring** (modelo), ordenado para actuar: guía de uso, acciones sugeridas, cola de cambios, calendario, gráfico y fechas fijas. tarifa ofertada hoy en noches libres vs la tarifa a la que se ofertó la misma noche el año pasado (mismo día de la semana, o misma fecha en las fechas fijas). Referencia "Histórico de tarifas" (requiere snapshots diarios, aún no existen) o "Solo reservas". El calendario y las acciones se agrupan por ciudad y tipología o por edificio y BR; con edificio y BR se ve primero el edificio y al abrirlo sus tipologías (solo si hay más de una seleccionada). El calendario compara contra el año pasado, el precio más alto alcanzado (historial propio o reserva del año pasado) o el mercado. Mercado de AirROI en prueba (nuestra tarifa es neta por noche). Huecos de estancia mínima, acciones por unidad y noche o por grupo y rango, y cola de cambios (CSV; envío a PriceLabs pendiente).

Los filtros del GBV Tracker (país, región, ciudad, barrio, tipología, edificio y unidad con buscador, y ventana de pick-up) están en una barra fija arriba de la página y aplican también a Ocupación vs meta y Channel Distribution. Rate Monitoring tiene sus propios filtros (país, ciudad, barrio, tipología, edificio, unidad, horizonte y referencia). Home también usa los filtros del GBV Tracker. Cada sección se puede ocultar y volver a abrir.

**Pick-up** = GBV en cartera en el corte de hoy − GBV en cartera en el corte anterior, para el mismo periodo de estancia, neto de cancelaciones. El año pasado se compara a −364 días.

## Datos

Las reservas, los bloqueos y las tarifas publicadas son **simulados** (corte fijo al 12 de octubre de 2026). Barcelona usa los nombres y habitaciones reales de las unidades; el resto de mercados es ilustrativo.

## Cómo correrlo en local

```
pip install -r requirements.txt
streamlit run app.py
```

## Estructura

- `app.py`: página de Streamlit que carga el dashboard.
- `web/dashboard.html`: el dashboard (HTML, CSS y JavaScript).
- `web/calculadora_paridad.html`: la calculadora de paridad de tarifas; `app.py` la inserta en Channel Distribution.
- `requirements.txt`: dependencias.
