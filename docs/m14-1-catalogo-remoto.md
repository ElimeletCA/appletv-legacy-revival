# M14.1 · Catálogo HTTPS en la appliance

Dokploy genera `/catalogue.json` junto al XML y a los tres pares MP4/JPEG existentes. El esquema v1 exige exactamente tres entradas con `title`, `description`, `thumbnail` y `video`. Los dos últimos campos son rutas simples bajo `/media/` y se resuelven en el mismo origen HTTPS. El cliente conserva el flujo BackRow y AVPlayer de M4.1. El catálogo local está disponible durante la carga y ante un fallo de conexión o del manifiesto. Izquierda vuelve al catálogo local desde la lista remota. Play/Pausa en la lista refresca o reintenta. Seleccionar en un detalle reintenta el vídeo tras un fallo de reproducción. Menú vuelve del vídeo al detalle y del detalle a la lista. Las miniaturas se cargan al abrir el detalle.

Configurar `LR_CATALOGUE_URL` al construir, con la URL HTTPS de `/catalogue.json` del origen autorizado. Sin esa variable el bundle usa solo los medios locales. Para preservar el bundle anterior, fijar `LR_BUILD_DIR` a una ruta absoluta nueva bajo el directorio de build ignorado. Se mantienen los requisitos de [construcción M4.1](m2-build-macos.md). El [despliegue Dokploy](../deploy/dokploy/README.md) ya se verificó. La app usa validación TLS del sistema. El éxito de AirPlay con HTTPS no sustituye una prueba de Foundation y AVPlayer dentro de la appliance.

## Verificación offline reproducible

Desde la raíz, con ffmpeg, ffprobe y Xcode disponibles:

```sh
mkdir -p .local/m14-1
stage=$(mktemp -d "$PWD/.local/m14-1/payload.XXXXXX")
rmdir "$stage"
python3 deploy/dokploy/build.py "$stage"
xcrun clang -fobjc-arc -framework Foundation experiments/native-client/remote_catalogue.m \
  experiments/native-client/test_remote_catalogue.m -o .local/m14-1/test-remote
.local/m14-1/test-remote "$stage/catalogue.json"
xcrun clang -Wall -Wextra -Werror experiments/native-client/catalogue.c \
  experiments/native-client/test_catalogue.c -o .local/m14-1/test-local
.local/m14-1/test-local
```

Se verificaron el manifiesto generado, el rechazo de referencias inseguras y la navegación local. El bundle M14.1 compiló, enlazó y pasó la verificación estructural ARMv7 con SDK 8.4 y ld64-242.2. Esta prueba no ejecuta BackRow ni las tareas HTTPS del cliente en el Apple TV. Quedan pendientes la carga autorizada en A1427 / 12H1006 y la ejecución física. BeigeList es el cargador citado por PlexATV3. El README de Blackb0x-- usa 8.4.3 para A1427, frente a 8.4.4 / 12H1006 en la lectura USB. La diferencia se registra en la [matriz M14](../reports/m14-navegacion-autonoma.md).

## Cierre y gate físico

El manifiesto desplegado devolvió HTTP 200 y el parser aceptó tres entradas. Las tres miniaturas y los tres MP4 devolvieron 206 a solicitudes de rango. El agente Python recibió 403. La causa no se verificó y el resultado no acredita incompatibilidad con Foundation o AVPlayer del A1427.

La compilación de laboratorio conservaba un dominio reservado de ejemplo. Ese valor bloqueaba la prueba contra el servicio real. Se construyó un candidato separado, bajo `experiments/native-client/build/m14.1-physical/`, que pasó la verificación ARMv7. Se comprobó en privado que su plist contiene el origen HTTPS autorizado. El candidato y los bundles de M4.1 y M14.1 de laboratorio quedan locales.

Para autorizar una prueba futura, acreditar primero un entorno y cargador compatibles con AppleTV3,1 / 12H1006. Registrar modelo, build y revisión del cargador. La prueba física posterior comprobará entrada en Inicio, catálogo remoto, selección por IR, vídeo, retorno y persistencia tras reinicio. Avance global: 35 %.
