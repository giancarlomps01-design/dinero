# Banco audiovisual — OniBlends

Biblioteca curada de recursos visuales y sonoros para Shorts. No es un volcado de descargas: cada recurso debe estar identificado, tener una fuente verificable y una condición de uso documentada.

## Categorías

- `gameplay/`: capturas propias, gameplay autorizado y material de juego con permiso verificable.
- `cinematicas/`: trailers, cinemáticas y material promocional. Tratar como protegido salvo permiso/licencia expresa.
- `imagenes/`: capturas, arte conceptual y fotografías con derechos claros.
- `graficos/`: fondos, texturas, overlays, partículas y transiciones.
- `audio/`: efectos y ambientes con licencia compatible.
- `pendiente-revision/`: recursos que todavía no se pueden usar.

Los binarios grandes no se guardan en GitHub. El repositorio conserva el inventario, la fuente y la licencia; los archivos se guardan en almacenamiento local organizado por categoría.

## Política de selección para monetización

La monetización se evalúa por publisher y por recurso. Una licencia de stock no concede derechos sobre personajes, música, logos o marcas que aparezcan en el recurso.

### Minecraft — permitido con condiciones

Las directrices oficiales permiten videos y streams de gameplay monetizados con anuncios si el contenido incorpora suficiente aporte original, se mantiene gratuito para ver y respeta las demás condiciones. No basta con poner un logo o overlays sobre gameplay ajeno. Para OniBlends, la narración original, análisis o explicación debe aportar valor real y estar ligada al material. Revisar las directrices antes de cada serie: https://www.minecraft.net/en-us/usage-guidelines

### Halo / títulos Microsoft — permitido con condiciones

Las Game Content Usage Rules permiten publicar contenido en YouTube/Twitch y participar en programas que generan ingresos por anuncios, dentro de sus reglas. No permiten usar los assets para promover un emprendimiento comercial fuera de esas excepciones. La música y los efectos del juego pueden tener derechos de terceros; la regla menciona específicamente Halo 3 como disponible para usos no lucrativos, por lo que NO se usará su soundtrack en contenido monetizado. Usar voz original/TTS y música con licencia independiente. https://www.xbox.com/en-us/developers/rules

### Fortnite / Epic — permitido con condiciones estrictas

La Fan Content Policy es para fan content personal/no comercial, con excepción expresa para monetizar videos web mediante anuncios si se cumplen todas las reglas. Exige no aparentar respaldo oficial y mostrar el descargo de responsabilidad indicado por Epic en conexión con el contenido. No usar logos como identidad de OniBlends ni vender contenido derivado. Revisar el texto vigente antes de producir: https://legal.epicgames.com/epicgames/fan-art-policy

### GTA / Rockstar — no aprobado para la estrategia monetizada actual

La política pública de Rockstar/Take-Two consultada describe su permiso general como no comercial y define no comercial como no ganar dinero con el metraje. No usar gameplay, trailers, cinemáticas, música ni assets de GTA en Shorts monetizados sin permiso escrito específico. Por eso GTA queda en estado `restricted` para esta biblioteca, aunque sea un tema popular. Consultar licencia individual: https://support.rockstargames.com/articles/7bNaeoMFTV0iUDGhStTXvz/policy-on-posting-copyrighted-rockstar-games-material

## Fuentes de stock para elementos complementarios

- Pexels: https://www.pexels.com/videos/ — licencia permite usos comerciales y modificaciones, sin atribución obligatoria. No implica derechos sobre marcas, logos, personas u obras de terceros que aparezcan. No redistribuir los archivos como stock. Licencia: https://www.pexels.com/license/
- Pixabay: https://pixabay.com/videos/ — la licencia permite usar y adaptar contenido gratis, sin atribución obligatoria, sujeto a usos prohibidos y derechos de terceros. Licencia: https://pixabay.com/service/license-summary/
- Wikimedia Commons: https://commons.wikimedia.org/ — revisar la licencia y atribución de cada archivo de forma individual.

## Protocolo obligatorio por recurso

1. Guardar el enlace exacto de la página original, no solamente el archivo descargado.
2. Registrar autor, título, fecha de descarga y licencia.
3. Guardar una copia o captura de la página de licencia cuando sea posible.
4. Revisar si aparecen marcas, personajes, obras protegidas o personas identificables.
5. Clasificar como `approved`, `restricted` o `pending_review`.
6. No usar en un Short hasta que el estado sea `approved` y la licencia cubra el uso previsto.

## Reglas

- No extraer clips de YouTube, Twitch u otras redes para reutilizarlos sin permiso.
- «Oficial», «sin copyright» o «gratis» en el título de un video no son prueba de licencia.
- No redistribuir archivos de stock sin transformar ni crear un repositorio público de los archivos.
- Para monetización, preferir capturas propias, licencias comerciales claras y recursos con procedencia verificable.
- Si hay dudas sobre derechos, no usar el recurso.

## Inventario

Completar `asset-inventory-template.csv` por cada recurso. Un mismo archivo puede tener varias restricciones; anotarlas en `rights_notes`.


## Primer lote curado — candidatos de stock (10/12/2026)

Estos son recursos concretos localizados para b-roll y motion graphics. Están en `pending_review`: la licencia de la plataforma permite uso comercial en términos generales, pero antes de incorporarlos a un video final hay que revisar el archivo descargado por marcas, logos, personas, arte de terceros y guardar evidencia de la licencia. No son gameplay de los juegos.

| Recurso | Uso propuesto | Ficha |
|---|---|---|
| Pexels: setup gaming neon, 17 s, 4K | apertura / b-roll | https://www.pexels.com/video/futuristic-gaming-setup-with-neon-lights-33074495/ |
| Pexels: setup gaming RGB, 15 s, 4K | ambiente gaming | https://www.pexels.com/video/futuristic-gaming-setup-with-rgb-lighting-33356256/ |
| Pexels: cubos neon futuristas, 10 s | transición / fondo | https://www.pexels.com/video/futuristic-abstract-neon-geometric-background-37034912/ |
| Pexels: setup gaming vertical, 26 s, 9:16 | b-roll vertical | https://www.pexels.com/video/colorful-modern-gaming-setup-with-neon-lights-38908776/ |
| Pexels: mouse y teclado neon, foto 6K | imagen de apoyo | https://www.pexels.com/photo/futuristic-gaming-mouse-on-neon-lit-desktop-28779690/ |
| Pixabay: overlay glitch, 1080p | transición | https://pixabay.com/videos/background-overlay-glitchy-glitch-333837/ |
| Pixabay: glitch vertical VHS, 1080x1920 | overlay | https://pixabay.com/videos/glitch-glitch-art-digital-glitch-303464/ |
| Pixabay: distorsión digital 4K | transición | https://pixabay.com/videos/glitch-distortion-digital-effect-227377/ |

## Estado de los universos de videojuegos

- **Minecraft:** gameplay propio puede monetizarse con anuncios si se incorpora suficiente contenido original y se siguen las directrices oficiales. Fuente: https://www.minecraft.net/en-us/usage-guidelines
- **Halo / Microsoft:** las reglas permiten participar en programas de anuncios de YouTube/Twitch para contenido elegible. No reutilizar soundtrack de Halo 3 en videos monetizados: la regla consultada lo limita a usos no lucrativos. Fuente: https://www.xbox.com/en-us/developers/rules
- **Fortnite / Epic:** la política de fan content permite monetizar videos web con anuncios como excepción, sujeto a condiciones y descargo de responsabilidad. Fuente: https://legal.epicgames.com/epicgames/fan-art-policy
- **GTA / Rockstar:** la política pública consultada describe el permiso general como no comercial. GTA queda restringido para videos monetizados sin permiso escrito específico. Fuente: https://support.rockstargames.com/articles/7bNaeoMFTV0iUDGhStTXvz/policy-on-posting-copyrighted-Rockstar-Games-material

YouTube también advierte que la monetización de gameplay depende de los derechos comerciales que otorgue cada publisher y que el gameplay prolongado sin aporte editorial puede no monetizarse: https://support.google.com/youtube/answer/138161
