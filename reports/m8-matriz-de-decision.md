# M8 · Matriz de decisión

12 de diciembre de 2026 · A1427 / 12H1006.

| Alternativa | Clasificación y evidencia nueva | Prueba decisiva, coste y evidencia esperada |
| --- | --- | --- |
| Tienda o instalación desde Menú principal | **Incompatible.** Apple limita 3.ª generación a apps integradas. El propietario verificó que todas las entradas listadas son visibles | Prueba completada, 0 USD. Sin anfitrión oculto |
| Otro anfitrión stock para XML/JS propio | **No demostrada.** La documentación de menú, App Store y administración tvOS no ofrece registro de contenido propio en este build | Identificar una interfaz de Apple que admita una URL propia en 12H1006. 0 USD |
| `.frappliance` con cargador autorizado | **Bloqueada por cargador.** El release PlexATV3 coincide en formato y comparte las nueve dependencias de Legacy Revival. Nueve nombres del contrato en Lowtide | En una unidad exacta con cargador ya autorizado, comprobar entrada en Inicio, reproducción y reinicio. 0 USD si ya existe el entorno. Acreditaría carga y persistencia |
| YouTube IFrame en anfitrión autorizado | **Potencialmente viable.** La entrada y widget públicos analizados son ES5. Los tres hosts aceptaron TLS 1.2 CBC con una raíz listada para iOS 8 | Probar HTML propio con `postMessage` y H.264/AAC, luego HTTPS y el IFrame oficial. 0 USD en un anfitrión autorizado existente. Aísla la primera etapa incompatible |
| Portar flujo web que exige ManagedMediaSource | **Incompatible** con la generación iOS 8.4. La API llegó en Safari 17 | Verificar API del anfitrión si se obtiene acceso. 0 USD. Distingue una exigencia del flujo concreto de los requisitos del IFrame |
| Mac o Arduino como sustituto del cargador | **No demostrada.** El SDK local y los binarios comparados acreditan construcción. La topología Uno de referencia distingue periférico USB serie de host | Exigir soporte legítimo publicado para host y para la carga exacta. 0 USD hasta disponer de él |
| Compartir en casa | **Viable con evidencia documental** para el diagnóstico del MP4 desde Ordenadores con un Mac como fuente. Queda pendiente su resultado físico | Ensayo opcional autorizado, 0 USD. Acreditaría el MP4 con dependencia del Mac |

**Siguiente paso.** Validar una entrada soportada o autorizada en el equipo exacto antes de modificar el bundle. La ruta de carga en stock sigue sin acreditarse. **32 % global.** [Evidencia y fuentes](../DECISIONS.md#m8--contraste-independiente)
