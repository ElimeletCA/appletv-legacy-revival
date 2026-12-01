# Estado M3 al 1 de diciembre de 2026

| Área | Evidencia | Estado |
| --- | --- | --- |
| Entorno | Windows 11 x64, Python 3.11.9, Node 24.19.0, FFmpeg y Git locales | H0 completo |
| Firmware | IPSW exacto de Apple, SHA-256 verificado, 11.914 archivos regulares extraídos | H1 completo |
| Arquitectura interna | Contraste focalizado de clases, selectores, perfiles y símbolos YouTubeATV de 12H1006 | H2 avanzado. Registro en stock y persistencia pendientes |
| Arquitectura candidata | Catálogo local con host BackRow y AVPlayer, Kit de PlexATV3 fijado | H3 documentado. Carga real pendiente |
| Pruebas | Evidencia M1 anterior. M2 verificó los metadatos, el icono y la sintaxis del build | H4 parcial para el cliente nuevo. SDK y enlace Mach-O completo pendientes |
| Ejecución en Apple TV | Firmware original. AirPlay histórico confirmado por el propietario | H5–H10 pendientes |
| YouTube | Búsqueda y metadatos documentados. Compatibilidad del IFrame oficial pendiente | H8 bloqueado para reproducción |

Estimación conservadora del objetivo completo: **25 % global, 0 % validación física nueva y autonomía observada A0**. M3 incorporó la auditoría de publicación y corrigió el manejo de fallos de inicialización, estado y pausa del reproductor. El bundle sigue sin compilar ni enlazar en macOS.

El siguiente paso offline es enlazar y examinar el bundle en macOS con el SDK y ld64 de Apple. La primera verificación física autorizada sigue siendo registrar el menú y el mando IR en stock. [Continuación](HANDOFF.md)
