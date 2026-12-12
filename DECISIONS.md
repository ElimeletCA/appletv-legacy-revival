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

## M7 · Referencia de reproducción autónoma en stock

Bloomberg acredita el recorrido deseado de selección IR y reproducción directa en una app original. El propietario también confirmó vídeo en KORTV. La foto del menú acredita la visibilidad de TED y Podcasts. La disponibilidad de un canal oficial y de elementos XML multimedia deja abierta la comprobación de una entrada autorizada para código propio. La lectura por USB en modo normal confirmó AppleTV3,1 / 12H1006. Ese servicio no acredita autorización de carga. USB serie del Arduino identifica un periférico. Su capacidad host queda por comprobar. Se prioriza corroborar qué modelo, build y cargador intervienen en el precedente de PlexATV3. [Resultado físico](reports/m7-diagnostico-dirigido.md)

### Comparación por aplicación

| Aplicación | Evidencia de arquitectura | Dependencias y estado |
| --- | --- | --- |
| Bloomberg | El equipo original de Bloomberg describió un kit de Apple para la interfaz y un backend de vídeo mantenido por Bloomberg. Los metadatos disponibles de 12H1006 carecen de un binario, descriptor o configuración vinculada inequívocamente a este canal. **HIPÓTESIS:** interfaz alojada sobre el runtime del sistema. Tipo nativo, XML/JavaScript o híbrido indeterminado | La prueba acredita reproducción directa desde Internet mediante IR. El cliente exacto, el protocolo multimedia y la infraestructura del proveedor que sirvió esa sesión quedan sin identificar |
| KORTV | Una fuente de proveedor documenta KORTV en Apple TV. El corpus disponible carece de una asociación de KORTV con código local o una interfaz remota concreta. **HIPÓTESIS:** interfaz alojada sobre el runtime del sistema. Tipo exacto indeterminado | Vídeo confirmado por el propietario. Selección exclusivamente por IR, formato y dependencias por precisar |
| Podcasts | Los metadatos actuales carecen de un binario o descriptor que permita asignar esta aplicación a un cliente nativo u hospedado. Los descriptores de Music y Computers por sí solos no identifican el cliente de Podcasts | Icono visible en el menú de esta unidad. Catálogo, audio y vídeo pendientes. Las guías actuales de Podcasts para 4K/tvOS no acreditan esta generación |
| TED | El proveedor documentó catálogo, listas, vídeo y sincronización de cuenta de un canal anterior a tvOS. Los metadatos de este build carecen de una asociación con un binario, controlador o interfaz remota concreta | Icono visible en esta unidad. Catálogo y vídeo pendientes. La dependencia de la cuenta para sincronizar listas está documentada para el servicio histórico |
| YouTubeATV | **CONFIRMADO-FIRMWARE.** Framework nativo en el caché de dyld, referenciado por Lowtide y con dependencias directas de WebKit, CFNetwork y Celestial. El inventario registra símbolos de búsqueda, feeds y miniaturas | Componente legado con servicios históricos. Su icono no aparece en el menú fotografiado. Su presencia no acredita reproducción oficial actual ni alojamiento del IFrame. El alcance de HTML5, identidad y TLS sigue pendiente |

En el binario de interfaz del sistema se verifican dependencias de AppleTVServices, JavaScriptCore, CFNetwork, AVFoundation, CoreMedia, MediaToolbox y Celestial. El inventario registra VideoToolbox y el XSD incluye `videoPlayer`, `httpFileVideoAsset` y `httpLiveStreamingVideoAsset`. Son capacidades comunes de la plataforma. No se puede atribuir una API, protocolo, códec o componente compartido concreto a Bloomberg y KORTV con las observaciones actuales. Bloomberg y KORTV tienen reproducción comprobada en la unidad. YouTubeATV tiene un componente nativo identificable en el inventario y carece de reproducción oficial actual acreditada. El estado de TED y Podcasts en esta unidad sigue abierto.

La selección por IR y la reproducción del proveedor desde la interfaz original son aprovechables por uso normal. El runtime XML/JS y la pila multimedia acreditan capacidad técnica, con uso por Legacy Revival condicionado a una entrada de desarrollo o carga autorizada. Los enlaces de integración para Apple TV HD/4K y tvOS no acreditan extensibilidad en 12H1006. Sigue sin demostrarse un registro soportado de aplicaciones propias en este build.

[Inventario 12H1006](firmware/metadata/12H1006-inventory.json) · [Contraste Lowtide y YouTubeATV](firmware/metadata/12H1006-m2.json) · [Entrevista al equipo que desarrolló Bloomberg para Apple TV](https://9to5mac.com/2013/12/11/bloomberg-apple-tv-app-development/) · [Bloomberg](https://www.bloomberg.com/live) · [Proveedor distribuido por KORTV](https://company.wowtv.co.kr/BusinessGuide/Business/Index?menuSeq=428) · [TED](https://www.ted.com/blog/watch-ted-talks-on-your-apple-tv/) · [Requisitos actuales del IFrame oficial](https://developers.google.com/youtube/iframe_api_reference)

### Arduino y matriz de decisión

**VALIDADO-OFFLINE.** La placa Junior Software Academy se presenta como Arduino Uno con VID:PID `2341:0043` y macOS expuso una interfaz serie CDC con la conexión de datos del hub correctamente conectada. Las fotos muestran USB-B, toma de alimentación, grupos de pines en formato Uno, dos circuitos integrados cuadrados, dos cabeceras de seis pines y una hilera de LEDs adicional. El Uno R3 de referencia usa un ATmega328P principal y un ATmega16U2 de interfaz USB, con cabeceras ICSP. El aspecto es coherente con esa arquitectura. El grabado de los chips de la placa educativa queda sin confirmar, y la identificación USB y CDC solo validan la comunicación como periférico. USB host y compatibilidad con el A1427 siguen por acreditar. [IDs del Uno](https://github.com/arduino/ArduinoCore-avr/blob/master/boards.txt#L2254-L2258) · [Esquema de referencia Uno R3 SMD](https://docs.arduino.cc/resources/schematics/A000073-schematics.pdf)

| Ruta | Confirmado | Pendiente y decisión |
| --- | --- | --- |
| Apps originales | Bloomberg reproduce de Internet con IR y sin infraestructura propia. KORTV también reproduce vídeo según el propietario | Autonomía acreditada para Bloomberg. Registro de aplicaciones nuevas pendiente |
| XML/JS propio en stock | Runtime de interfaz y elementos multimedia presentes. PoC validada offline | Falta un punto de entrada soportado o autorizado para publicar y abrir contenido propio |
| Bundle nativo | `.frappliance` compilada y preservada. PlexATV3 publica un precedente de carga en Apple TV 3 | Falta corroborar en A1427 / 12H1006 la revisión del cargador y el entorno exacto, con autorización separada para cualquier ejecución |
| Arduino disponible | Comunicación serie con el Mac acreditada | USB host y requisitos del entorno de carga sin acreditar. La placa conectada no resuelve ese requisito |
| Compartir en casa | Vía documentada para un ensayo del MP4 propio desde un ordenador | Solo considerarla cuando haga falta medir el formato de nuestra muestra. Bloomberg ya cubre la pregunta de si el firmware original reproduce vídeo directo de Internet |
