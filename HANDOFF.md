# Continuación de M8

**Equipo objetivo** · A1427 / AppleTV3,1 / J33AP / 12H1006 · Apple TV Software 7.9.

1. Continuar sin depender del autor de PlexATV3. El release inspeccionado comparte el formato ARMv7, mínimo iOS 8.0, SDK 8.4 y nueve dependencias con Legacy Revival. El historial documenta pruebas en un Apple TV 3, con modelo, build, cargador y persistencia de la unidad de prueba sin precisar. Para abrir la ruta nativa se necesita una entrada soportada o un entorno autorizado en A1427 / 12H1006 y evidencia de que carga una appliance externa y conserva la entrada tras reiniciar.
2. Conservar el bundle original en `experiments/native-client/build/LegacyRevival.frappliance`. Ya se comprobó Menú principal: todas las apps listadas son visibles. Una interfaz legítima para contenido propio tendría que admitir un origen propio en el firmware exacto. Compartir en casa se reserva para diagnosticar el MP4 propio cuando aporte evidencia.
3. Al disponer de un anfitrión legítimo, comprobar `postMessage`, H.264/AAC y HTTPS en una página propia. Después probar el IFrame oficial de YouTube, registrando `onReady`, identificación del cliente y primer fotograma. Las pruebas TLS y sintaxis del Mac dejan pendientes el WebKit, la confianza y la reproducción en el A1427.

[Matriz M8](reports/m8-matriz-de-decision.md) · [Evidencia técnica](DECISIONS.md#m8--contraste-independiente) · [Estado](STATUS.md) · [Alcance](SECURITY.md)
