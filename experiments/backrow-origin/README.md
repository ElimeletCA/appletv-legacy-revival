# Origen XML de laboratorio

El preparador reutiliza el generador de la PoC y las muestras sintéticas existentes. Escribe siete páginas XML, tres JPEG y tres MP4 en `.local/m11/site`. Todas las URLs de prueba apuntan a `catalogo.legacy-revival.test`. El Caddyfile está limitado al loopback del Mac y el puerto 8443.

## Reproducir el ensayo local

Se usaron Python 3, OpenSSL y [Caddy 2.11.9 para macOS arm64](https://github.com/caddyserver/caddy/releases/tag/v2.11.9), descargado y verificado por SHA-256. Ejecutar desde la raíz con Caddy disponible en el PATH.

```sh
python3 experiments/backrow-origin/prepare_lab.py
umask 077
mkdir -p .local/m11/tls
openssl req -x509 -newkey rsa:2048 -nodes -days 1 -subj '/CN=Legacy Revival Lab CA' \
  -addext 'basicConstraints=critical,CA:TRUE' -addext 'keyUsage=critical,keyCertSign,cRLSign' \
  -addext 'subjectKeyIdentifier=hash' -keyout .local/m11/tls/ca.key -out .local/m11/tls/ca.pem
openssl req -new -newkey rsa:2048 -nodes -subj '/CN=catalogo.legacy-revival.test' \
  -keyout .local/m11/tls/site.key -out .local/m11/tls/site.csr
cat > .local/m11/tls/site.ext <<'CERT'
basicConstraints=critical,CA:FALSE
keyUsage=critical,digitalSignature,keyEncipherment
subjectKeyIdentifier=hash
authorityKeyIdentifier=keyid,issuer
subjectAltName=DNS:catalogo.legacy-revival.test
extendedKeyUsage=serverAuth
CERT
openssl x509 -req -days 1 -in .local/m11/tls/site.csr -CA .local/m11/tls/ca.pem \
  -CAkey .local/m11/tls/ca.key -CAcreateserial -extfile .local/m11/tls/site.ext -out .local/m11/tls/site.pem
M11_CERT_FILE="$PWD/.local/m11/tls/site.pem" \
  M11_KEY_FILE="$PWD/.local/m11/tls/site.key" \
  M11_SITE_ROOT="$PWD/.local/m11/site" \
  M11_STORAGE_ROOT="$PWD/.local/m11/caddy-storage" \
  caddy run --config experiments/backrow-origin/Caddyfile --adapter caddyfile
```

Desde otra terminal, sin alterar el DNS del sistema ni instalar la CA de prueba:

```sh
curl --noproxy '*' --connect-to catalogo.legacy-revival.test:8443:localhost:8443 \
  --cacert .local/m11/tls/ca.pem --tlsv1.2 --tls-max 1.2 \
  https://catalogo.legacy-revival.test:8443/index.xml
curl --noproxy '*' --connect-to catalogo.legacy-revival.test:8443:localhost:8443 \
  --cacert .local/m11/tls/ca.pem --tlsv1.2 --tls-max 1.2 \
  --range 0-1023 -D - -o /dev/null https://catalogo.legacy-revival.test:8443/media/480p.mp4
```

El ensayo verificó las siete páginas, los enlaces de tres recorridos, las vistas previas y la entrega byte a byte de los MP4 con GET y rangos. También comprobó HEAD, 206, 404, 416, rechazo de la cadena sin la CA del laboratorio, rechazo de un nombre diferente y 16 solicitudes Range con cuatro clientes concurrentes. La CA se usó exclusivamente en el cliente del laboratorio. Las claves y materiales generados permanecen en el directorio local ignorado. [Resultados y decisión M11](../../reports/m11-origen-vps.md)
