# Tracker de Pick-up · Stay U-nique

Dashboard de pick-up de GBV y ocupación por mercado, barrio y tipología.

## Qué muestra

1. **Pick-up GBV**: curva de cartera (OTB) del mes de estancia elegido, en GBV o en ocupación. Se pueden añadir el año pasado al mismo día, el cierre del año pasado, la proyección de cierre y el avance de la meta. Incluye la tabla por mes de estancia y el mapa de calor de pick-up a 40 semanas.
2. **Ocupación semanal**: ocupación en cartera de domingo a sábado para las próximas 40 semanas.
3. **Alertas de acción**: ocupación vs meta por semana, códigos de acción y reservas nuevas lejanas.

Filtros: país, comunidad/región, ciudad, barrio (Barcelona, Málaga y Sevilla), tipología y ventana de pick-up (ayer, 3 días o 7 días).

**Pick-up** = GBV en cartera en el corte de hoy − GBV en cartera en el corte anterior, para el mismo periodo de estancia, neto de cancelaciones. El año pasado se compara a −364 días.

## Datos

Las reservas son **simuladas** (corte fijo al 12 de octubre de 2026). Barcelona usa los nombres y habitaciones reales de las unidades; el resto de mercados es ilustrativo.

## Cómo correrlo en local

```
pip install -r requirements.txt
streamlit run app.py
```

## Estructura

- `app.py`: página de Streamlit que carga el dashboard.
- `web/tracker_pickup.html`: el dashboard (HTML, CSS y JavaScript).
- `requirements.txt`: dependencias.
