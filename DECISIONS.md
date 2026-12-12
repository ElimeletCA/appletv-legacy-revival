# Decisiones arquitectónicas

| Nivel | Evidencia para AppleTV3,1 | Autonomía potencial | Estabilidad, seguridad y reversibilidad | Costo y decisión |
| --- | --- | --- | --- | --- |
| A · Recuperar aplicaciones de stock | CONFIRMADO-FIRMWARE que existen Lowtide y recursos históricos. Disponibilidad del menú y servicios actuales pendiente | A3 si funcionan los proveedores oficiales | Máxima conservación del equipo | Primera comprobación solicitada con el mando recibido |
| B · XML/JS propio en stock | CONFIRMADO-FIRMWARE el runtime. PlexConnect y rpi-atv muestran vías históricas. Entrada legítima y persistente en 12H1006 pendiente | A3 solo si se puede cargar localmente o desde un proveedor legítimo sin intermediario propio | Configuración original preferible. Un perfil de desarrollo histórico no equivale a una instalación soportada | Probar primero el punto de entrada, usando el XML ya validado |
| C · Cliente nativo | Fuente externa PlexATV3 declara A1427, cliente directo, búsqueda y H.264 con un cargador adicional. Legacy iOS Kit cita modelo y build. El proyecto verificó ARMv7 a nivel objeto | A3 para contenido compatible si el arranque, proveedor y persistencia se comprueban | SDK, enlazado y cargador específicos. Una extensión que falla dentro de Lowtide puede afectar toda la interfaz | Mejor candidato documentado para autonomía a largo plazo si B se cierra. Compatibilidad física exacta pendiente |
| D · Adaptación externa mínima | Resuelve TLS de metadatos o codificación de contenido autorizado si el bloqueo se mide | A2 | Mantener confianza TLS y limitar el componente al proveedor y la tarea necesarios | Aplazado hasta demostrar una carencia concreta |
| E · Intermediario completo | PlexConnect demuestra patrones XML y entrega al reproductor. Ruta de stock de este build y servicios actuales pendientes | A1 | Infraestructura adicional, dependencia de red y mantenimiento continuo | Último recurso, sin implementación en esta fase |

La prueba de arquitectura se hará primero con un MP4 propio de 480p. Búsqueda, catálogo y reproducción de YouTube son verificaciones distintas. La Data API resuelve metadatos. El requisito decisivo es la ejecución del reproductor oficial y su compatibilidad de extremo a extremo.

PlexATV3 aporta una referencia externa para presentación, foco, imágenes, llamadas a AVFoundation y comunicación directa con servidores de contenido. El servidor Plex es un proveedor de biblioteca en ese ejemplo. Su existencia no demuestra que este proyecto necesite un VPS.

Si en el futuro se demuestra que una sola operación requiere adaptación, documentar primero tipo de fallo, protocolo, protección de certificados, ancho de banda y recursos. Evaluar A2 antes de diseñar A1. Docker, Compose y Dokploy se considerarían en ese escenario.

## M2 · Appliance local

Se reutilizan `PXRuntime`, `PXLog` y `PXScreen` de PlexATV3 en una revisión fija, con prefijo de clases `LK`. La aplicación propia contiene el catálogo, el icono y la reproducción local con AVPlayer. Se empaquetan muestras propias. La búsqueda, los proveedores y la red se posponen hasta verificar el recorrido de reproducción.

El cargador, la appliance y las capacidades del proveedor tienen comprobaciones de aceptación distintas. Se acepta primero un `MH_BUNDLE` inspeccionado offline, luego un arranque con «Menú → selección → reproducción → retorno» y finalmente un reinicio con persistencia del icono y la función. La ruta XML en stock se conserva como candidata pendiente de un punto de entrada respaldado. [Evidencia M2](reports/m2-aplicaciones-nativas.md)

## M4/M5 · Validación en paralelo

El SDK moderno carece de libSystem para ARMv7. Se mantiene la receta de SDK 8.4 y ld64-242 para el bundle. La sesión IR empieza por aplicaciones existentes y reproducción desde el menú. Compartir en casa es candidato para aislar el decodificador con un archivo propio y depende de una biblioteca en un host. Solo se evalúa si la sesión visual lo justifica y el propietario autoriza cualquier configuración necesaria. Se mantiene A0 hasta observar un recorrido que sustente otra clasificación.

La ruta modificada queda como evaluación documental de compatibilidad. Los métodos existentes varían por placa y build. La necesidad de controlador USB host pertenece a métodos concretos, y la capacidad del Arduino disponible queda por verificar. [Evidencia M4/M5](reports/m4-m5-macos-y-stock.md)

## M6 · Criterio de paso a una prueba nativa

El bundle existente conserva sus huellas. La firma estructural y la integridad offline dejan por acreditar la autorización y el cargador para A1427 / 12H1006. Los precedentes públicos cubren partes de la combinación y el hardware de preparación disponible sigue por confirmar. Se mantiene el orden de decisión: identificar reproducción stock, evaluar el MP4 compartido con autorización y reservar la ejecución nativa para un entorno cuyo cargador esté acreditado. [Matriz de compatibilidad M6](reports/m6-viabilidad-nativa.md#matriz-de-alternativas-sin-compras)
