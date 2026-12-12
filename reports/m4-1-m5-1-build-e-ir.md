# M4.1/M5.1 · Build macOS y control físico

12 de diciembre de 2026 · AppleTV3,1 / A1427 / J33AP / 12H1006.

## IR · VALIDADO-FÍSICO por el propietario

| Comprobación | Resultado |
| --- | --- |
| Despertar mediante el mando | PASS |
| Cuatro flechas | PASS |
| Selección | PASS |
| Menú | PASS |
| Acceso a Ajustes | PASS |
| Regreso al menú principal | PASS |
| Apertura de aplicaciones multimedia | PASS |
| Reproducción de vídeo | PASS |

Gate 3 aprobado para navegación básica, 8/8 según el propietario. Los botones de volumen del mando genérico no actúan sobre el Apple TV y quedan fuera de ese criterio. Siguen pendientes la fuente exacta del vídeo, pausa, reanudación, prueba del MP4 propio y dependencia de otros equipos durante la reproducción. Se estima un 30 % global y se conserva A0 como último nivel acreditado.

## DMAP · Descubrimiento validado y emparejamiento bloqueado

Con autorización del propietario, pyatv 0.18.0 consultó por unicast un solo equipo mediante DMAP. Respondió un servicio DMAP. Se anunció temporalmente un mando en la red local y el propietario confirmó que no apareció en su pantalla de mandos. Se cerró el anuncio. No se crearon credenciales de emparejamiento ni se enviaron pulsaciones. El siguiente diagnóstico, sujeto a nueva autorización, debe distinguir la ruta de menú y la disponibilidad del anuncio Bonjour en el segmento del televisor. Una respuesta unicast por sí sola solo acredita el servicio de descubrimiento. [DMAP en pyatv](https://pyatv.dev/documentation/supported_features/#dmap) · [Código de emparejamiento de pyatv 0.18.0](https://github.com/postlund/pyatv/blob/v0.18.0/pyatv/protocols/dmap/pairing.py)

## Build · VALIDADO-OFFLINE

El DMG descargado pesa 2.804.514.980 bytes y sus metadatos de origen indican `download.developer.apple.com`. SHA-256 local `fc25d75f23d82084dd740d7e29d0e5adea96dd600d1e19bc86408c133d1edf66`. `hdiutil verify` aprobó el CRC32 `05B28A80`. Se montó en solo lectura y `codesign` validó el identificador `com.apple.dt.Xcode` con ancla Apple. Se extrajeron únicamente iPhoneOS8.4.sdk y el binario ld64-242.2, que se ejecutó bajo Rosetta. Xcode 27.2 siguió seleccionado.

`build-macos.sh` completó compilación Objective-C y C, enlace, firma estructural y empaquetado con el Kit fijado, el firmante local y las muestras ya preparadas. `verify_bundle.py` aprobó y `plutil` validó el plist. Se usó el código de la receta existente.

| Propiedad | Evidencia |
| --- | --- |
| Encabezado | Mach-O ARMv7 de 32 bits, `MH_BUNDLE`, 23 comandos de carga |
| Versiones | `LC_VERSION_MIN_IPHONEOS` mínimo 8.0, SDK 8.4 |
| Carga dinámica | Foundation, UIKit, QuartzCore, CoreGraphics, AVFoundation, CoreMedia, CoreFoundation, libSystem.B y libobjc.A |
| Otros comandos | `LC_SEGMENT` ×3, `LC_DYLD_INFO_ONLY`, `LC_SYMTAB`, `LC_DYSYMTAB`, `LC_UUID`, `LC_SOURCE_VERSION`, `LC_ENCRYPTION_INFO` con `cryptid=0`, `LC_LOAD_DYLIB` ×9, `LC_FUNCTION_STARTS`, `LC_DATA_IN_CODE`, `LC_DYLIB_CODE_SIGN_DRS` y `LC_CODE_SIGNATURE`. Ausentes `LC_BUILD_VERSION`, `LC_DYLD_CHAINED_FIXUPS` y `LC_DYLD_EXPORTS_TRIE` |
| Firma estructural | Bloque ldid de 1.264 bytes sin entitlements añadidos, CodeDirectory v0x20400 con SHA-1 y SHA-256. Coincidieron las 15 huellas de página de cada directorio. `codesign --verify` de macOS devolvió «code object is not signed at all» para ARMv7. Queda pendiente la aceptación por el entorno de destino |
| Identidad y recursos | `org.appletvlegacyrevival.frontrow.appliance`, clase principal `LRAppliance`, plist, dos iconos PNG de 284 × 161, MP4 de 480p, 720p y 1080p, licencia MIT del Kit |
| Tamaño | Ejecutable de 61.280 bytes. Bundle con 8 archivos y 8.400.498 bytes de contenido |
| SHA-256 del ejecutable | `bdc25be9765a4e9c9a88ff74f03367eb069f3e3683264857ed241233358a1ebd` |
| SHA-256 del contenido | `3cfc1f26ffbf2a1f4250c5b8ae3ca5e2e9854ee800128b8bf187f9de37374fc8`, huella del manifiesto `shasum -a 256` de los ocho archivos con rutas relativas `./` y orden `LC_ALL=C` |

## Requisito para la ejecución

**BLOQUEADO para carga y ejecución.** Falta acreditar que esta unidad dispone de un mecanismo autorizado y compatible con **A1427 / 12H1006** que registre una appliance externa y permita a Lowtide cargarla. El firmware inventariado confirma descriptores internos, pero aún carecemos de una vía soportada demostrada para registrar este bundle en el equipo. El precedente documentado de PlexATV3 depende de un cargador separado. La prueba futura debe comprobar que la clase principal se abre, que el vídeo local funciona y que la entrada persiste tras un reinicio normal. El objetivo A3 y la evaluación de YouTube siguen abiertos. [Compatibilidad y contrato de carga](m2-aplicaciones-nativas.md)
