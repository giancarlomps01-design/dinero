# Automatización

El pipeline se construirá de forma incremental.

Prioridades:
1. validar guiones, metadatos y configuración;
2. preparar voz TTS;
3. montar con FFmpeg;
4. generar subtítulos;
5. validar el MP4 y preparar el paquete de publicación.

GitHub Actions se usará para tareas puntuales dentro de sus límites gratuitos; no es un servidor permanente ni una GPU gratuita ilimitada.

Guardar credenciales en GitHub Actions Secrets cuando sean necesarias, nunca en archivos versionados.
