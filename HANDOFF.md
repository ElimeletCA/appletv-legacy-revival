# Continuación de M4/M5

**Equipo objetivo** · A1427 / AppleTV3,1 / J33AP / 12H1006 · Apple TV Software 7.9.

1. Recibir el DMG oficial de Xcode 6.4 descargado por el propietario desde [Apple Developer Downloads](https://developer.apple.com/download/all/). Montarlo en modo lectura y usar iPhoneOS8.4.sdk y ld64 de la familia 242. El Clang de Xcode 27.2, Rosetta, el Kit fijado en `.local/plexatv3`, el firmante en `.local/bin` y las muestras sintéticas ya están preparados en el Mac.
2. Ejecutar el [build documentado](docs/m2-build-macos.md) y verificar el artefacto con `verify_bundle.py`. Registrar por separado compilación, enlace y estructura. Registrar encabezado, comandos de carga, dependencias dinámicas, firma, recursos, tamaño y SHA-256 del ejecutable y huellas de los archivos del bundle. Dejar el resultado fuera de Git. La aceptación del sistema y ejecución física tienen comprobaciones posteriores independientes.
3. Recibir el resultado de la [sesión IR](docs/validacion-fisica.md). Identificar iconos, ajustes y una entrada de reproducción de stock. Si admite el MP4 propio de 480p, separar esa prueba de la reproducción de un título ya disponible desde una app original. Si el punto de entrada requiere conexión, emparejamiento o configuración adicional, obtener autorización específica.
4. Comprobar el reproductor oficial de YouTube después de acreditar una entrada legítima a un entorno web. Registrar la primera etapa que falle entre carga HTTPS, arranque, identificación, interacción y reproducción. Mantener el cliente de medios propios como prueba independiente.
5. Si stock queda sin entrada viable, reconsiderar en M6 los requisitos de ejecución nativa sobre un entorno ya autorizado. El Arduino disponible sigue pendiente de identificar.

El IPSW y el rootfs ya existen en la estación anterior. Usa los metadatos públicos para la continuidad. [Estado](STATUS.md) · [Informe M4/M5](reports/m4-m5-macos-y-stock.md) · [Alcance](SECURITY.md)
