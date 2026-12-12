# Diagnóstico multimedia en Dokploy

1. Crear un servicio **Docker Compose** con origen Git: [ElimeletCA/appletv-legacy-revival](https://github.com/ElimeletCA/appletv-legacy-revival), rama `main`, Compose Path `deploy/dokploy/docker-compose.yml`. El contexto del build es la raíz. El Dockerfile está en `deploy/dokploy/Dockerfile`.
2. En **Environment**, definir `PUBLIC_ORIGIN` como el origen HTTPS real del dominio propio, sin ruta ni barra final. Guardar el dato solo en el panel privado.
3. En **Domains → Add Domain**, configurar ese hostname, servicio `origin`, Container Port `80`, Path `/`, HTTPS activo y un certificado público válido. Apuntar el DNS autoritativo de ese hostname al VPS desde el proveedor DNS. No editar el DNS del televisor. Traefik gestiona el acceso exterior. [Configuración de dominios](https://github.com/Dokploy/terraform-provider-dokploy#-features)
4. Pulsar **Deploy**. Verificar servicio saludable, `/health` (200 y `ok`), `/`, `/index.xml`, `/catalogue.json` (cliente nativo M14.1), `/media/480p.mp4`, `/media/720p.mp4`, `/media/1080p.mp4`, `/media/continuidad-480p.mp4` y `/youtube.html`. Un GET con `Range: bytes=0-1023` sobre un MP4 debe responder 206.

`docker compose -f deploy/dokploy/docker-compose.yml build` genera los medios y su catálogo desde los scripts del repositorio. Compose solo declara el puerto interno 80. El arranque ajusta las URLs del catálogo al origen configurado. El XML y la sonda HTML siguen requiriendo un anfitrión compatible si se quieren abrir directamente en el televisor.

## Prueba AirPlay posterior

Con autorización separada para conectar desde el Mac, preparar pyatv en la LAN y elegir únicamente el A1427. Usar el emparejamiento normal AirPlay solo si el equipo lo solicita y se autoriza. Mantener la configuración de almacenamiento de pyatv fuera del repo y en un directorio privado. Ejecutar desde el Mac con las variables privadas `ATV_ID`, `ATV_HOST`, `PUBLIC_ORIGIN` y `PYATV_STORE` ya definidas:

```sh
umask 077
atvremote --scan-hosts "$ATV_HOST" --id "$ATV_ID" --protocol airplay \
  --storage file --storage-filename "$PYATV_STORE" \
  "play_url=${PUBLIC_ORIGIN}/media/continuidad-480p.mp4"
```

Si requiere emparejamiento, usa los mismos selectores y almacenamiento con el comando `pair`, siguiendo el PIN del televisor. Mantén su salida en privado. [Comandos oficiales de pyatv](https://pyatv.dev/documentation/atvremote/)

Realizar el primer intento con HTTPS y un certificado válido para el televisor. Aislar el acceso al clip en una ventana de prueba, sin abrirlo desde otros clientes. Anotar inicio, imagen y audio, pausa/reanudación por IR y momento en que se desconecta el emisor de la red. Dejar el Apple TV y el router conectados. Hay evidencia de descarga directa si el servidor registra una solicitud nueva de medios tras desconectar el emisor y el vídeo sigue avanzando. Continuar unos segundos por sí solo puede ser búfer. Si falla el intento HTTPS, un control HTTP separado y autorizado puede usar el mismo MP4 sintético sin credenciales. Verificar que Traefik realmente entrega el MP4 por HTTP sin redirigirlo para que el control sea interpretable. Restaurar la configuración normal del dominio tras el control.

Los logs del contenedor registran tiempo, duración, estado y tamaño de respuestas multimedia; excluyen datos de solicitud, direcciones, agentes y cabeceras. Mantenerlos privados, con rotación, sin activar logs detallados de Traefik. Compartir solo resultados agregados. AirPlay inicia externamente la reproducción: incluso si el televisor mantiene la descarga, la prueba no acredita navegación autónoma del catálogo.

## Validación desde un clon limpio

Se generó el contenido desde un clon Git limpio sin reutilizar medios del Mac. El clip de continuidad mide aproximadamente 120 segundos y contiene H.264 y AAC. Se comprobó el arranque de Caddy en macOS con rutas adaptadas al laboratorio, incluyendo reescritura del origen, estado 200, rangos 206, ruta ausente 404 y supresión de datos de solicitud en los logs. El Mac de prueba carece de motor Docker. Queda pendiente ejecutar el build de la imagen y el healthcheck del contenedor en Dokploy.
