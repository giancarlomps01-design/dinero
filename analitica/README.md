# Analítica de Shorts — OniBlends

Registro propio y gratuito del rendimiento. No depende de Metricool, VidIQ ni de conexiones con Instagram/TikTok.

## Fuente principal

YouTube Studio: https://studio.youtube.com/

Para cada Short, registrar datos después de la publicación:

- **24–48 horas:** primera lectura, sin sacar conclusiones definitivas.
- **7 días:** comparación inicial entre publicaciones.
- **28 días:** lectura más estable del rendimiento.

Usar siempre ventanas equivalentes al comparar videos. Anotar la fecha y hora de extracción.

## Métricas que importan

- **Visualizaciones:** alcance registrado por YouTube; la definición de vistas de Shorts puede cambiar, por eso no usarla sola.
- **Visualizaciones interesadas (engaged views):** vistas que superaron los primeros segundos y continuaron mirando, según la definición vigente de YouTube.
- **Mostrado en el feed:** oportunidades de exposición en el feed de Shorts.
- **Se quedaron a mirar (%):** proporción que eligió mirar en vez de deslizar.
- **Duración media de visualización:** tiempo medio visto.
- **Porcentaje medio visto:** cuánto del Short se vio en promedio.
- **Me gusta, comentarios y compartidos:** señales de respuesta.
- **Suscriptores obtenidos:** conversión atribuida al contenido cuando Studio la muestra.

Registrar los valores tal como aparecen en Studio. Si una métrica no está disponible, dejar la celda vacía; no inventar ni estimar.

## Flujo de trabajo

1. Abrir YouTube Studio → Contenido → seleccionar el Short → Analytics.
2. Copiar las métricas en `short-performance-template.csv`.
3. Mantener una fila por video y por corte de medición. Usar `days_since_publish` para identificar la ventana (por ejemplo 2, 7 o 28).
4. Ejecutar el resumen local:
   `python automatizacion/analyze_shorts.py --csv analitica/short-performance-template.csv`
5. Registrar las conclusiones y la próxima prueba en `weekly-review-template.md`.

## Cómo interpretar sin engañarnos

- **Pocas personas se quedan a mirar:** probar otro primer segundo, promesa o imagen inicial.
- **Buen inicio y caída temprana:** revisar ritmo, claridad y progresión del relato.
- **Buena retención y compartidos:** identificar qué elemento merece una segunda pieza.
- **Muchas vistas pero pocos suscriptores:** revisar identidad, continuidad temática y cierre.
- **Pocas impresiones:** todavía puede faltar distribución o muestra; no concluir automáticamente que el tema es malo.

No hay umbrales universales. Comparar cada Short con la mediana de los Shorts propios de duración y temática parecidas. Con pocos videos, tratar los resultados como observaciones preliminares.

## Plantilla y privacidad

- `short-performance-template.csv`: registro numérico.
- `weekly-review-template.md`: decisiones editoriales semanales.

No incluir datos personales de espectadores. No guardar credenciales ni tokens. La publicación siempre requiere aprobación humana.
