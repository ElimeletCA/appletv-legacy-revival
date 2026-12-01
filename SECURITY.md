# Alcance y seguridad

- Durante la fase offline se permite consultar fuentes públicas, descargar el IPSW oficial, inspeccionarlo localmente y probar herramientas con datos locales. El tráfico de esta fase se limita a fuentes públicas.
- Cualquier conexión con el Apple TV o el VPS, emparejamiento, USB, cambio de configuración, perfil, certificado, DNS, restauración, actualización, DFU, escritura persistente o despliegue requiere autorización posterior del propietario. El análisis de jailbreak se limita a compatibilidad documental y consecuencias arquitectónicas.
- Las PoC usan archivos sintéticos. El origen XML pertenece a `.invalid` y el mock resuelve las transiciones por nombre de archivo en memoria. El validador XML usa el XSD local con resolución de entidades y red desactivadas.
- La extracción exige la huella del DMG descifrado, comprueba el catálogo de HFSX y copia archivos regulares a un directorio nuevo. Conserva la imagen original como referencia para atributos del volumen y enlaces.
- Las pruebas futuras de HTTPS deben validar CA, reloj, nombre y SNI. Para YouTube se evalúa el reproductor oficial con sus requisitos de identificación, atribución y reproducción íntegra. Las conversiones multimedia se reservan para fuentes que autoricen ese tratamiento.
- Las credenciales de emparejamiento pertenecen al usuario y se guardan fuera de Git. Anonimizar número de serie, UDID, cuenta, tokens, registros y dirección local antes de compartir capturas.
- Para publicar un hito, examinar el índice y el historial de la rama. Mantener fuera los binarios, el firmware, los SDK, las rutas personales y los secretos. Si hay datos sensibles en un commit previo, detener la publicación y conservar el historial para revisión.

## Política permanente de publicación

Quedan fuera de Git las IP públicas, privadas e IPv6 reales del propietario, dominios o subdominios personales, hostnames privados, endpoints de Dokploy y configuraciones del VPS. También quedan fuera usuarios y credenciales SSH, contraseñas, claves privadas, tokens, claves API, cookies, certificados privados, credenciales de emparejamiento, MAC, UDID, ECID, números de serie, SSID, BSSID, correos personales innecesarios, rutas personales, variables reales, registros o capturas de tráfico sin sanitizar, firmware y SDK propietarios.

Usar `ATV_HOST`, `VPS_HOST`, `VPS_IP`, `SSH_USER`, `API_TOKEN`, `example.invalid`, `192.0.2.10` o `2001:db8::10`. Las versiones, huellas y claves de firmware ya documentadas públicamente pueden citarse con fuente. Las excepciones del detector se fijan por ruta, categoría y SHA-256 de la línea con justificación pública en el código. Mantener el correo Git en el alias noreply de GitHub.

Desde la raíz, ejecutar `python tools/security/audit_publication.py --history` antes de publicar y revisar el diff que realmente se va a enviar. La herramienta revisa el árbol de trabajo, el índice y el historial alcanzable de commits. Devuelve 0 cuando pasa, 1 ante hallazgos y 2 ante un error. Todo resultado distinto de 0 detiene el push. El análisis es local. Los patrones no reconocen todos los secretos o dominios personales posibles, así que la revisión manual del contenido y de su procedencia es obligatoria. Para activar la segunda barrera local, revisar primero `git config --get core.hooksPath` y, si no hay hooks configurados, ejecutar `git config --local core.hooksPath tools/security/hooks`. Si ya existen, integrar la llamada en el pre-push existente.

Ante un secreto previamente publicado, detener la publicación, informar en privado omitiendo su valor y recomendar revocarlo o rotarlo. Conservar el historial hasta recibir autorización expresa para cualquier intervención sobre él.
