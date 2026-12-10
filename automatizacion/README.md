# Automatización

El pipeline se construirá de forma incremental.

## Módulo disponible: validación de guiones

`validate_short.py` comprueba que un manifiesto JSON tenga los campos mínimos, escenas completas y el formato vertical 1080 × 1920.

Ejemplo local:

```bash
python automatizacion/validate_short.py --manifest guiones/short-template/manifest.json
```

Esta validación no genera voz ni renderiza vídeo. Es un control previo para evitar paquetes incompletos.

## Próximas prioridades

1. preparar voz TTS;
2. montar visuales con FFmpeg;
3. generar y sincronizar subtítulos;
4. validar el MP4 y preparar el paquete de publicación.

GitHub Actions se usará para tareas puntuales dentro de sus límites gratuitos; no es un servidor permanente ni una GPU gratuita ilimitada.

Guardar credenciales en GitHub Actions Secrets cuando sean necesarias, nunca en archivos versionados.
