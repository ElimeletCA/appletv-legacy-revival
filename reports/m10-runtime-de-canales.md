# M10 · Bloomberg y KORTV como referencias de arquitectura

## Qué acredita la evidencia

**Bloomberg · CONFIRMADO-FUENTE histórico.** Los desarrolladores describieron plantillas XML de Apple, backend Java/Tomcat propio y suministro de vídeo gestionado por Bloomberg. El kit se entregaba a socios. El catálogo incluía directo y bajo demanda. Las listas sincronizadas se anunciaron como plan. Falta acreditar importación de fuentes externas por el usuario o que el canal actual conserve exactamente aquella implementación. [Entrevista de 2013](https://9to5mac.com/2013/12/11/bloomberg-apple-tv-app-development/) · [Catálogo del lanzamiento](https://9to5mac.com/2013/12/11/bloom/)

**KORTV · CONFIRMADO-FUENTE histórico.** Un proveedor documentó la distribución de su canal por KORTV en Apple TV. La información actual describe canales y VOD del operador. El formato de interfaz del cliente legado y una función de importación permanecen sin acreditar. **VALIDADO-FÍSICO:** ambos reproducen vídeo en el A1427. Bloomberg acredita reproducción directa desde Internet con IR. [Proveedor histórico](https://www.wowtv.co.kr/NewsCenter/News/Read?articleId=A201405300387) · [Catálogo documentado por KORTV](https://app.kortv.com/faq)

**Comparación.** La PoC comparte el patrón de interfaz declarativa y origen de medios separado. Genera lista, detalle y reproductor XML, con transiciones JavaScript `atv.loadURL` simuladas. Su origen `.invalid` queda en el mock. La entrevista no identifica esos elementos ni selectores exactos para Bloomberg. XML podría evitar el cargador nativo si una interfaz autorizada admite nuestro catálogo. [PoC](../docs/reproducir-offline.md#poc-xml-y-medios)

## Prueba decisiva

Inspección solicitada de menús y Ajustes de ambas apps, sin introducir enlaces. Buscar y Favoritos sobre títulos del proveedor solo demuestran navegación. Si aparece una importación documentada, probar previa autorización un origen propio con un catálogo de dos entradas y un MP4 sintético. Una función limitada a abrir un vídeo acredita solo reproducción. **Vía propia en stock no acreditada.** Compartir en casa sigue siendo la opción documentada para nuestra biblioteca con un ordenador como fuente. [Apple](https://support.apple.com/en-us/108958)
