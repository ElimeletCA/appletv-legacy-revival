# M14 · Navegación autónoma por IR

## Línea de base

**VALIDADO-FÍSICO:** el A1427 / 12H1006, conectado por Wi-Fi, reprodujo por AirPlay el MP4 HTTPS de Dokploy con imagen y audio. Pausa y reanudación por IR funcionaron. **M13 · NO VERIFICADA por decisión del propietario:** se omite la continuidad tras desconectar el emisor y la atribución de nuevas descargas al Apple TV. El inicio externo queda fuera del criterio de M14.

**Avance global: 32 %.**

## Reorientación: rutas A, B y C

La prueba de álbumes Flickr queda descartada por decisión del propietario. La reproducción histórica en Flickr se conserva como evidencia, sin usar ese servicio para el catálogo.

| Ruta | Evidencia específica | Qué falta y qué puede hacer el VPS |
| --- | --- | --- |
| A · Legacy Revival nativa | El bundle M2/M4.1 está compilado y verificado. Legacy iOS Kit cita A1427 y el build 12H1006 para un entorno modificado. PlexATV3 declara A1427 / 7.x e identifica BeigeList como cargador de appliances de terceros | La compatibilidad declarada del entorno, la disponibilidad del hardware auxiliar y la aceptación del bundle por un cargador son requisitos distintos. No hay instalación stock acreditada ni prueba de carga y persistencia de nuestro bundle en esa combinación. Dokploy puede servir contenido, con la carga a cargo del dispositivo |
| B · Arquitectura PlexConnect | Su matriz de 2015 enumera Apple TV 3 y software 7.x. Esa evidencia antecede 12H1006. El proyecto separa DNS, servidor de interfaz, conversión XML, y URLs de medio que el cliente reproduce. Su entrada histórica dependía de desviar peticiones de un canal existente y de la confianza TLS para ese canal | Caddy, XML, JPEG, MP4 y Traefik ya son desplegables. Un dominio propio resuelve y sirve el contenido, con la integración inicial todavía pendiente. Un mecanismo soportado de aprovisionamiento serviría aunque no hubiera cuadro para introducir URL. La ruta de sustitución de dominios queda fuera del proyecto |
| C · Clientes comunitarios | Blackb0x-- declara restaurar soporte de appliances en Lowtide y reporta Kodi con Jellyfin Lite. Su README etiqueta A1427 como 8.4.3. Nuestro A1427 devuelve 8.4.4 / 12H1006 por USB. El IPSW registra 8.4.3 como MarketingVersion. La nomenclatura por sí sola no acredita compatibilidad, carga ni persistencia. PlexATV3 es otro precedente con servidor remoto y cargador previo | Un servidor Jellyfin o Plex podría vivir en el VPS, pero no aporta el cliente de Inicio ni prueba persistencia. Las referencias XML de rpi-atv y atv3-samples son precedentes históricos, sin registro soportado demostrado para el build exacto |

**Siguiente experimento documental, sin dispositivo.** Contrastar una evidencia de registro de una appliance o de un host XML por un mecanismo soportado o en un entorno ya autorizado. Exigir modelo AppleTV3,1, build 12H1006, nombre/revisión del cargador o interfaz y una prueba de catálogo remoto desde Inicio tras reinicio. Si aparece un anfitrión soportado en stock, la primera prueba autorizada reutiliza los tres MP4 de Dokploy y mide Inicio → lista → selección por IR → imagen/audio → regreso. Una prueba positiva en un entorno modificado abre A o C con autorización separada. Sin esa evidencia, añadir DNS o sustituir el backend no aporta un punto de entrada.

[Compatibilidad histórica PlexConnect](https://github.com/iBaa/PlexConnect/wiki/Supported-Apple-TV-devices-and-firmwares) · [PlexATV3](https://github.com/huguesdelamure/PlexATV3) · [Fuentes del proyecto](../SOURCES.md#proyectos)
