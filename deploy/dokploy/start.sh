#!/bin/sh
set -eu
if ! printf '%s\n' "${PUBLIC_ORIGIN:-}" | grep -Eq '^https?://[a-zA-Z0-9]([a-zA-Z0-9.-]*[a-zA-Z0-9])?(:[0-9]{1,5})?$' ||
   [ "$(printf '%s' "$PUBLIC_ORIGIN" | tr -d '\n')" != "$PUBLIC_ORIGIN" ]; then
    echo 'PUBLIC_ORIGIN must be an HTTP(S) origin without a path or trailing slash' >&2
    exit 1
fi
for template in /opt/catalog/*.xml; do
    sed "s|https://legacy-revival.invalid|$PUBLIC_ORIGIN|g" "$template" > "/srv/${template##*/}"
done
exec caddy run --config /etc/caddy/Caddyfile --adapter caddyfile
