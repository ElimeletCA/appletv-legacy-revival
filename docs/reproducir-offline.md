# Reproducir el análisis offline

Ejecutar desde la raíz del repositorio. El único paso de adquisición del IPSW consulta el CDN público de Apple. El resto trabaja sobre archivos locales.

## Entorno verificado

Windows 11 26H2, build del host 26300, x64. Espacio libre inicial de 96.100.442.112 bytes en C:. Python 3.11.9, Git 2.49.0.windows.1, Node 24.19.0, 7-Zip 26.06, FFmpeg/FFprobe con libx264 (build `a6f573a1db`), lxml 6.1.3, Clang 18.0.1 de Android NDK r27 y MSVC 14.51.36231. Docker CLI 29.9.3 detectado. El MacBook y el VPS no se usaron.

La adquisición, el descifrado y el inventario usan las bibliotecas estándar de Python y Node. lxml se requiere solo para validar XML. Si falta, instalar dentro de un entorno virtual local con `python -m venv .venv` y `./.venv/Scripts/python.exe -m pip install lxml==6.1.3`.

Se extrajo el instalador oficial de 7-Zip en `.local/7zip-full/` sin instalarlo. Se verificaron las huellas publicadas en los metadatos del release oficial.

| Binario 7-Zip 26.06 | SHA-256 |
| --- | --- |
| `7zr.exe` | `e80db2dad715a6c5adabe292d31ed54e11f4e9b99ca349827b50573b175891bc` |
| `7z2606-extra.7z` | `396c180f12d2247c24b0b1fcd482c6fc2a2700f61211ffede1061dd971f5e104` |
| `7z2606-x64.exe` | `9b697f65ecc2d9b0152f5ee96d72dde522a7827690349d9307935dacf40f42ec` |

El ejecutable `7zr.exe` abre el paquete extra. El `x64/7za.exe` de ese paquete abre el instalador x64 en modo archivo. El `7z.exe` completo y `7z.dll` extraídos en el mismo directorio reconocen DMG y HFSX.

## Firmware e inventario

```powershell
python tools/firmware/ipsw.py --download --report firmware/metadata/12H1006.json
python tools/firmware/ipsw.py --extract-rootfs firmware/extracted
$clavePublica = '1237d56ee7992f4cf486173ff2240cd6c907b42f4cc6f3ca68811f07f6f57668c04974f3'
node tools/firmware/decrypt-rootfs.mjs firmware/extracted/048-37450-138.dmg firmware/extracted/rootfs.dmg $clavePublica
python tools/firmware/extract-rootfs.py .local/7zip-full/7z.exe firmware/extracted/rootfs.dmg firmware/extracted/files
$rootfs = 'firmware/extracted/files/DonnerTideUpdate12H1006.J33OS'
python tools/firmware/inventory.py $rootfs firmware/metadata/12H1006-inventory.json
```

Si los archivos ignorados ya existen, verifica el IPSW y reusa el árbol. Los pasos de extracción requieren destinos nuevos. `--download` reutiliza un IPSW cuya huella coincide. Un `.part` indica una ejecución interrumpida o fallida y se conserva para diagnóstico.

El DMG cifrado mide 894.695.936 bytes y su SHA-256 es `6ced77639e6b431989244c0519114fd132dc7e1abe1706a6e5ff062e9c240b8c`. El descifrado `encrcdsa` v2, bloques de 512 bytes, produjo un UDIF de 894.573.567 bytes con trailer `koly` y SHA-256 `9dc671ecc495b8af04954c4e595513b091cb5204c012c03e4b9f87bc116494f2`. 7-Zip leyó la partición Apple_HFSX de 1.204.977.664 bytes, identificada como `3.hfsx`.

La primera extracción indiscriminada devolvió código 2 y 12 avisos `Dangerous link path was ignored`. La extracción reproducible seleccionó los archivos regulares por catálogo, excluyó enlaces y flujos alternos y terminó con código 0 y 11.914 archivos. El DMG permite inspeccionar la estructura original y los metadatos de HFSX.

## PoC XML y medios

```powershell
python experiments/multimedia/samples.py --verify-only
python experiments/backrow-ui/catalog.py "$rootfs/Applications/AppleTV.app/atv.xsd" --verify-only
```

Para generar los archivos en una copia nueva, ejecutar ambos comandos sin `--verify-only`, en ese orden. Guía técnica del catálogo: `listWithPreview`, `twoLineMenuItem`, `itemDetail`, `videoPlayer`, `httpFileVideoAsset` y `mediaURL` están en el XSD del firmware. `atv.loadURL` aparece en las plantillas consultadas de PlexConnect. El mock ejecuta el evento `onSelect` y comprueba el destino y el retorno simulado. Las rutas del origen `.invalid` se verifican contra los archivos locales.

Las muestras sintéticas de ocho segundos usan H.264 en YUV420p a 30 fps, GOP de 60, AAC-LC estéreo a 48 kHz y 128 kbit/s totales. Los MP4 se escriben con `faststart`. HLS usa cuatro segmentos MPEG-TS de dos segundos, VOD, sin cifrado ni ABR.

| Archivo | Tamaño de cuadro | Perfil y nivel | Bitrate objetivo/máximo de vídeo |
| --- | --- | --- | --- |
| `480p.mp4` | 854 × 480 | Constrained Baseline 3.0 | 1.000 kbit/s |
| `720p.mp4` y `720p.m3u8` | 1280 × 720 | Main 3.1 | 2.200 kbit/s |
| `1080p.mp4` | 1920 × 1080 | High 4.0 | 4.200 kbit/s |

## PoC nativa

```powershell
clang --target=armv7-apple-ios8.4 -ffreestanding -Wall -Wextra -Werror -O2 -c experiments/native-client/catalogue.c -o .local/catalogue.o
llvm-readobj --file-headers .local/catalogue.o
llvm-objdump --macho --private-headers .local/catalogue.o
```

Usar la ruta absoluta del Clang disponible si queda fuera de PATH. En una shell de desarrollador de Visual Studio con el entorno inicializado, la prueba C también se puede compilar y ejecutar como aplicación de consola Windows:

```powershell
cl /nologo /W4 /WX /Fo.local/ /Fe.local/catalogue-test.exe experiments/native-client/catalogue.c experiments/native-client/test_catalogue.c
./.local/catalogue-test.exe
```

En este host se usaron `cl.exe` y `link.exe` por ruta absoluta, porque faltaba el inicializador común de Visual Studio. Se compiló con `/GS- /c` y se enlazó la prueba sin CRT con `/nodefaultlib /entry:main /subsystem:console`. El código de salida 0 verificó el recorrido. El objeto de Clang es Mach-O ARMv7 de 32 bits, `MH_OBJECT`, con `LC_VERSION_MIN_IPHONEOS` 8.4.
