# Alcance y seguridad

- Durante la fase offline se permite consultar fuentes públicas, descargar el IPSW oficial, inspeccionarlo localmente y probar herramientas con datos locales. El tráfico de esta fase se limita a fuentes públicas.
- Cualquier conexión con el Apple TV o el VPS, emparejamiento, USB, cambio de configuración, perfil, certificado, DNS, restauración, actualización, DFU, escritura persistente o despliegue requiere autorización posterior del propietario. El análisis de jailbreak se limita a compatibilidad documental y consecuencias arquitectónicas.
- Las PoC usan archivos sintéticos. El origen XML pertenece a `.invalid` y el mock resuelve las transiciones por nombre de archivo en memoria. El validador XML usa el XSD local con resolución de entidades y red desactivadas.
- La extracción exige la huella del DMG descifrado, comprueba el catálogo de HFSX y copia archivos regulares a un directorio nuevo. Conserva la imagen original como referencia para atributos del volumen y enlaces.
- Las pruebas futuras de HTTPS deben validar CA, reloj, nombre y SNI. Para YouTube se evalúa el reproductor oficial con sus requisitos de identificación, atribución y reproducción íntegra. Las conversiones multimedia se reservan para fuentes que autoricen ese tratamiento.
- Las credenciales de emparejamiento pertenecen al usuario y se guardan fuera de Git. Anonimizar número de serie, UDID, cuenta, tokens, registros y dirección local antes de compartir capturas.
- Para publicar un hito, examinar el índice y el historial de la rama. Mantener fuera los binarios, el firmware, los SDK, las rutas personales y los secretos. Si hay datos sensibles en un commit previo, detener la publicación y conservar el historial para revisión.
