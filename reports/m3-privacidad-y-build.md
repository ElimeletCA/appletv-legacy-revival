# M3 · Privacidad y preparación del bundle

El control local revisa archivos rastreados, índice, candidatos sin rastrear, historial alcanzable y correos de autor y committer. El repositorio usa un alias noreply. Gitleaks no estaba disponible. Las pruebas usan exclusivamente datos ficticios. La auditoría explícita y la revisión manual son requisitos de publicación. El mecanismo de hook sirve como segunda barrera. [Política](../SECURITY.md)

## Revisión nativa

- AVPlayerItem puede fallar durante la preparación. Se observa su estado, se vuelve al detalle con error y se descartan eventos de un item que dejó de estar activo. El fin normal y los fallos pasan por la misma transición.
- Se cubren fallos al crear item, player y capa. El teardown cancela KVO y notificaciones antes de soltar el item. La intención de reproducir se distingue de la tasa efectiva durante la preparación o el buffering.
- El host fijado de PlexATV3 escala el lienzo de 1920 × 1080 proporcionalmente y lo centra. La capa de vídeo conserva la relación de aspecto. Falta comprobar legibilidad, foco, márgenes y orientación en salidas reales de 720p y 1080p.
- Se contrastaron la clase principal registrada en runtime, `rootController`, `controllerForIdentifier:args:` y `applianceCategories` con la revisión fijada. El plist identifica la clase principal y el ejecutable. El verificador controla estructura, arquitectura y el comando de firma. La carga por el sistema y el comportamiento de los selectores son verificaciones físicas pendientes.

El entorno Windows no dispone del SDK legítimo y enlazador Mac. El bundle sigue sin construir. Puede prepararse en macOS sin conectar ningún equipo objetivo. [Procedimiento](../docs/m2-build-macos.md)
