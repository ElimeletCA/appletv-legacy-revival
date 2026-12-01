# AppleTV Legacy Revival · Primera ejecución offline

1 de diciembre de 2026 · AppleTV3,1 / A1427 / J33AP / 12H1006

## 1. Resumen ejecutivo

Se verificó el IPSW de Apple, se extrajeron 11.914 archivos regulares del rootfs y se comprobó la presencia del runtime XML/JavaScript y del código histórico de YouTube. El firmware admite la estructura de un catálogo con selección y reproducción. Se verificó offline la estructura y el recorrido en un mock, la decodificación de los medios de prueba y la compilación de un núcleo de catálogo a ARMv7.

La ruta más prometedora para contenido compatible es un cliente que use el reproductor del dispositivo. La vía XML en firmware original merece la primera comprobación. El camino nativo dispone de un precedente público para A1427. YouTube autónomo depende de un reproductor oficial cuya compatibilidad aún se desconoce.

## 2. Evidencia

| Elemento | Resultado |
| --- | --- |
| IPSW | `AppleTV3,1_8.4.3_12H1006_Restore.ipsw`, 917.781.075 bytes |
| SHA-256 | `6c8aa9ba2340bd74e79cdefd14d9ce2e06c5e6d2aed611b7802ff5e8f06b76c7` |
| Identidad | `BuildManifest.plist` y `Restore.plist` confirman AppleTV3,1, 12H1006, J33AP, CPID `0x8942` y BDID `0x08`. Build train `DonnerTideUpdate` |
| Versiones | Los dos manifiestos y el `SystemVersion.plist` extraído indican 8.4.4. El campo `MarketingVersion` de restauración y del sistema es 8.4.3. 7.9 es la denominación Apple TV Software. El índice externo etiqueta el mismo archivo como 8.4.7 |
| Arranque y restauración | iBSS, iBEC, LLB, iBoot, DeviceTree, `kernelcache.release.j33` y ramdisk `048-37443-138.dmg`. El manifiesto del IPSW declara restauración de borrado |
| Sistema | `048-37450-138.dmg`, encrcdsa v2, descifrado a UDIF y extraído como Apple_HFSX. SHA-256 del UDIF `9dc671ecc495b8af04954c4e595513b091cb5204c012c03e4b9f87bc116494f2` |

[Descarga de Apple](https://updates.cdn-apple.com/2022/ios/002-77725-20220309-8070E2E2-28B3-463C-96F0-A6FAC4D86F1D/AppleTV3,1_8.4.3_12H1006_Restore.ipsw) · [Identidad y manifiestos](../firmware/metadata/12H1006.json) · [Inventario](../firmware/metadata/12H1006-inventory.json)

## 3. Hallazgos técnicos

### Hardware y medios

- Apple especifica A5 con un núcleo activo, Ethernet 10/100, Wi‑Fi 802.11a/b/g/n, IR, HDMI, audio óptico y Micro-USB de servicio. El Bluetooth documentado admite teclado inalámbrico. El desmontaje de 2012 identifica APL2498, 512 MB Hynix LPDDR2, 8 GB Toshiba NAND, Broadcom BCM4330 y SMSC LAN9730. El firmware incluye el controlador IMGSGX543GLDriver, evidencia de la familia gráfica PowerVR SGX543. Frecuencia y configuración exacta de unidades gráficas quedan sin verificar independientemente. [Apple](https://support.apple.com/en-us/112429) · [iFixit](https://www.ifixit.com/Teardown/Apple%2BTV%2B3rd%2BGeneration%2BTeardown/8293)
- El sistema de usuario y su caché usan ARMv7 de 32 bits. El manifiesto identifica el SoC, mientras la BootROM reside en el chip. La disponibilidad de iBoot o del kernelcache en el IPSW permite estudiar esos componentes por separado de la BootROM.
- Apple documenta H.264 hasta 1080p30 Main/High 4.0 o Baseline 3.0, AAC-LC estéreo en MP4, MOV y M4V, MP3 y passthrough Dolby Digital 5.1. AVFoundation, VideoToolbox y dos frameworks AppleVXD aparecen en el sistema. La aceleración H.264 está documentada por el cliente externo. El framework presente por sí solo no prueba activación de hardware en cualquier ruta. HLS MPEG-TS queda como candidato preferente para streaming. HTTP progresivo tiene respaldo en el XSD. [Ficha técnica](https://support.apple.com/en-us/112429) · [PlexATV3](https://github.com/huguesdelamure/PlexATV3)
- HEVC, VP9, AV1 y Opus están fuera del plan inicial por falta de soporte demostrado en este build. La presencia de cadenas DASH asociadas a un cliente histórico no implica soporte general de DASH. Para una biblioteca autorizada con formatos incompatibles, la conversión antes del envío sería una opción. La PoC usa contenido ya codificado dentro del límite documentado.

### Aplicaciones y seguridad

- `/Applications/AppleTV.app/AppleTV` es `com.apple.lowtide`, 14.664.336 bytes, SHA-256 `7fdd41ded47a510a0482585822d5633fb4dd464d3a6ad927bb37ce9d93036dfc`. Es Mach-O ARMv7, con versión mínima 8.4 y firma de código con 36 claves de entitlement. El Info.plist identifica SDK interno 8.4 y build de SDK 12H606. Se verificó la presencia de la firma, sus metadatos y los imports, sin autenticar criptográficamente el firmante.
- Cinco descriptores locales `.appliance` relacionan Ordenadores, Películas, Música, Ajustes y TV con identificadores FrontRow, clases y orden de presentación. `BRApplication` y `BRTopShelf` aparecen en Lowtide. El caché de 661 imágenes carece de una imagen nominalmente BackRow. Lowtide, sus clases y AppleTVServices son las superficies observadas. El recorrido de eventos es coherente con el plug-in AppleTVIR y las referencias HID en Lowtide. La traducción exacta de eventos a botones requiere trazas o prueba física.
- `AugmentedPartners.plist` declara dos socios locales, `itms` y `apollo`. `ATVAppJavaScript.js` contiene helpers de documentos, navegación y XHR. El XSD incluye vistas de lista, detalle, búsqueda y reproductor. Lowtide importa `_ATVJSEvaluateScript` y `_JSEvaluateScript`, AVFoundation, CoreMedia y YouTubeATV. WebKit está presente en el caché. Queda por verificar qué clases pueden mostrar HTML en una aplicación admitida, cómo llegan iconos y recursos de socios al menú, y cómo se escribe y persiste su configuración.
- `mediaserverd`, `mDNSResponder`, `lockdownd` y `profiled` tienen entradas launchd. AirPlayReceiver, AppleTVServices y ManagedConfiguration figuran en el caché. Los anuncios previos de AirPlay/RAOP, DMAP/DACP y el emparejamiento exigido son observaciones aportadas por el propietario. La presencia de un servicio en el rootfs no indica que esté anunciado ni expuesto. El informe JSON contiene dependencias, símbolos seleccionados, huellas y, para bibliotecas integradas, la huella de su segmento `__TEXT` dentro del caché.

### Toolchain y proyectos

El objeto ARMv7 se produjo con Clang 18 y se verificó con LLVM. PlexATV3 declara que compila Objective-C con SDK iPhoneOS 8.4 de Xcode 6.4 y enlazador histórico para el dyld de iOS 8. También describe clases BackRow resueltas en runtime y un cargador adicional para su aplicación. Esto es una referencia más específica que Kodi oficial, aTV Flash o ejemplos de tvOS. Ghidra, Cutter y radare2 quedan como alternativas de análisis si se necesita seguir un flujo concreto. [Xcode 6](https://developer.apple.com/library/archive/documentation/Xcode/Conceptual/RN-Xcode-Archive/Chapters/xc6_release_notes.html) · [PlexATV3](https://github.com/huguesdelamure/PlexATV3)

## 4. Estado de hipótesis

| Hipótesis | Prueba realizada | Estado y siguiente contraste |
| --- | --- | --- |
| IPSW, placa y clave correctos | Hash, plists, trailer UDIF y extracción HFSX | CONFIRMADO-FIRMWARE y VALIDADO-OFFLINE |
| Aplicaciones de socios renderizan XML localmente | XSD, JS incluido, imports, referencias históricas | CONFIRMADO-FIRMWARE en cuanto al runtime. Pendiente confirmar carga propia y persistencia en stock |
| El catálogo puede pasar una URL MP4 a un reproductor | Validación XSD y navegación mock | VALIDADO-OFFLINE para el documento y los eventos. Reproducción física pendiente |
| El cliente nativo es viable para A1427 | Código y documentación de PlexATV3, más núcleo Mach-O propio | CONFIRMADO-FUENTE como precedente para la familia 7.x. Enlace, carga y persistencia propios pendientes |
| App Store moderna instala aplicaciones en este modelo | Identidad 12H1006 y anuncio de tvOS para la cuarta generación | DESCARTADO |
| El jailbreak para 3,2 acredita por sí mismo 3,1 | Comparación de modelos, CPID y documentación de herramientas | DESCARTADO. Legacy iOS Kit declara 12H1006 para 3,1 con hardware auxiliar. La referencia Pico es comunitaria |
| YouTube restaurado mediante URLs de la Data API | Revisión de respuesta y reproductor autorizados | DESCARTADO para esa API. Compatibilidad del reproductor oficial pendiente |
| Hay que usar un VPS | Se demostraron documentos y medios compatibles en la estación | HIPÓTESIS sin bloqueo que lo justifique |

## 5. Arquitectura

En stock se puede comprobar la disponibilidad de aplicaciones originales y estudiar la vía XML/JavaScript. PlexConnect y Add Site son precedentes históricos de interfaces propias. Un punto de entrada legítimo con persistencia en el build exacto sigue pendiente. Perfiles y un tile existente requieren valoración independiente de la posibilidad de servir documentos XML.

Con un cargador de aplicaciones nativas validado, el catálogo, el foco, la búsqueda, el caché de miniaturas, las preferencias y la reproducción pueden residir en el dispositivo. PlexATV3 da respaldo externo a ese diseño, incluido H.264 directo. El beneficio esperado de jailbreak sería habilitar la instalación y la persistencia de un cliente nativo. Está por verificar que conserve el estado del equipo y permita una recuperación segura. La compatibilidad documental se limita a modelos y builds declarados. [Matriz A–E](../DECISIONS.md) · [Fuentes de extensibilidad](../SOURCES.md)

Si falla una operación concreta, primero se mide la causa. La conversión de contenido autorizado y, posiblemente, un servicio de metadatos con TLS moderno son candidatos a apoyo externo. El VPS queda aplazado mientras el dispositivo, o un proveedor legítimo, pueda asumir esas operaciones.

## 6. Estado de YouTube

La aplicación original sí deja rastro en este build: Lowtide enlaza `YouTubeATV.framework/YouTubeATV`, hay recursos de localización, referencias de autenticación de cuenta, hosts históricos de Google y una cadena `gdata.youtube.com`. El framework contiene símbolos de autenticación, parámetros de cliente y configuración web. Esto permite atribuir partes de la interfaz al dispositivo y dependencia del proveedor a la red. La evidencia no determina la API exacta del último cliente visible ni su algoritmo final de formatos. Google registra el retiro de Data API v2. El cierre de la app de tercera generación en marzo de 2021 se corroboró con evidencia observacional publicada. [APIs retiradas](https://developers.google.com/youtube/terms/subject-api-services) · [Evidencia histórica](https://www.youtube.com/watch?v=pCHX2o373ag)

| Operación | Evaluación |
| --- | --- |
| Catálogo, consulta y búsqueda | La API oficial devuelve IDs y metadatos, con filtro de vídeos integrables. Cliente local plausible si pasa HTTPS y gestiona credencial y cuota |
| JSON, títulos y miniaturas | JavaScriptCore y capacidad de renderizado confirmados. Fetch HTTPS, memoria con imágenes y rendimiento pendientes |
| HTTPS, CA, SNI, reloj y cifrados | SecureTransport y API de versiones TLS observados. Apple documenta TLS 1.2 desde iOS 5. Compatibilidad real del A1427 pendiente. Escoger TLS 1.2 por versión no garantiza un conjunto de cifrados ni una cadena de confianza compartidos |
| Reproducción, calidad, vídeo y audio | El IFrame oficial requiere HTML5, `postMessage`, identificación del reproductor y políticas del proveedor. WebKit en el caché no demuestra que el runtime XML aloje el IFrame. La Data API carece de URL de vídeo directa |
| Preferencias y control con IR | Hay precedentes de preferencias en aplicaciones nativas. Persistencia, foco, pausa, búsqueda y regreso con el mando pendientes en la unidad |
| Adaptación externa | Podría resolver metadatos o contenido propio. La viabilidad de reproducción oficial de YouTube depende del propio entorno del reproductor |

[YouTube Data API](https://developers.google.com/youtube/data/reference/rest/v3/search/list) · [IFrame Player](https://developers.google.com/youtube/iframe_api_reference) · [Requisitos del reproductor](https://developers.google.com/youtube/terms/required-minimum-functionality) · [Apple TLS 1.2](https://developer.apple.com/library/archive/technotes/tn2287/_index.html)

## 7. Cambios realizados

Se inicializó Git en el directorio vacío. Se añadieron los documentos de continuidad, este informe, las herramientas de adquisición/descifrado/extracción e inventario, los dos JSON del firmware y tres experimentos pequeños. El IPSW, el XSD original, los binarios y los resultados generados se conservan localmente bajo exclusiones de Git. [README](../README.md) · [Reproducción offline](../docs/reproducir-offline.md)

## 8. Pruebas

| Prueba | Resultado |
| --- | --- |
| Descarga y extracción | Hash externo y local coincidentes. El primer extractor rechazó 12 enlaces y devolvió 2. La extracción selectiva devolvió 0 y verificó 11.914 archivos regulares |
| XML | 7 documentos válidos contra el XSD exacto. 3 recorridos catálogo → detalle → reproducción → retorno en el mock |
| Medios | FFprobe confirmó perfiles, niveles, dimensiones y AAC-LC. FFmpeg decodificó los 3 MP4 y el HLS 720p hasta el final sin errores |
| C nativo | Prueba de navegación y selección compilada y pasada en Windows con código 0. Clang produjo Mach-O ARMv7 relocatable con target iOS 8.4 |
| TLS desde Windows | Con TLS restringido a 1.2, respuesta 403 de búsqueda sin credencial, 200 del script IFrame y 404 de la raíz de miniaturas. La validación TLS de curl devolvió 0 en los tres. La compatibilidad del Apple TV queda pendiente |
| Apple TV físico | 0 pruebas en esta ejecución |

## 9. Bloqueos

Pendientes el mando IR y la autorización física, un punto de entrada de confianza para ejecutar XML o un cliente propio, y un entorno compatible con el reproductor oficial. La interfaz XML es **validada offline y pendiente de validación física**. El núcleo nativo es una **implementación experimental validada offline** a nivel de objeto y lógica. El enlace con el SDK histórico, la interfaz nativa y el arranque del bundle quedan pendientes. Los archivos multimedia son **validados offline y pendientes de validación física**.

## 10. Seguridad

Cero conexiones nuevas con el Apple TV, cero operaciones USB físicas, cero modificaciones del equipo, cero DFU y cero ejecuciones de jailbreak. Cero conexiones o modificaciones en el VPS y cero cambios no autorizados en la infraestructura. Las conexiones nuevas fueron al CDN de Apple y otros servicios públicos de documentación, adquisición o comprobación HTTPS.

## 11. Avance

**18 % global, 58 % investigación, 16 % implementación, 38 % validación offline y 0 % validación física nueva.** A0 según AirPlay histórico. H0 y H1 completos, H2 y H3 parciales, H4 validado offline para sus componentes actuales. H5–H10 pendientes. [Estado](../STATUS.md) · [Hitos](../ROADMAP.md)

## 12. Próximo paso

Con el mando y autorización, registrar botones y menú del firmware original. La siguiente prueba que discrimina la arquitectura consiste en encontrar una entrada legítima y abrir un MP4 sintético 480p desde el catálogo, controlarlo y volver al menú. Después se puede delimitar si hace falta explorar el cargador nativo y, por separado, probar el IFrame oficial. [Procedimiento físico](../docs/validacion-fisica.md)
