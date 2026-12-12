# M14 · Navegación autónoma por IR

## Línea de base

**VALIDADO-FÍSICO:** el A1427 / 12H1006, conectado por Wi-Fi, reprodujo por AirPlay el MP4 HTTPS de Dokploy con imagen y audio. Pausa y reanudación por IR funcionaron. **M13 · NO VERIFICADA por decisión del propietario:** se omite la continuidad tras desconectar el emisor y la atribución de nuevas descargas al Apple TV. El inicio externo queda fuera del criterio de M14.

## Decisión

- **Flickr · candidato principal.** La unidad ya reprodujo vídeo en Flickr. El proveedor documentó álbumes y vídeos de usuario en su cliente legado. La disponibilidad actual del álbum propio y del acceso a la cuenta en 12H1006 requiere verificación. Las tres muestras existentes de ocho segundos son MP4 H.264 y caben en los límites documentados para una cuenta gratuita. [Cliente legado](https://blog.flickr.net/?p=56584) · [Formatos y límites](https://www.flickrhelp.com/hc/en-us/articles/4404079649300)
- **Fotos de iCloud · alternativa pendiente.** El icono está presente. Apple documenta vídeo en Álbumes compartidos para Apple TV 4K. Falta evidencia de disponibilidad actual en este A1427. [Documentación de Apple](https://support.apple.com/guide/tv/view-shared-albums-atvba33d9fa3/tvos)
- **Catálogo propio en Dokploy · servidor implementado.** El acceso HTTPS a medios quedó validado en una reproducción iniciada externamente. Una prueba autónoma requiere que una app integrada admita el origen XML propio. Esa entrada sigue sin acreditar. Compartir en casa requiere un ordenador como fuente y queda fuera del criterio. [Estado de apps integradas](https://support.apple.com/es-la/102348) · [Compartir en casa](https://support.apple.com/en-us/108958)

## PoC física mínima

El propietario abrió Flickr desde Inicio y vio Explorar, Tu Flickr y Buscar. Falta verificar qué muestra Tu Flickr y si un álbum propio es accesible mediante IR. [Portal oficial de vinculación](https://www.flickr.com/appletv) Si hace falta preparar un álbum, usar una cuenta autorizada y únicamente las muestras sintéticas `480p.mp4`, `720p.mp4` y `1080p.mp4`. Subidas, publicación y cambios de cuenta requieren autorización específica. Tras la preparación, dejar de usar Mac y teléfono. Desde Inicio tras despertar el Apple TV, abrir Flickr, localizar el álbum, comprobar que figuran los tres títulos, seleccionar uno, verificar imagen y sonido, regresar con Menú y seleccionar un segundo título. Registrar cada etapa.

Un PASS acredita navegación autónoma por un catálogo propio alojado en Flickr. Abrir nuestra interfaz XML o servir los vídeos desde Dokploy vía ese catálogo son resultados independientes. M14 queda pendiente de esa prueba física. **Avance global: 32 %.**

## Reorientación: rutas A, B y C

La prueba de álbumes Flickr queda descartada por decisión del propietario. La reproducción histórica en Flickr se conserva como evidencia, sin usar ese servicio para el catálogo.

| Ruta | Evidencia específica | Qué falta y qué puede hacer el VPS |
| --- | --- | --- |
| A · Legacy Revival nativa | El bundle M2/M4.1 está compilado y verificado. Legacy iOS Kit cita A1427 y el build 12H1006 para un entorno modificado. PlexATV3 declara A1427 / 7.x y depende de un cargador de appliances separado | La compatibilidad declarada del entorno, la disponibilidad del hardware auxiliar y la aceptación del bundle por un cargador son requisitos distintos. No hay instalación stock acreditada ni prueba de carga y persistencia de nuestro bundle en esa combinación. Dokploy puede servir contenido, con la carga a cargo del dispositivo |
| B · Arquitectura PlexConnect | Su matriz de 2015 enumera Apple TV 3 y software 7.x. Esa evidencia antecede 12H1006. El proyecto separa DNS, servidor de interfaz, conversión XML, y URLs de medio que el cliente reproduce. Su entrada histórica dependía de desviar peticiones de un canal existente y de la confianza TLS para ese canal | Caddy, XML, JPEG, MP4 y Traefik ya son desplegables. Un dominio propio resuelve y sirve el contenido, con la integración inicial todavía pendiente. Un mecanismo soportado de aprovisionamiento serviría aunque no hubiera cuadro para introducir URL. La ruta de sustitución de dominios queda fuera del proyecto |
| C · Clientes comunitarios | El fork Blackb0x-- declara soporte para A1427 y un port de Kodi con Jellyfin Lite. Es evidencia del mantenedor para un entorno modificado, no prueba independiente en nuestro build. PlexATV3 es otro precedente con servidor remoto y cargador previo | Un servidor Jellyfin o Plex podría vivir en el VPS, pero no aporta el cliente de Inicio ni prueba persistencia. Las referencias XML de rpi-atv y atv3-samples son precedentes históricos, sin registro soportado demostrado para el build exacto |

**Siguiente experimento documental, sin dispositivo.** Contrastar una evidencia de registro de una appliance o de un host XML por un mecanismo soportado o en un entorno ya autorizado. Exigir modelo AppleTV3,1, build 12H1006, nombre/revisión del cargador o interfaz y una prueba de catálogo remoto desde Inicio tras reinicio. Si aparece un anfitrión soportado en stock, la primera prueba autorizada reutiliza los tres MP4 de Dokploy y mide Inicio → lista → selección por IR → imagen/audio → regreso. Una prueba positiva en un entorno modificado abre A o C con autorización separada. Sin esa evidencia, añadir DNS o sustituir el backend no aporta un punto de entrada.

[Compatibilidad histórica PlexConnect](https://github.com/iBaa/PlexConnect/wiki/Supported-Apple-TV-devices-and-firmwares) · [PlexATV3](https://github.com/huguesdelamure/PlexATV3) · [Fuentes del proyecto](../SOURCES.md#proyectos)
