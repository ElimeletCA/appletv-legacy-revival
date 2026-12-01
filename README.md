# AppleTV Legacy Revival

Investigación y prototipos para recuperar un Apple TV de tercera generación discontinuado como reproductor controlado con mando IR. La prioridad es la autonomía del dispositivo. El primer gran objetivo funcional es consultar y reproducir YouTube mediante interfaces oficiales. Un VPS se contempla como último recurso si se demuestra una dependencia técnica.

El objetivo es **A1427 / AppleTV3,1 / J33AP**, build **12H1006**. Se verificaron offline la extracción del firmware, pantallas XML, navegación simulada, cuatro muestras multimedia y un objeto ARMv7. M2 añadió el código de una appliance Objective-C para probar el catálogo y AVPlayer con archivos locales. Quedan pendientes el enlace con el SDK y el enlazador históricos, el punto de entrada en el firmware original, la carga del bundle, el mando y la reproducción en hardware. El IFrame oficial de YouTube permanece sin validar en el equipo.

El proyecto es independiente y carece de afiliación con Apple, Google, YouTube o Plex. El código original se ofrece bajo licencia MIT. El build reutiliza un subconjunto del Kit de PlexATV3. PlexConnect y pyatv aportan referencias de XML y control, y las fuentes documentan los proyectos consultados y sus licencias.

- [Informe de la primera ejecución](reports/primera-ejecucion.md)
- [M2 · Aplicaciones nativas](reports/m2-aplicaciones-nativas.md) y [continuación](HANDOFF.md)
- [Estado](STATUS.md) y [criterios de los hitos](ROADMAP.md)
- [Matriz de decisiones](DECISIONS.md) y [fuentes](SOURCES.md)
- [Reproducción del análisis y las pruebas](docs/reproducir-offline.md)
- [Procedimiento de validación física futura](docs/validacion-fisica.md)
- [Build local en macOS](docs/m2-build-macos.md)
- [Licencia MIT](LICENSE) y [avisos de terceros](THIRD_PARTY_NOTICES.md)
- [Ejemplo XML sintético validado](fixtures/backrow/catalogue.xml)

El IPSW original, el rootfs y los medios generados se conservan localmente bajo rutas excluidas de Git. Los JSON de `firmware/metadata` contienen identificación, rutas, huellas y metadatos de análisis.
