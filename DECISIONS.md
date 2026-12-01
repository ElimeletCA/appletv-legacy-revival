# Decisiones arquitectónicas

| Nivel | Evidencia para AppleTV3,1 | Autonomía potencial | Estabilidad, seguridad y reversibilidad | Costo y decisión |
| --- | --- | --- | --- | --- |
| A · Recuperar aplicaciones de stock | CONFIRMADO-FIRMWARE que existen Lowtide y recursos históricos. Disponibilidad del menú y servicios actuales pendiente | A3 si funcionan los proveedores oficiales | Máxima conservación del equipo | Primera comprobación cuando llegue el mando |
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
