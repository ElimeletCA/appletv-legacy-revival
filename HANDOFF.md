# Continuación de M4.1/M5.1

**Equipo objetivo** · A1427 / AppleTV3,1 / J33AP / 12H1006 · Apple TV Software 7.9.

1. Reutilizar `experiments/native-client/build/LegacyRevival.frappliance`, generado y verificado offline. El SDK 8.4 y ld64-242.2 están bajo `.local/xcode-6.4`. El Kit fijado, ldid y las muestras locales siguen preparados. Para reconstruir, conservar primero el bundle actual y seguir el [procedimiento macOS](docs/m2-build-macos.md). El informe registra las huellas del ejecutable y del contenido.
2. Antes de una sesión nativa, acreditar un entorno autorizado en A1427 / 12H1006 con un cargador compatible que descubra la appliance en Lowtide y abra su clase principal. Hasta entonces, limitar el trabajo sobre el bundle a verificaciones offline. Una futura prueba debe distinguir aceptación del cargador, ejecución física y persistencia tras reinicio.
3. Conservar el resultado de la sesión IR, 8/8 comprobaciones básicas confirmadas por el propietario, incluida reproducción de un vídeo. Quedan fuente, pausa, reanudación y autonomía. pyatv 0.18.0 detectó DMAP por unicast. El mando anunciado no apareció en el televisor. Solicitar autorización específica si se necesita una segunda prueba y acotarla al menú de mandos y a la visibilidad del anuncio Bonjour. Conservar cualquier credencial futura en almacenamiento privado fuera del repositorio. Tratar el MP4 propio de 480p como ensayo independiente.
4. Comprobar el reproductor oficial de YouTube después de acreditar una entrada legítima a un entorno web. Registrar la primera etapa que falle entre carga HTTPS, arranque, identificación, interacción y reproducción. Mantener el cliente de medios propios como prueba independiente.
5. Si stock queda sin entrada viable, reconsiderar en M6 los requisitos de ejecución nativa sobre un entorno ya autorizado. El Arduino disponible sigue pendiente de identificar.

El IPSW y el rootfs ya existen en la estación anterior. Usa los metadatos públicos para la continuidad. [Estado](STATUS.md) · [Informe M4.1/M5.1](reports/m4-1-m5-1-build-e-ir.md) · [Alcance](SECURITY.md)
