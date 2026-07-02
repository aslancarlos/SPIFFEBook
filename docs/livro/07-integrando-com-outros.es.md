# Capítulo 7 — Integrando con Otros

*SPIFFE fue diseñado desde cero para ser conectable (pluggable) y extensible. Este capítulo presenta las integraciones más comunes, con una visión general de alto nivel y una estrategia para conducir el trabajo de integración.*

## Habilitando Software para Usar SVIDs

Hay muchas opciones al considerar cómo adaptar el software para usar SVIDs. La tabla siguiente presenta una visión comparativa de los enfoques principales:

|  |  |  |  |
|----|----|----|----|
| **Enfoque** | **Cuándo usar** | **Ventajas** | **Desafíos** |
| **🔧 Soporte nativo SPIFFE** | Servicios nuevos o fácilmente refactorizables; sensibles a la latencia; que necesitan control granular en la capa de aplicación. | Máximo control y flexibilidad | Requiere modificación del código fuente |
| **🔀 Proxies SPIFFE-aware (Envoy, Ghostunnel)** | Código de terceros no modificable; costo de refactorización muy alto. | Sin alteración en el código de la aplicación | Overhead adicional de proxy; la seguridad entre el proxy y la app debe garantizarse en proxies standalone |
| **🕸 Service Mesh** | Entornos con múltiples lenguajes; cuando se necesita gestión de proxies a escala. | Inyección y gestión automática de proxies | Complejidad operativa; riesgo de falla catastrófica si el mesh se rompe |
| **🤝 Programas helper (SPIFFE Helper)** | Apps que soportan TLS mediante archivos en disco (MySQL, PostgreSQL, NGINX, Apache). | Sin modificación de código; amplia compatibilidad | Menos granularidad; no permite filtrar por SPIFFE ID específico |

## Soporte nativo a SPIFFE

Este enfoque requiere la modificación de los servicios existentes para volverlos SPIFFE-aware. Es la opción preferente cuando las modificaciones necesarias son mínimas o pueden introducirse en una biblioteca o framework común usado en los servicios de la aplicación. La integración nativa es el mejor enfoque para servicios del plano de datos sensibles a la latencia, o para servicios que desean utilizar identidad en la capa de aplicación.

SPIFFE proporciona bibliotecas, como GO-SPIFFE (para Go) y JAVA-SPIFFE (para Java), que facilitan el desarrollo de workloads habilitados para SPIFFE. Estas bibliotecas tienen ejemplos de uso de SPIFFE con clientes y servidores gRPC y HTTPS. No está limitado a Go y Java — hay esfuerzos comunitarios en marcha para bibliotecas SPIFFE en Python, Rust y C.

## Proxies SPIFFE-aware

Cuando el costo de refactorización se considera demasiado alto, o el servicio ejecuta código de terceros que no puede modificarse, la opción pragmática es colocar un proxy que soporte SPIFFE frente a la aplicación. Dependiendo del modelo de despliegue, puede ser un proxy standalone o un conjunto de proxies colocalizados. Los proxies colocalizados tienen la ventaja de que el tráfico entre el proxy y el servicio no seguro permanece local — con proxies standalone, la seguridad entre el proxy y la aplicación aún debe garantizarse.

### Ghostunnel

Ghostunnel es un proxy L3/L4 con soporte nativo completo a toda la especificación SPIFFE, incluyendo soporte a la SPIFFE Workload API y Federation. Es la mejor opción para aplicaciones que no necesitan funcionalidades L7.

### Envoy

Para aplicaciones que requieren funcionalidades L7, se recomienda Envoy. Aunque Envoy no soporta nativamente la SPIFFE Workload API, SPIRE implementa la Secret Discovery Service API (SDS API) — una API de Envoy usada para recuperar y mantener certificados y claves privadas. Por medio de la SDS API, SPIRE puede enviar certificados TLS, claves privadas y certificados de CA confiables directamente a Envoy, encargándose de la rotación de las claves y certificados de corta duración sin necesidad de reinicio.

![Figura](media/image49.png)

*Figura 7.1: Diagrama de alto nivel de dos proxies Envoy entre dos servicios, usando la implementación SDS del SPIRE Agent para establecer mTLS.*

## Service Mesh

Los proxies L7, como Envoy, pueden realizar muchas funciones además de la seguridad SPIFFE — como descubrimiento de servicios, autorización de solicitudes y balanceo de carga. Un service mesh es un despliegue orientado de una flota de proxies y de un plano de control asociado. Típicamente permiten la inyección y la configuración automáticas de proxies colocalizados a medida que los workloads se despliegan.

La mayoría de las implementaciones de service mesh utilizan autenticación SPIFFE para el tráfico servicio a servicio. Algunos usan SPIRE para esto; otros implementaron proveedores de identidad SPIFFE específicos para sus productos. Los service meshes no son alternativas directas a SPIFFE/SPIRE — son complementarios, con SPIFFE/SPIRE actuando como la solución de identidad para abstracciones de nivel más alto en el mesh.

## Programas Helper

Para workloads que no soportan nativamente la SPIFFE Workload API, pero que sí soportan el uso de certificados para autenticación, un programa helper corriendo junto al workload puede hacer de puente. SPIFFE Helper obtiene SVIDs de la Workload API y los escribe en disco, donde pueden ser leídos por la aplicación. El helper continúa ejecutándose, garantizando que los certificados en disco se actualicen continuamente a medida que se ejecuta. Cuando ocurre una actualización, el helper puede señalizar la aplicación o ejecutar un comando configurable.

Muchas aplicaciones listas para usar que soportan TLS pueden configurarse para usar SPIFFE de esta forma — como MySQL, PostgreSQL, Apache HTTPD y NGINX. Herramientas de línea de comandos, como openssl, x509curl y grpcurl, también pueden usarse.

<p><strong>⚠ Limitación de SPIFFE Helper</strong></p>
<p>Este enfoque ofrece menos flexibilidad que la integración nativa. Por ejemplo, al usar SPIFFE Helper para configurar Apache HTTPD para mTLS, no es posible configurar mod_ssl para aceptar únicamente clientes con SPIFFE IDs específicos.</p>

**Usando SVIDs con software no SPIFFE-aware**

Como los SVIDs se basan en tipos de documentos conocidos, es relativamente común encontrar software que soporta el tipo de documento, pero no es necesariamente SPIFFE-aware. SPIFFE/SPIRE fue diseñado para manejar bien este caso.

## Uso Dual del X509-SVID

Muchos sistemas no-SPIFFE soportan TLS o mTLS, pero dependen de certificados con información de identidad en el Common Name (CN) del subject o en un DNS name en la extensión Subject Alternative Name (SAN). SPIRE soporta la emisión de certificados X.509 con valores específicos de CN y DNS SAN configurables por workload (como parte de un registration entry).

Esto permite el uso de X509-SVIDs con software que no entiende directamente cómo usar SPIFFE IDs. Por ejemplo, los clientes HTTPS frecuentemente esperan que el certificado presentado corresponda al nombre DNS de la solicitud. En otro ejemplo, MySQL y PostgreSQL pueden usar el Common Name para identificar un cliente mTLS. Aprovechando esta característica de SPIRE, estos casos de uso pueden atenderse con los mismos SVIDs usados para casos de uso SPIFFE.

## Uso Dual del JWT-SVID

De forma similar al X509-SVID, los JWT-SVIDs también soportan este tipo de dualidad. Mientras que los JWT-SVIDs usan el claim estándar subject (sub) para almacenar el SPIFFE ID, la metodología de validación es similar y compatible con OpenID Connect (OIDC).

La API de Federation de SPIFFE expone claves públicas por medio de un documento JWKS, servido por un endpoint HTTPS — el mismo mecanismo usado para obtener claves públicas para validación de OIDC. Así, cualquier tecnología que soporte OIDC Identity Federation también soportará la aceptación de JWT-SVIDs, independientemente de si es SPIFFE-aware.

<p><strong>🔗 Integración con AWS IAM vía OIDC</strong></p>
<p>Configurando IAM en una cuenta AWS para aceptar identidades de SPIRE como proveedor de identidad OIDC, se vuelve posible usar JWT-SVIDs de la SPIFFE Workload API para asumir roles de AWS IAM. Esto es particularmente poderoso cuando el workload que necesita acceder a recursos AWS no está corriendo en AWS — eliminando efectivamente la necesidad de almacenar, compartir y gestionar AWS access keys de larga duración.</p>

**Qué construir sobre SPIFFE**

*Una vez que SPIFFE existe como base de identidad universal en su ecosistema, es momento de pensar en qué construir sobre él. Las posibilidades descritas a continuación no están necesariamente listas para usar — algunas piezas de integración necesitarán ser implementadas, y los detalles varían de un despliegue a otro.*

## Logging, Monitoreo y Observabilidad

SPIFFE puede proporcionar prueba verificable de identidad a otros sistemas — lo que es una ventaja para los siguientes componentes:

- Infraestructura de métricas

- Infraestructura de logging

- Observabilidad distribuida

- Medición de uso (metering)

- Rastreo distribuido (distributed tracing)

Usted puede usar SVIDs para garantizar comunicación segura cliente-servidor en estos sistemas. Pero también puede enriquecer todos estos componentes con el SPIFFE ID, lo que trae ventajas como correlacionar eventos en múltiples plataformas y runtimes, identificar aplicaciones que aún no usan identidades SPIFFE, y detectar anomalías operativas y ataques en cualquier punto de la infraestructura.

## Auditoría

Para cualquier sistema de seguridad construido sobre SPIRE, los logs no son solo información — son evidencia de lo que ocurrió. Tener un lugar centralizado para almacenar logs es esencial para el análisis forense en caso de incidente.

SPIFFE puede enriquecer los datos de auditoría proporcionando no-repudio por medio de llamadas autenticadas a sistemas de auditoría centralizados. Por ejemplo, al usar un X509-SVID y mTLS para establecer sesiones con sistemas de auditoría, podemos tener certeza del origen de cada línea de log — los atacantes no pueden simplemente manipular labels u otros datos enviados.

## Certificate Transparency

Certificate Transparency (CT) ayuda a detectar ataques a la infraestructura de certificados, proporcionando un framework abierto para monitorear y auditar certificados X.509 en tiempo casi real. Permite detectar certificados obtenidos de forma maliciosa a partir de una CA comprometida, además de identificar CAs deshonestas que emiten certificados indebidamente. (véase: https://www.certificatetransparency.org/what-is-ct)

Existen diferentes posibilidades de integración de SPIRE con Certificate Transparency. Una de ellas es registrar información sobre todos los certificados emitidos por el sistema, protegidas por un mecanismo criptográfico especial conocido como Merkle Tree Hashes, para prevenir adulteraciones. Otro enfoque es aplicar CT a todos los sistemas, impidiendo conexiones TLS y mTLS con aplicaciones que no tengan información de certificado registrada en el servidor CT.

## Seguridad de la Cadena de Suministro (Supply Chain Security)

Aunque la mayor parte de la cobertura del uso previsto de SPIFFE se concentra en la seguridad de las comunicaciones entre sistemas de software en tiempo de ejecución, también es crítico proteger el software durante las etapas anteriores al despliegue. Los compromisos de la cadena de suministro son un vector de ataque real — es deseable proteger la integridad de la cadena de suministro de software para impedir que actores maliciosos introduzcan backdoors o bibliotecas vulnerables en el código.

Usted puede considerar usar SPIFFE para proporcionar la root of trust para firma y emitir identidades para los componentes de software de los sistemas de cadena de suministro. Esto puede funcionar en conjunto con software complementario, como The Update Framework (TUF), servicios de firma de artefactos, como Notary, o logs de cadena de suministro, como In-Toto.

Es posible integrar SPIRE con componentes de supply chain en dos niveles: identificando los diferentes elementos del sistema para proteger la maquinaria y el plano de control; y garantizando que solo binarios de procedencia conocida reciban identidades, personalizando selectors — por ejemplo, verificando metadatos de supply chain por medio de workload attestors personalizados.

## Integrando SPIFFE para Usuarios

El foco principal de la arquitectura SPIFFE y SPIRE es la identidad de software. La identidad del usuario no se considera, ya que el problema está bien resuelto, y hay diferencias significativas en la forma en que la identidad se emite para humanos versus software. Dicho esto, esto no significa que usted no pueda distribuir identidades SPIFFE a usuarios.

## Identidad Verificable para Usuarios

¿Cómo deben interactuar los usuarios en un ecosistema habilitado para SPIFFE? Recuerde que SPIFFE significa "Secure Production Identity Framework for Everyone". Aunque la mayor parte de este libro se enfoca en identidad para software, es igualmente válido e incluso deseable que se den SVIDs a los usuarios — permitiendo que todo lo que los workloads pueden hacer con SVIDs también pueda ser hecho por personas, como acceso vía mTLS a servicios. Esto es especialmente útil para desarrolladores que necesitan acceder a los mismos recursos que sus softwares usarán después del despliegue.

Así como la especificación SPIFFE es abierta respecto al esquema de SPIFFE IDs, depende de usted cómo representar a los humanos. Puede ser suficiente tener el nombre de usuario como ruta del SPIFFE ID:

<p>spiffe://ejemplo.com/users/zero_the_turtle</p>
<p># O con un trust domain separado para usuarios:</p>
<p>spiffe://users.ejemplo.com/zero_the_turtle</p>

En un escenario ideal, su proveedor SSO existente es capaz de emitir JWTs para sus usuarios (como un proveedor de identidad OIDC). En ese caso, si puede configurar el claim sub para usar un SPIFFE ID, puede que no sea necesario realizar ningún trabajo adicional para generar SVIDs para sus usuarios.

Si no es posible obtener JWTs SPIFFE directamente del proveedor de identidad, pero usted tiene un token de identidad verificable, puede utilizar un attestor SPIRE personalizado que acepte ese token como medio rudimentario de attestation. Como último recurso, puede construir un servicio integrado a su solución SSO existente que produzca SVIDs para los usuarios con base en su sesión autenticada. (https://github.com/JackOfMostTrades/spiffe-user-demo)

![Figura](media/image50.png)

*Figura 7.2: Ejemplo de uso de un token de ID OIDC para autenticación en SPIRE.*

## Usando SPIFFE y SPIRE con SSH

OpenSSH soporta autenticación con autoridades de certificación y certificados. Aunque el formato de los certificados OpenSSH es diferente del X.509, es posible construir un servicio para crear certificados SSH usando SVIDs como mecanismo de autenticación — permitiéndole utilizar sus identidades SPIFFE también para SSH.

Vea más en https://github.com/openssh/opensshportable/blob/master/PROTOCOL.certkeys

Para usuarios que necesitan acceso SSH a workloads en el ecosistema, este modelo proporciona credenciales efímeras, de corta duración y auditables para acceso SSH, además de un único punto de control para aplicar políticas de control de acceso o autenticación multifactor. También permite que los workloads recuperen certificados SSH del lado del servidor (host), eliminando la necesidad de que los usuarios confirmen la confianza en una clave de host desconocida en la primera conexión.

![Figura](media/image51.png)

*Figura 7.3: Usando SVIDs para inicializar certificados SSH.*

## Interfaces Web de Microservicios

Aunque la mayor parte de este libro trata de la autenticación workload-a-workload, frecuentemente también hay necesidad de que los usuarios se autentiquen ante workloads vía navegador. Proporcionar una buena experiencia requiere un puente entre una forma de autenticación compatible con el navegador y la autenticación mTLS de SPIFFE.

La manera más fácil de lograr esto es tener un puerto de API que use mTLS y otro que acepte un método de autenticación compatible con navegador, como un mecanismo SSO basado en la web u OAuth2/OIDC. Un filtro posautenticación para solicitudes en el puerto secundario debe proporcionar una capa de traducción entre el principal de autenticación basado en el navegador y un SPIFFE ID correspondiente — garantizando que la aplicación subyacente sea agnóstica al mecanismo específico de autenticación utilizado.
