# M7 · Diagnóstico físico dirigido

12 de diciembre de 2026 · A1427 / AppleTV3,1 / 12H1006.

**VALIDADO-FÍSICO.** Bloomberg reprodujo vídeo de Internet seleccionado exclusivamente por IR y sin iPhone, Mac, PC ni VPS. A3 observado para ese recorrido original. KORTV reprodujo vídeo. Sus dependencias y los controles de ambos canales quedan pendientes.

**Menú fotografiado, 16 iconos.** TV, Películas, Música, Ordenadores, Ajustes, Prime Video, CBS Sports, CBS News, TED, Bloomberg, Red Bull TV, Flickr, Fotos de iCloud, Podcasts, Radio y KORTV. YouTube no aparece en la imagen. TED y Podcasts son las próximas comprobaciones de catálogo si se necesitan.

**Diagnóstico.** El Arduino Junior Software Academy comunica con el Mac como Uno CDC, VID:PID `2341:0043`. USB host pendiente. El diagnóstico Micro-USB autorizado detectó el Apple TV en modo normal (`05ac:12a7`). Lockdown devolvió `AppleTV3,1`, versión interna `8.4.4` y build `12H1006` mediante pymobiledevice3 11.75.0 local, con lectura dirigida y sin iniciar emparejamiento. [Alcance del ensayo](../docs/validacion-fisica.md#diagnóstico-micro-usb-en-modo-normal)

**Decisión.** El runtime multimedia del firmware está acreditado. La arquitectura exacta de Bloomberg y KORTV queda indeterminada. Falta un mecanismo autorizado de carga para Legacy Revival. PlexATV3 publica un precedente físico y declara A1427/A1469, sin identificar conjuntamente modelo, build y revisión del cargador de la prueba revisada. **32 % global.** [Matriz](../DECISIONS.md#m7--referencia-de-reproducción-autónoma-en-stock) · [PlexATV3](https://github.com/huguesdelamure/PlexATV3/blob/cc928765034edac85797d74e46c012eaad196039/README.md)
