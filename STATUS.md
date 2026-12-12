# Estado M14.1 al 12 de diciembre de 2026

| Gate | Evidencia | Estado |
| --- | --- | --- |
| 1 · Entorno macOS | Repositorio recuperado, Xcode y Rosetta comprobados, Kit fijado y auditor pre-push activo | VALIDADO-OFFLINE |
| 2 · Build nativo | Compilación Objective-C, enlace y empaquetado completos. `LegacyRevival.frappliance` ARMv7 de 32 bits, iOS 8.0, SDK 8.4. Verificador y huellas registrados | APROBADO · VALIDADO-OFFLINE. Carga y ejecución pendientes |
| 3 · Mando IR | El propietario confirmó despertar, cuatro flechas, selección, Menú, Ajustes, regreso a Inicio, apertura de aplicaciones multimedia y vídeo. Volumen fuera del criterio | APROBADO para navegación básica · VALIDADO-FÍSICO, 8/8 |
| 4 · Multimedia en stock | Bloomberg reproduce de Internet mediante IR, sin teléfono, ordenador ni VPS. KORTV también reproduce vídeo según el propietario | Ambos VALIDADO-FÍSICO. Menú de 16 iconos documentado. Controles y dependencias de KORTV pendientes |
| Runtime de canales | Bloomberg histórico usó plantillas XML de Apple y backend Java/Tomcat propio. El propietario no vio opción de introducir enlaces en Bloomberg o KORTV | Sin entrada XML propia acreditada |
| Flickr | El propietario confirmó reproducción de un vídeo en el A1427. Flickr documenta álbumes y vídeo de usuario | VALIDADO-FÍSICO para vídeo. Álbum propio y sus dependencias pendientes |
| Catálogo alojado | Caddy sirvió los XML y MP4 propios por HTTPS en loopback. Rangos y rechazo de confianza incorrecta verificados | VALIDADO-OFFLINE en macOS. NO-GO en VPS hasta acreditar entrada stock y TLS válido en A1427 |
| Servicio Dokploy | Contenido generado desde un clon limpio. Caddy verificado localmente para salud, MP4 y rangos | Desplegado. Reproducción HTTPS iniciada por AirPlay, imagen/audio y pausa/reanudación VALIDADO-FÍSICO |
| M13 · Continuidad tras desconectar emisor | Prueba omitida por decisión del propietario | NO VERIFICADA |
| M14 · Navegación autónoma | Flickr descartado por el propietario. Los tres clips siguen disponibles en Dokploy | Pendiente acreditar una entrada autorizada desde Inicio en A1427 / 12H1006 |
| M14.1 · Cliente HTTPS | Manifiesto JSON de Dokploy y appliance compilada con catálogo remoto, miniaturas, reintento y fallback local | VALIDADO-OFFLINE: parser, navegación local y bundle ARMv7. Redeploy verificado. Carga autorizada y prueba física pendientes |
| DMAP · Control desde el Mac | Un servicio respondió al intento autorizado de M5.1. El mando anunciado no apareció | Aplazado. IR cubre la navegación |
| USB · Diagnóstico del Apple TV | Reconocido en modo normal. Lectura autorizada: AppleTV3,1, versión interna 8.4.4 y build 12H1006 | VALIDADO-FÍSICO. Consulta de lectura sin iniciar emparejamiento |
| Arduino | Junior Software Academy identificado por USB como Uno (2341:0043). Serie CDC disponible en macOS | VALIDADO-OFFLINE para comunicación con el Mac. USB host y compatibilidad con el A1427 pendientes |
| Menú stock | El propietario comprobó que todas las apps listadas son visibles. Apple documenta el menú para apps integradas | VALIDADO-FÍSICO. Sin vía soportada de instalación propia acreditada |
| Podcasts | El catálogo carga en 12H1006. La búsqueda del videopódcast de prueba no encontró el programa | VALIDADO-FÍSICO para el catálogo. Vídeo propio o autorizado, RSS, sincronización y autonomía pendientes |
| YouTube | Sonda ES5 validada en el Mac: HTML5, postMessage, MP4 local, API HTTPS, onReady, reproducción y callback de error | Anfitrión y prueba física en A1427 pendientes |
| 5 · Continuidad | PlexATV3 v1.3.0 coincide en formato, mínimo y SDK, y comparte nueve dependencias directas | Carga nativa BLOQUEADA. Falta un cargador autorizado validado para A1427 / 12H1006 |

**35 % global**, estimación conservadora por el cliente remoto implementado y validado offline. Bloomberg alcanza A3 en el recorrido observado de una app original. La autonomía y ejecución de Legacy Revival en el Apple TV siguen sin acreditar. La presencia de YouTubeATV y WebKit en 12H1006 está CONFIRMADA-FIRMWARE. La reproducción oficial actual sigue BLOQUEADA para validación hasta acreditar un punto de entrada y un entorno web compatible.

[M14.1](docs/m14-1-catalogo-remoto.md) · [Informe M11](reports/m11-origen-vps.md) · [Informe M10](reports/m10-runtime-de-canales.md) · [Informe M9](reports/m9-alternativas-funcionales.md) · [Matriz M8](reports/m8-matriz-de-decision.md) · [Informe M7](reports/m7-diagnostico-dirigido.md) · [Informe M6](reports/m6-viabilidad-nativa.md) · [Evidencia de build e IR](reports/m4-1-m5-1-build-e-ir.md) · [Continuación](HANDOFF.md)
