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
