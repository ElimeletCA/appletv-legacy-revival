# M2 · Aplicaciones nativas y reutilización de PlexATV3

1 de diciembre de 2026 · A1427 / AppleTV3,1 / J33AP / 12H1006

## 1. PlexATV3 y contrato de una aplicación

Se revisó `v1.3.0`, commit `cc928765034edac85797d74e46c012eaad196039`. El código, y los resultados que declara su autor, son **CONFIRMADO-FUENTE** para la familia indicada. El A1427 del propietario conserva el firmware original y permanece sin pruebas nuevas.

| Pieza revisada | Aprovechamiento |
| --- | --- |
| `Kit/Core/PXBackRow.h` | Firmas y acciones IR observadas por el upstream. Las firmas privadas se mantienen ligadas a la revisión |
| `Kit/Core/PXRuntime.h/.m` | Resolución Objective-C, subclases en runtime y estado asociado. Evita depender de símbolos BackRow externos |
| `Kit/Core/PXKit.h` | Prefijo `LK` para convivir con PlexATV3 en el proceso compartido. Identificación del bundle mediante una clase marcador |
| `Kit/UI/PXScreen.h/.m` | Host BackRow con árbol CALayer y eventos de pulsación, layout, foco y stack. Es la única pieza de UI reutilizada ahora |
| `Kit/UI` restante | Listas y filas, botones, pestañas, capas ambientales y de superposición, caché de imágenes. Candidatos para una iteración que necesite más UI |
| `App/Core/PXAppliance.m`, `Info.plist` | Referencia del ciclo de vida, categoría, clase principal, lanzamiento, icono y contrato del cargador |
| `PXHomeScreen`, `PXSearchScreen`, `PXPlayerScreen` | Composición de pantallas y controles, búsqueda asíncrona con descarte de resultados obsoletos, AVPlayer y AVPlayerLayer. El código de red, búsqueda Plex, autenticación, subtítulos y adaptación quedan fuera del build |
| `Makefile`, `docs/PARITY.md` | Target, enlace, firma, límites TLS y alcance de reproducción directa declarados por el autor |

El upstream usa `NSPrincipalClass` y registra una clase que se deriva de `BRBaseAppliance` o `BRAppliance` en runtime. El cargador descubre el bundle y llama a la entrada de catálogo, incluyendo la opción `rootController`. El host `BRController` recibe el mando como eventos BackRow y gestiona la transición. El código de aplicación y el cargador son piezas independientes. El constructor del bundle no instala un cargador.

El icono propio se genera en PNG y se incluye como recurso. El upstream informa que ciertos tiles obtienen su icono de una caché de Lowtide y que servirlo por file URL puede dejar el tile negro. La representación en el menú requiere prueba física. M2 deja esa caché fuera del código de la PoC y evita introducir una escritura persistente por un elemento visual.

[Fuente fijada](https://github.com/huguesdelamure/PlexATV3/tree/cc928765034edac85797d74e46c012eaad196039) · [Avisos de terceros](../THIRD_PARTY_NOTICES.md)

## 2. Contraste binario y toolchain

**CONFIRMADO-FIRMWARE.** `/usr/lib/dyld` y Lowtide son ARMv7, con mínimo 8.4 en sus encabezados. Lowtide contiene cadenas terminadas en NUL para `BRController`, `BRBaseAppliance`, `BRAppliance`, `BRApplianceCategory` y selectores de entrada, layout, eventos y ciclo de vida. La tabla `LC_SYMTAB` de Lowtide no contiene símbolos de clase para esos cuatro nombres exactos. El resultado es coherente con la resolución por runtime. No verifica tipo, visibilidad en tiempo de ejecución ni compatibilidad de cada llamada privada.

**CONFIRMADO-FUENTE.** El Makefile de PlexATV3 usa Clang, iPhoneOS8.4.sdk, ld64-242, target `armv7-apple-ios8.0`, `-bundle`, ARC al compilar y firma ad hoc con ldid. El mínimo 8.0 es compatible en principio con la versión de sistema reportada. El autor atribuye fallos con dyld iOS 8 a salidas de enlazadores nuevos. Esta ejecución no hizo una prueba comparativa de enlazado.

**BLOQUEADO para el enlace local.** Windows permite leer el Mach-O y preparar recursos, código, comprobaciones y receta. El Clang ARMv7 ya verificado en M1 no resuelve la ausencia del SDK legítimo, el enlazador histórico y su entorno de ejecución. No se empleó el MacBook en M2. El siguiente resultado medible es un `MH_BUNDLE` firmado estructuralmente y aceptado por el verificador de load commands. [Evidencia binaria](../firmware/metadata/12H1006-m2.json) · [Receta Mac](../docs/m2-build-macos.md)

## 3. Legacy Revival

El código implementa una pantalla con tres muestras en el bundle: 480p, 720p y 1080p, con identificador propio `org.appletvlegacyrevival.frontrow.appliance`. El host del Kit traduce el mando, el núcleo C existente maneja posición y estado, y la aplicación usa `AVPlayer` y `AVPlayerLayer` con URL de archivo. Los botones de selección, pausa y Menú permiten volver de reproducción a detalle y luego al catálogo. Se libera el reproductor al terminar, regresar o cerrar. La única llamada opcional al log del Kit durante uso normal proviene del manejo de excepciones del host.

**VALIDADO-OFFLINE** para sintaxis de shell, plist y formato/dimensiones del PNG. Los medios y la lógica C conservan su evidencia de M1. El código Objective-C está escrito. La compilación contra iOS 8.4, el enlace y el resultado en pantalla permanecen pendientes. El diseño selecciona fuentes locales y no requiere Plex, Jellyfin, PC ni VPS.

## 4. Firmware original

Los `.appliance` integrados son descriptores de apps del sistema. `AugmentedPartners.plist` identifica los socios locales `itms` y `apollo`. Se observan en Lowtide `URLBag`, `menuIconURL`, `AddSite` y `ATVAppViewController`. El XSD exacto define vistas de búsqueda y `videoPlayer`, `httpFileVideoAsset` y `httpLiveStreamingVideoAsset`. El servicio `profiled` y una referencia a `MCProfileConnection` acreditan infraestructura de perfiles. No se ha identificado un tipo de perfil de usuario ni una interfaz soportada que registre un bundle arbitrario o una aplicación remota propia y persistente en 12H1006.

La evidencia es suficiente para probar el runtime XML una vez identificado un anfitrión legítimo. Es insuficiente para afirmar que 12H1006 permite instalar la aplicación o que todas las vías de stock son imposibles. El orden permanece stock, XML en stock, candidato nativo. [Datos extraídos](../firmware/metadata/12H1006-m2.json) · [Matriz](../DECISIONS.md)

## 5. YouTubeATV

El framework es una imagen ARMv7 del caché de dyld con recursos de localización independientes. El contraste focalizado encontró clases de búsqueda (`YTSearchRequest`, `YTSearchSuggestionsRequest`, `YTSearchVideoDataSource`), modelos de vídeo y feeds, carga de imágenes, subtítulos, configuración web, solicitudes XML y autenticación de cuenta y dispositivo. Lowtide enlaza el framework. El inventario de dependencias directas registra WebKit, CFNetwork, ImageIO, Celestial, Security y Foundation. En esa lista no aparecen JavaScriptCore ni AVFoundation. Una dependencia de WebKit no acredita un navegador embebible expuesto al catálogo. El conjunto de símbolos consultado tampoco acredita uso directo de `WKWebView` o AVPlayer en YouTubeATV. Lowtide y AVFoundation sí son bases independientes para reproducción de muestras locales.

El valor práctico del código histórico es arquitectónico: separar consulta, modelos, miniaturas y reproducción. Para una app nueva, la Data API oficial cubre búsqueda y metadatos. La prueba de reproducción debe usar un IFrame oficial en un entorno que soporte HTML5, `postMessage`, identidad, TLS y las políticas del proveedor. El motor JS del XML no acredita esas capacidades. Tampoco lo acredita que WebKit aparezca en el caché. [Datos de símbolos](../firmware/metadata/12H1006-m2.json) · [IFrame oficial](https://developers.google.com/youtube/iframe_api_reference) · [Requisitos de YouTube](https://developers.google.com/youtube/terms/required-minimum-functionality)

## 6. Extensibilidad documentada

| Referencia | Evidencia para A1427 / 12H1006 | Qué falta para aprobarla |
| --- | --- | --- |
| Legacy iOS Kit | Su documentación Apple TV 2 and 3 identifica AppleTV3,1 y cita 12H1006 en su alcance. Indica hardware auxiliar para el A1427 | Evidencia de que un cargador separado acepta la appliance en nuestra unidad y funciona después del reinicio |
| Blackb0x | Declara A1427 de la familia 8.4.x y persistencia, pero la revisión consultada antecede al build exacto | Confirmación específica de 12H1006 y del cargador |
| Blackb0x-- | Declara A1427 y persistencia, contiene metadatos para 12H1006 y describe recuperación de soporte de appliances. Su documentación distingue hardware auxiliar en 3,1 del 3,2 | Evidencia de extremo a extremo en la unidad y comprobación de que el cargador y la appliance coexisten con las funciones originales |
| checkm8-A5 | Referencia documental para el SoC 0x8942 y equipo auxiliar | No acredita persistencia, instalación de appliances ni recuperación por sí mismo |
| PlexATV3 + beigelist | Precedente de `.frappliance` en 7.x mediante un cargador independiente | Revisión exacta del cargador, aceptación del bundle y persistencia comprobadas |

La combinación documental más cercana al objetivo es un entorno persistente para **3,1 y 12H1006**, junto con un cargador compatible de la familia beigelist. La evaluación técnica queda en compatibilidad declarada. Los riesgos de aceptación son una regresión de Lowtide, pérdida de funciones originales o dependencia de accesorios tras reiniciar. La reversibilidad exige poder prevenir una carga defectuosa y regresar a un estado soportado, con autorización y verificación separadas. [Fuentes y revisiones](../SOURCES.md)

## 7. Próximo paso y alcance

Enlazar y verificar en macOS sin conectar el dispositivo. La validación física empieza por mando y menú en stock. En una unidad con cargador previamente autorizado, probar solo el bundle local, reproducción 480p y reinicio. Cero contactos con el Apple TV, operaciones USB o Bluetooth, DFU, modificación de firmware o del dispositivo, ejecución de jailbreak, conexiones al VPS y despliegues. La publicación de código y documentación se audita por separado.

**23 % global estimado.** Validación física nueva 0 %. Autonomía observada A0. [Estado](../STATUS.md) · [Continuación](../HANDOFF.md)

## 8. Auditoría de publicación

Se revisaron el índice candidato, todos los blobs alcanzables desde las referencias locales y el historial de commits. La rama partía sin commits. El contenido candidato consistía en texto UTF-8, con metadatos técnicos, código original y un ejemplo XML generado por el proyecto y comprobado contra el XSD local. Se buscaron rutas de firmware, rootfs, SDK, binarios, archivos de credenciales, patrones de secretos, direcciones privadas y rutas personales. La clave documentada del DMG es la clave de firmware ya publicada para 12H1006. No se incluyeron fuentes ni recursos de PlexATV3 en el repositorio. El build local incorpora su aviso MIT. [Avisos de terceros](../THIRD_PARTY_NOTICES.md)
