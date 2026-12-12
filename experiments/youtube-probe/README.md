# Prueba multimedia e IFrame oficial

Ejecutar desde la raíz con la muestra sintética de 480p ya preparada por el proyecto.

```sh
mkdir -p .local/youtube-probe
cp experiments/youtube-probe/index.html .local/youtube-probe/
cp experiments/multimedia/output/480p.mp4 .local/youtube-probe/sample.mp4
python3 -m http.server 8000 --bind localhost --directory .local/youtube-probe
```

Abrir [la prueba local](http://localhost:8000/) en Chrome. Pulsar el control del vídeo local. Abrir el IFrame y pulsar Reproducir cuando llegue `onReady`. El ID inicial corresponde al [ejemplo de la documentación de YouTube](https://developers.google.com/youtube/iframe_api_reference). Usar solo IDs propios o autorizados para inserción.

Para un anfitrión autorizado, conservar ambos archivos en el mismo origen HTTP(S) y la identificación legítima de dicho origen. Mantener Internet disponible para la API y el IFrame oficiales. La fila de protocolo describe la página de prueba. La fila HTTPS describe la carga del script oficial y no mide por separado las conexiones del medio. La prueba entre marcos verifica `postMessage` con el propio origen. La señal de audio y los fotogramas se midieron en el navegador del Mac. [Resultado M9](../../reports/m9-alternativas-funcionales.md)
