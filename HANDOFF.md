# Continuación de M9

**Equipo objetivo** · A1427 / AppleTV3,1 / J33AP / 12H1006 · Apple TV Software 7.9.

1. Continuar sin depender del autor de PlexATV3. El release inspeccionado comparte el formato ARMv7, mínimo iOS 8.0, SDK 8.4 y nueve dependencias con Legacy Revival. El historial documenta pruebas en un Apple TV 3, con modelo, build, cargador y persistencia de la unidad de prueba sin precisar. Para abrir la ruta nativa se necesita una entrada soportada o un entorno autorizado en A1427 / 12H1006 y evidencia de que carga una appliance externa y conserva la entrada tras reiniciar.
2. Conservar el bundle original en `experiments/native-client/build/LegacyRevival.frappliance`. Ya se comprobó Menú principal: todas las apps listadas son visibles. Una interfaz legítima para contenido propio tendría que admitir un origen propio en el firmware exacto. Compartir en casa se reserva para diagnosticar el MP4 propio cuando aporte evidencia.
3. Reutilizar la [sonda HTML de M9](experiments/youtube-probe/README.md) cuando exista un anfitrión autorizado en el A1427. En Mac ya se observaron decodificación local de vídeo y audio, `postMessage`, carga HTTPS y eventos del IFrame oficial. Queda pendiente el recorrido en el dispositivo.
4. Podcasts carga el catálogo. La única búsqueda del programa TED (HD video) no dio resultados. Revisar RSS o sincronización solo si aparece evidencia de que el cliente de 12H1006 los admite. Cualquier prueba posterior que cambie una suscripción o cuenta requiere autorización.

[Informe M9](reports/m9-alternativas-funcionales.md) · [Matriz M8](reports/m8-matriz-de-decision.md) · [Evidencia técnica](DECISIONS.md#m8--contraste-independiente) · [Estado](STATUS.md) · [Alcance](SECURITY.md)
