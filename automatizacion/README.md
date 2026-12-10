# Automatización

El pipeline se construirá de forma incremental.

## Módulo disponible: validación de guiones

`validate_short.py` comprueba que un manifiesto JSON tenga los campos mínimos, escenas completas y el formato vertical 1080 × 1920.

Ejemplo local:

```bash
python automatizacion/validate_short.py --manifest guiones/short-template/manifest.json
```

Esta validación no genera voz ni renderiza vídeo. Es un control previo para evitar paquetes incompletos.

## Módulo disponible: ElevenLabs TTS

Workflow: `.github/workflows/elevenlabs-voice.yml`

- Se ejecuta únicamente de forma manual desde GitHub Actions.
- Permite elegir entre Camilo y David.
- Recibe el texto del guion y genera un MP3.
- Guarda el MP3, el guion y los datos de generación como artifact durante 7 días.
- No publica contenido ni ejecuta generación automáticamente.
- Cada ejecución que llegue a la API consume créditos de ElevenLabs. No ejecutar para probar sin aprobar el gasto.

### Configuración necesaria (una sola vez)

1. En ElevenLabs, crear una API key con permiso de Text to Speech.
2. En GitHub, abrir **Settings → Secrets and variables → Actions → New repository secret**.
3. Crear el secreto con el nombre exacto `ELEVENLABS_API_KEY` y pegar allí la clave.
4. Nunca pegar la clave en el repositorio, en un guion ni en el chat.

### Cómo usarlo cuando quieras generar audio

1. Abrir **Actions → OniBlends - ElevenLabs TTS**.
2. Elegir Camilo o David.
3. Pegar el guion.
4. Pulsar **Run workflow**. Ese paso inicia la generación y consume créditos.
5. Descargar el artifact al terminar.

La integración queda preparada, pero no se ejecuta por sí sola. La clave API y la generación requieren una acción manual del usuario.

## Módulo disponible: resumen de analítica de Shorts

Script: `automatizacion/analyze_shorts.py`

- Lee el CSV `analitica/short-performance-template.csv`.
- Resume medianas y promedios de las métricas registradas para YouTube.
- Permite elegir una ventana por antigüedad del Short (por defecto, 7 días).
- No requiere librerías externas, credenciales ni conexión a cuentas.

Ejemplo:

```bash
python automatizacion/analyze_shorts.py --csv analitica/short-performance-template.csv --days 7
```

Los datos se copian manualmente desde YouTube Studio. El script no extrae estadísticas automáticamente. Con menos de cinco registros avisa que la muestra es pequeña.

## Próximas prioridades

1. montar visuales con FFmpeg;
2. generar y sincronizar subtítulos;
3. validar el MP4 y preparar el paquete de publicación.

GitHub Actions se usará para tareas puntuales dentro de sus límites gratuitos; no es un servidor permanente ni una GPU gratuita ilimitada.

Guardar credenciales en GitHub Actions Secrets cuando sean necesarias, nunca en archivos versionados.
