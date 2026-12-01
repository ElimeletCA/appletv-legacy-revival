# Construcción local de Legacy Revival en macOS

M2 dejó el código y la receta preparados. En Windows se verificaron sintaxis de shell, metadatos e icono. El resultado completo depende del Mac y de componentes de Apple locales.

## Requisitos

- Clang de Xcode capaz de emitir `armv7-apple-ios8.0`. Confirmar la selección con `xcrun --find clang` y `xcrun clang --print-targets`.
- `iPhoneOS8.4.sdk` y `ld64-242` obtenidos de un Xcode 6.4 oficial. La ruta del SDK debe apuntar a la raíz del SDK. En un Mac Apple Silicon se necesita que el enlazador histórico x86_64 se pueda ejecutar con Rosetta.
- `ldid` local para la firma ad hoc del experimento, Python 3.11 o posterior, Git, FFmpeg y FFprobe. La firma ad hoc es un atributo del artefacto experimental. La autorización para cargarlo depende del entorno que lo reciba.
- Checkout local y limpio de PlexATV3 en `cc928765034edac85797d74e46c012eaad196039`.

[Notas de Xcode 6.4](https://developer.apple.com/library/archive/documentation/Xcode/Conceptual/RN-Xcode-Archive/Chapters/xc6_release_notes.html) · [Makefile de PlexATV3](https://github.com/huguesdelamure/PlexATV3/blob/cc928765034edac85797d74e46c012eaad196039/Makefile) · [ld64-242.2](https://github.com/apple-oss-distributions/ld64/tree/ld64-242.2)

## Build y verificación

```bash
mkdir -p .local
git clone https://github.com/huguesdelamure/PlexATV3.git .local/plexatv3
git -C .local/plexatv3 checkout --detach cc928765034edac85797d74e46c012eaad196039
python3 experiments/multimedia/samples.py
export PLEXATV3_SOURCE="$PWD/.local/plexatv3"
# Usa las rutas locales reales de tu copia oficial de Xcode 6.4.
export SDK_84=/ruta/iPhoneOS8.4.sdk
export LD64_242=/ruta/ld64-242
bash experiments/native-client/build-macos.sh
otool -hvL experiments/native-client/build/LegacyRevival.frappliance/LegacyRevival
otool -l experiments/native-client/build/LegacyRevival.frappliance/LegacyRevival
shasum -a 256 experiments/native-client/build/LegacyRevival.frappliance/LegacyRevival
```

Si ya se generaron las muestras, reutilizarlas y considerar `samples.py --verify-only`. El script usa solamente el núcleo C del catálogo, tres unidades de compilación del Kit, el controlador propio, tres MP4, icono y plist. El artefacto debe ser ARMv7 de 32 bits, `MH_BUNDLE`, con `LC_VERSION_MIN_IPHONEOS` 8.0 y SDK 8.4, AVFoundation enlazado y una firma sin entitlements adicionales. Se rechazan los load commands modernos de versiones de plataforma, export trie separado y chained fixups. La inspección es una comprobación estructural, mientras la compatibilidad con dyld se confirma en ejecución autorizada.

El build no contiene comandos de red para el dispositivo ni despliegue. La salida queda bajo una ruta ignorada. Preservar el resultado previo bajo otro nombre antes de un segundo build.
