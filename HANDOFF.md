# Continuación de M3

**Equipo objetivo** · A1427 / AppleTV3,1 / J33AP / 12H1006 · Apple TV Software 7.9.

## Qué hay listo

- Árbol de firmware e inventario existentes. El contraste nuevo y acotado se reproduce con `tools/firmware/m2_evidence.py` sobre ese árbol.
- Experimento Objective-C con catálogo local, tres resoluciones, foco IR, AVPlayer y retorno. El shell, plist e icono se verificaron en Windows. Compilación Objective-C, enlace, empaquetado final y ejecución física pendientes.
- Kit externo fijado a `cc928765034edac85797d74e46c012eaad196039`. El build solo consume el subconjunto documentado.
- Protección local de publicación y política permanente en [SECURITY.md](SECURITY.md). M3 añadió manejo de fallo de estado y de inicialización de AVPlayer. Quedan pendientes compilación y pruebas físicas.

## Próximas verificaciones

1. En el MacBook, obtener de Apple Xcode 6.4 y preparar localmente SDK 8.4 y ld64-242. Confirmar que el Clang elegido conserva ARMv7 y que el Mac puede ejecutar el enlazador. Trabajar sin conectar el Apple TV.
2. Generar las muestras con el script existente y ejecutar el build macOS. Guardar arquitectura, load commands, dependencias, firma estructural y SHA-256 del bundle. Si falla, registrar error y versión exacta del compilador/enlazador.
3. Cuando llegue el mando y se autorice la fase física, hacer primero inventario visual del menú y prueba de botones en stock. Solo con un punto de entrada legítimo identificado, verificar el MP4 de 480p.
4. En una unidad previamente autorizada que ya tenga un cargador compatible, comprobar identidad del bundle, icono, inicio, selección, audio/vídeo, pausa, retorno y un reinicio en frío. Registrar salud de Lowtide y conservación de funciones originales. Una prueba de carga por sí sola deja pendiente la persistencia.
5. Evaluar por separado el IFrame oficial de YouTube tras acreditar reproducción local. Capturar si el fallo es TLS, arranque del reproductor, interacción o decodificación.

[Build local y aceptación M2](docs/m2-build-macos.md) · [Evidencia y límites](reports/m2-aplicaciones-nativas.md) · [Alcance](SECURITY.md)
