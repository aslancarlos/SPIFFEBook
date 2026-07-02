# Capítulo 4 — Introducción a los Conceptos SPIFFE y SPIRE

## ¿Qué es SPIFFE?

El Secure Production Identity Framework for Everyone (SPIFFE) es un conjunto de estándares open source para identidad de software. Para lograr una identidad de software interoperable, de forma agnóstica a las organizaciones y plataformas, SPIFFE define las interfaces y los documentos necesarios para obtener y validar la identidad criptográfica de manera totalmente automatizada.

SPIFFE se compone de cinco partes:

|  |  |
|----|----|
| **Componente** | **Descripción** |
| SPIFFE ID | Cadena en formato URI que representa de forma única la identidad de un servicio o workload. |
| SVID (SPIFFE Verifiable Identity Document) | Documento de identidad criptográficamente verificable que prueba la identidad de un servicio ante otro. Admite los formatos X509-SVID y JWT-SVID. |
| Workload API | API local en el nodo (no en red) usada por los workloads para obtener sus SVIDs y trust bundles sin necesitar autenticación previa. |
| Trust Bundle | Documento que contiene las claves públicas de un trust domain, usado para validar SVIDs. No contiene secretos: solo claves públicas. |
| SPIFFE Federation | Mecanismo por el cual los trust bundles se comparten entre trust domains diferentes, permitiendo la comunicación segura entre organizaciones o entornos distintos. |

![Figura](media/image15.png)

*Figura 4.1: Los cinco componentes de SPIFFE.*

### Lo que SPIFFE no es

SPIFFE está destinado a identificar servidores, servicios y otras entidades no humanas que se comunican en una red de computadoras. Lo que todos estos casos tienen en común es que las identidades deben emitirse automáticamente, sin necesidad de intervención humana. Aunque es posible usar SPIFFE para identificar personas u otros seres, el proyecto dejó intencionalmente esos casos de uso fuera de su alcance: no se hizo ninguna consideración especial más allá de robots y máquinas.

SPIFFE entrega identidades e información relacionada a los servicios y gestiona el ciclo de vida de esas identidades, pero su papel se limita al de un proveedor: no utiliza directamente las identidades entregadas. Es responsabilidad del servicio utilizar cualquier identidad SPIFFE que reciba. Existen diversas soluciones que usan identidades SPIFFE para habilitar capas de autenticación, como la comunicación cifrada de punta a punta o la autorización y el control de acceso de servicio a servicio; sin embargo, esas funciones también se consideran fuera del alcance del proyecto SPIFFE.

## El SPIFFE ID

Un SPIFFE ID es una cadena que funciona como el nombre único de un servicio. Se modela como un URI y se compone de varias partes: el prefijo spiffe:// (como el esquema del URI), el nombre del trust domain (como el componente de host) y el nombre o identidad del workload específico (como el componente de ruta).

Un SPIFFE ID simple puede ser:

|                                 |
|---------------------------------|
| spiffe://ejemplo.com/miservicio |

![Figura](media/image16.png)

*Figura 4.2: Un ejemplo de SPIFFE ID y su composición.*

El primer componente de un SPIFFE ID es el esquema URI spiffe://. Aunque parezca trivial, incluirlo es un detalle importante, pues permite distinguir un SPIFFE ID de una URL o de otro tipo de localizador de red.

El segundo componente es el nombre del trust domain (example.com). En algunos casos, habrá un único trust domain para toda la organización. En otros casos, puede ser necesario tener muchos trust domains, cuyas semánticas se abordan más adelante en este capítulo.

El componente final es la parte del nombre del propio workload, representada por la ruta del URI. El formato exacto de esa parte del SPIFFE ID es específico de cada sitio. Las organizaciones tienen libertad para elegir un esquema de nomenclatura que tenga más sentido para ellas. Por ejemplo:

<p>spiffe://ejemplo.com/bizops/rh/procesamiento-fiscal/retencion</p>
<p>spiffe://ejemplo.com.br/pagos/checkout/api</p>

<p><strong>⚠ Cuidado con sobrecargar de significado el SPIFFE ID</strong></p>
<p>El propósito principal de un SPIFFE ID es representar la identidad de un workload de forma flexible y fácil de consumir tanto por humanos como por máquinas. Se debe tener cautela al intentar imbuir demasiado significado en el formato de un SPIFFE ID. Por ejemplo, intentar codificar atributos que se usarán individualmente como metadatos de autorización puede generar desafíos de interoperabilidad y flexibilidad. En su lugar, se recomienda el uso de una base de datos separada (lookaside).</p>

## El SPIFFE Trust Domain

Las especificaciones SPIFFE introducen el concepto de trust domain. Los trust domains se usan para gestionar fronteras administrativas y de seguridad dentro y entre organizaciones, y todo SPIFFE ID tiene el nombre de su trust domain embebido en él.

Concretamente, un trust domain es una porción del namespace de SPIFFE ID en la que un conjunto específico de claves públicas se considera autoritativo. Como diferentes trust domains tienen autoridades emisoras distintas, el compromiso de un trust domain no resulta en el compromiso de otro. Esta es una propiedad importante que permite la comunicación segura entre partes que pueden no confiar plenamente unas en otras; por ejemplo, entre los entornos de staging y de producción, o entre una empresa y otra.

La capacidad de validar identidades SPIFFE en múltiples trust domains se conoce como SPIFFE Federation, presentada más adelante en este capítulo.

**El SPIFFE Verifiable Identity Document (SVID)**

El SVID es un documento de identidad criptográficamente verificable, usado para probar la identidad de un servicio ante otro. Los SVIDs incluyen un único SPIFFE ID y son firmados por una autoridad emisora que representa el trust domain en el que reside el servicio.

En lugar de inventar un nuevo tipo de documento que los softwares tendrían que aprender a soportar, SPIFFE opta por utilizar tipos de documentos ya ampliamente usados y bien comprendidos. Al momento de la escritura de este libro, dos tipos de documentos de identidad están definidos para usarse como SVID por las especificaciones SPIFFE: X.509 y JWT.

### X509-SVID

Un X509-SVID codifica una identidad SPIFFE en un certificado X.509 estándar. El SPIFFE ID correspondiente se define como un tipo de URI en el campo de extensión Subject Alternative Name (SAN). Aunque solo se permite un campo URI SAN en un X509-SVID, el certificado puede contener cualquier número de campos SAN de otros tipos, incluidos DNS SANs.[^1]

[^1]: <https://tools.ietf.org/html/rfc5280>

<p><strong>✅ X509-SVID es el formato recomendado</strong></p>
<p>Los X509-SVIDs se recomiendan donde sea posible, pues tienen mejores propiedades de seguridad que los JWT-SVIDs. Específicamente, cuando se usan junto con TLS, un certificado X.509 no puede ser grabado y reproducido por un intermediario (ataque de replay).</p>

*La utilización de X509-SVID puede tener requisitos adicionales, favor de consultar la sección X509-SVID de la especificación (ver: https://github.com/spiffe/spiffe/blob/master/standards/X509-SVID.md)*

### JWT-SVID

Un JWT-SVID codifica una identidad SPIFFE en un JWT estándar [conforme a https://tools.ietf.org/html/rfc7519](https://tools.ietf.org/html/rfc7519) — específicamente, un JWS, https://tools.ietf.org/html/rfc7515 . Los JWT-SVIDs se usan como bearer tokens de portador para probar la identidad ante otros servicios en la capa de aplicación. A diferencia de los X509-SVIDs, los JWT-SVIDs son susceptibles a una clase de ataque conocida como replay attack (https://en.wikipedia.org/wiki/Replay_attack) en la cual un token es obtenido y reutilizado por una parte no autorizada.

SPIFFE define tres mecanismos obligatorios para mitigar este vector de ataque:

- Los JWT-SVIDs deben transmitirse únicamente por canales seguros.

- El audience claim (claim aud) debe definirse como la coincidencia exacta de la cadena para la cual el token fue destinado.

- Todos los JWT-SVIDs deben incluir una fecha de expiración, limitando el período durante el cual un token robado permanece válido.

<p><strong>⚠ JWT-SVIDs: use con cautela</strong></p>
<p>A pesar de las mitigaciones, los JWT-SVIDs siguen siendo fundamentalmente vulnerables a replay attacks y deben usarse con cautela. Dicho esto, son una parte importante del conjunto de especificaciones SPIFFE, pues permiten que la autenticación SPIFFE funcione en escenarios donde no es posible establecer un canal de comunicación punta a punta.</p>

*La utilización de JWT-SVID puede tener requisitos adicionales, favor de consultar la sección JWT-SVID de la especificación (ver:https://github.com/spiffe/spiffe/blob/master/standards/JWT-SVID.md).*

## El SPIFFE Trust Bundle

Un trust bundle SPIFFE es un documento que contiene las claves públicas de un trust domain. Cada tipo de SVID tiene una forma específica de representarse en este bundle (por ejemplo, para SVIDs X509 se incluyen certificados de CA que representan las claves públicas). Todo trust domain SPIFFE tiene un bundle asociado, y el material de ese bundle se usa para validar SVIDs que alegan residir en ese trust domain.

Como el trust bundle no contiene secretos —solo claves públicas—, puede compartirse públicamente sin riesgo de compromiso de datos confidenciales. A pesar de esto, necesita distribuirse con seguridad para proteger su contenido contra modificaciones no autorizadas. En otras palabras, la confidencialidad no es necesaria, pero la integridad sí lo es.

Los bundles SPIFFE se formatean como un JWK Set (documento JWKS) y son compatibles con tecnologías de autenticación existentes, como OpenID Connect (OIDC) ( https://openid.net/connect/). El formato JWKS es flexible y ampliamente adoptado para representar diversos tipos de claves y documentos criptográficos, lo que ofrece cierta preparación para el futuro en caso de que se definan nuevos formatos de SVID.

## SPIFFE Federation

Con frecuencia, es deseable permitir la comunicación segura entre servicios en diferentes dominios de confianza. En muchos casos, no es posible colocar todos los servicios en un único trust domain. Un ejemplo común es el de dos organizaciones diferentes que necesitan comunicarse. Otro puede ser una única organización que necesita establecer fronteras de seguridad, tal vez entre un entorno en nube menos confiable y servicios on-premises altamente confiables.

Para ello, cada servicio debe poseer el bundle del trust domain externo del cual se origina el servicio remoto. Como resultado, los trust domains SPIFFE deben exponer, o de otra forma compartir, el contenido de sus bundles, permitiendo que servicios en trust domains externos validen las identidades del trust domain local. El mecanismo usado para compartir el contenido del bundle de un trust domain se conoce como bundle endpoint.

Los bundle endpoints son servicios HTTP simples protegidos por TLS. Los operadores que deseen federar con trust domains externos deben configurar su implementación SPIFFE con el nombre del trust domain externo y la URL del bundle endpoint, permitiendo que el contenido del bundle se obtenga periódicamente.

![Figura](media/image17.png)

*Figura 4.3: Arquitectura de una empresa con dos trust domains diferentes conectados por federación. Cada SPIRE Server solo puede firmar SVIDs para su propio trust domain.*

## La SPIFFE Workload API

La SPIFFE Workload API es una API local, sin uso de red, que los workloads usan para obtener sus documentos de identidad actuales, trust bundles e información relacionada. Fundamentalmente, esta API no requiere autenticación: no impone ningún requisito al workload de poseer alguna credencial preexistente.

Proporcionar esta funcionalidad como una API local permite que las implementaciones SPIFFE creen soluciones creativas para identificar a los llamadores sin exigir autenticación directa; por ejemplo, aprovechando recursos proporcionados por el sistema operativo. La Workload API se expone como un servidor gRPC y usa un stream bidireccional, permitiendo que las actualizaciones se envíen al workload según sea necesario.

<p><strong>🔑 Sin credencial previa necesaria</strong></p>
<p>La Workload API no exige que el workload llamador tenga ningún conocimiento de su propia identidad, ni que posea alguna credencial al llamar a la API. Esto elimina la necesidad de desplegar cualquier secreto de autenticación junto al workload, resolviendo el problema del 'secret zero'.</p>

![Figura](media/image18.png)

*Figura 4.4: La Workload API proporciona información y medios para aprovechar las identidades SPIFFE.*

## ¿Qué es SPIRE?

El SPIFFE Runtime Environment (SPIRE) es una implementación open source lista para producción de los cinco componentes de la especificación SPIFFE. El proyecto SPIRE —al igual que SPIFFE— es hospedado por la Cloud Native Computing Foundation (CNCF).

SPIRE tiene dos componentes principales: el servidor (SPIRE Server) y el agente (SPIRE Agent). El servidor es responsable de autenticar a los agentes y emitir SVIDs, mientras que el agente es responsable de servir la SPIFFE Workload API. Ambos componentes están escritos con una arquitectura orientada a plugins para que puedan extenderse fácilmente y adaptarse a una amplia gama de configuraciones y plataformas diferentes.

## Arquitectura de SPIRE

### SPIRE Server

El SPIRE Server gestiona y emite todas las identidades en un trust domain SPIFFE. Usa un data store para almacenar información sobre sus agentes y workloads, entre otras cosas. El SPIRE Server es informado sobre los workloads que gestiona por medio de registration entries: reglas flexibles para asignar SPIFFE IDs a nodos y workloads. El servidor puede gestionarse vía API o comandos CLI.

<p><strong>🔒 El SPIRE Server es un componente crítico de seguridad</strong></p>
<p>Como el servidor posee las claves de firma de SVIDs, se considera el componente más sensible de todo el sistema. Se debe tener especial cuidado al decidir sobre su ubicación en la infraestructura. Se recomienda encarecidamente que los SPIRE Servers se coloquen en hardware distinto de los workloads no confiables que gestionan.</p>

**<u>Data stores</u>**

El SPIRE Server usa un data store para llevar el seguimiento de sus registration entries actuales y el estado de los SVIDs que emitió. Actualmente se admiten varias bases de datos SQL diferentes. SPIRE viene con SQLite —una base de datos embebida en memoria— para fines de desarrollo y pruebas.

**<u>Autoridades upstream (Upstream Authorities)</u>**

Todos los SVIDs en un trust domain son firmados por el SPIRE Server. Por defecto, el SPIRE Server genera un certificado autofirmado para firmar SVIDs, a menos que se configure una interfaz de plugin Upstream Certificate Authority. Esta interfaz de plugin permite que SPIRE obtenga su certificado de firma de otra Autoridad Certificadora.

En muchos casos simples, usar un certificado autofirmado es suficiente. Sin embargo, para instalaciones más grandes, puede ser deseable aprovechar Autoridades Certificadoras preexistentes y la naturaleza jerárquica de los certificados X.509 para hacer que varios SPIRE Servers —y otros softwares que generan certificados X.509— trabajen juntos. En algunas organizaciones, la autoridad certificadora upstream puede ser una CA central que la organización usa para otros fines.

### SPIRE Agent

El SPIRE Agent tiene una sola función —aunque muy importante—: servir la Workload API. En el transcurso de cumplir esa tarea, resuelve problemas relacionados, como determinar la identidad de los workloads que lo llaman y presentarse con seguridad ante el SPIRE Server.

Los agentes no requieren gestión activa de la forma en que la requieren los SPIRE Servers. Aunque necesitan un archivo de configuración, los SPIRE Agents reciben información sobre el trust domain local y los workloads que pueden llamarlos directamente del SPIRE Server. Al definir nuevos workloads en un determinado trust domain, los registros simplemente se definen o actualizan en el SPIRE Server, y la información sobre el nuevo workload se propaga automáticamente a los agentes apropiados.

![Figura](media/image19.png)

*Figura 4.5: El SPIRE Agent expone la SPIFFE Workload API y trabaja en conjunto con los SPIRE Servers para emitir identidades a los workloads.*

**<u>Arquitectura de plugins</u>**

SPIRE está construido como un conjunto de plugins para que pueda crecer fácilmente y acomodar nuevos node attestors, workload attestors y upstream authorities.

![Figura](media/image20.png)

*Figura 4.6: Interfaces de plugins de SPIRE. El servidor incluye los plugins Node Attestor, KeyManager y Upstream Authority, mientras que el agente incluye los plugins Node Attestor y Workload Attestor.*

**<u>Gestión de SVIDs</u>**

El SPIRE Agent usa su identidad obtenida durante la node attestation para autenticarse ante el SPIRE Server y obtiene SVIDs para los workloads que está autorizado a gestionar. Como los SVIDs tienen tiempo limitado, el agente también es responsable de renovarlos según sea necesario y comunicar esas actualizaciones a los workloads pertinentes. El trust bundle también rota, y esas actualizaciones son rastreadas por los agentes y comunicadas a los workloads. El agente mantiene una caché en memoria de toda esta información, para que los SVIDs puedan servirse incluso si el SPIRE Server está indisponible, garantizando también que las respuestas de la Workload API sean eficientes, sin necesidad de un roundtrip al servidor en cada llamada.

**Attestation**

La attestation es el proceso por el cual se recopila y confirma información sobre los workloads y sobre el entorno. En otras palabras, es el proceso de probar con certeza la identidad de un workload, usando la información disponible como evidencia.

Existen dos tipos de attestation en SPIRE: node attestation y workload attestation. La node attestation afirma atributos que describen nodos (por ejemplo, si es miembro de un grupo de auto-scaling de AWS o en qué región de Azure reside el nodo), y la workload attestation afirma atributos que describen el workload (por ejemplo, el Kubernetes Service Account en el que se está ejecutando o la ruta del binario en el disco). La representación de esos atributos en SPIRE se llama 'selectors'.

SPIRE admite decenas de tipos de selectors de forma nativa y la lista sigue creciendo. Entre los node attestors disponibles, hay soporte para bare metal, Kubernetes, Amazon Web Services (AWS), Google Cloud Platform (GCP), Azure y otros. Los workload attestors incluyen soporte para Docker, Kubernetes, Unix y otros. Además, la arquitectura enchufable de SPIRE permite que los operadores extiendan fácilmente el sistema para admitir tipos adicionales de selectors.

### Node Attestation

La node attestation ocurre cuando un agente se inicia por primera vez. En ella, el agente contacta al SPIRE Server y entra en un proceso de intercambio en el que el servidor busca identificar positivamente el nodo en el que el agente se está ejecutando y todos sus selectors asociados. Para ello, se ejecuta un plugin específico de la plataforma tanto en el agente como en el servidor.

Por ejemplo, en el caso de AWS, el plugin del agente recopila información de AWS a la que solo aquel nodo específico tiene acceso (un documento firmado con una clave de AWS) y la envía al servidor. El plugin del servidor entonces valida la firma de AWS y hace llamadas adicionales a las APIs de AWS para confirmar la precisión de la afirmación y recopilar selectors adicionales sobre el nodo en cuestión. La node attestation exitosa resulta en la emisión de una identidad para el agente en cuestión, que utiliza esa identidad en toda la comunicación posterior con el servidor.

![Figura](media/image21.png)*\*

*Figura 4.7: Node attestation de un nodo en ejecución en AWS.*

El flujo de la node attestation en AWS sigue tres etapas:

1.  El agente recopila la prueba de identidad del nodo al llamar a una API de AWS.

2.  El agente envía esa prueba de identidad al servidor.

3.  El servidor valida la prueba de identidad obtenida en el paso 2 llamando a la API de AWS y, a continuación, crea un SPIFFE ID para el agente.

4.  Retornar con el SPIFFE ID para el agente

### Workload Attestation

La workload attestation es el proceso de determinar la identidad del workload que resultará en la emisión y entrega de un documento de identidad. La attestation ocurre cada vez que un workload llama y establece una conexión con la SPIFFE Workload API (en cada llamada RPC que el workload hace a la API), y el proceso a partir de ahí es conducido por un conjunto de plugins en el SPIRE Agent.

En el momento en que el agente recibe una nueva conexión de un workload llamador, utiliza recursos del sistema operativo para determinar exactamente qué proceso abrió la nueva conexión. En el caso de Linux, el agente hace una llamada de sistema para recuperar el ID del proceso, el identificador de usuario y el identificador globalmente único del sistema remoto que llama en un socket específico. El agente proporciona a los plugins attestors el ID del workload llamador, y entonces la attestation se distribuye entre los plugins, proporcionando información adicional sobre el proceso llamador y retornándola al agente en forma de selectors.

Cada plugin attestor es responsable de introspeccionar al llamador y generar un conjunto de selectors que lo describen. Por ejemplo, un plugin puede mirar detalles del nivel del kernel y generar selectors como el usuario y el grupo en el que el proceso se está ejecutando. Otro plugin puede comunicarse con Kubernetes y generar selectors como el namespace y el service account en el que el proceso se está ejecutando. Un tercer plugin puede comunicarse con el daemon de Docker y generar selectors para ID de imagen Docker, labels de Docker y variables de entorno del contenedor.

![Figura](media/image22.png)

*Figura 4.8: Workload attestation.*

El flujo de la workload attestation sigue cuatro etapas:

5.  Un workload llama a la Workload API para solicitar un SVID.

6.  El agente interroga al kernel del nodo para obtener los atributos del proceso llamador.

7.  El agente obtiene los selectors descubiertos.

8.  El agente determina la identidad del workload comparando los selectors descubiertos con los registration entries y retorna el SVID correcto al workload.

## Registration Entries

Para que SPIRE emita identidades de workload, primero necesita ser informado sobre los workloads esperados o permitidos en su entorno: qué workloads deben ejecutarse dónde, cuáles deben ser sus SPIFFE IDs y cuál debe ser su forma general. SPIRE aprende esta información por medio de registration entries: objetos creados y gestionados vía APIs de SPIRE que contienen esta información.

Para cada registration entry, hay tres atributos esenciales:

- Parent ID — informa a SPIRE dónde debe estar ejecutándose un workload específico y, por extensión, qué agentes están autorizados a solicitar SVIDs en su nombre.

- SPIFFE ID — cuando este workload sea visto, ¿qué SPIFFE ID debe emitirse para él?

- Selectors — información que ayuda a SPIRE a identificar el workload, proveniente del proceso de attestation.

![Figura](media/image23.png)

*Figura 4.9: Los tres atributos esenciales de los registration entries.*

Los registration entries vinculan SPIFFE IDs a los nodos y workloads que deben representar. Un registration entry puede describir un grupo de nodos o un workload, donde este último frecuentemente referencia al primero por medio de un Parent ID.

**<u>Node entries</u>**

Los registration entries que describen un nodo (o un grupo de nodos) usan selectors generados por la node attestation para asignar un SPIFFE ID, que puede referenciarse posteriormente al registrar workloads. Un único nodo puede tener un conjunto de selectors que corresponden a múltiples node entries, permitiendo que participe en más de un grupo. Esto ofrece gran flexibilidad al decidir exactamente dónde tiene permiso de ejecutarse un workload dado.

SPIRE viene con una variedad de node attestors listos para usar. Ejemplos de node selectors disponibles incluyen: en Google Cloud Platform (GCP), atributos del nodo en la plataforma; en Kubernetes, el nombre del cluster de Kubernetes del cual el nodo forma parte; en Amazon Web Services (AWS), el Security Group de AWS del nodo. Los node entries tienen su Parent ID definido como el SPIFFE ID del SPIRE Server, pues es el servidor quien realiza la attestation y afirma que el nodo en cuestión corresponde a los selectors definidos por la entry.

**<u>Workload entries</u>**

Los registration entries que describen un workload usan selectors generados por la workload attestation para asignar un SPIFFE ID a los workloads cuando se cumplen determinadas condiciones. El Parent ID de un workload entry describe dónde está autorizado a ejecutarse ese workload: su valor es el SPIFFE ID de un nodo o conjunto de nodos. Los SPIRE Agents que se ejecutan en esos nodos reciben una copia de ese workload entry, incluidos los selectors que deben atestarse antes de emitir un SVID para esa entry específica.

Cuando un workload llama al agente, el agente realiza la workload attestation y cruza los selectors descubiertos con los selectors definidos en la entry. Si el workload posee el conjunto completo de selectors definidos, las condiciones se cumplen y el workload recibe un SVID con el SPIFFE ID definido.

A diferencia de la node attestation, el SPIRE Agent admite cargar muchos plugins de workload attestor simultáneamente. Esto permite mezclar y combinar selectors en workload entries. Por ejemplo, un workload entry puede exigir que un workload esté en un namespace específico de Kubernetes, tenga un label específico aplicado a su imagen Docker y tenga un SHA sum específico.

## Modelo de Amenazas SPIFFE/SPIRE

*El conjunto específico de amenazas que SPIFFE y SPIRE enfrentan es situacional. Entender el modelo general de amenazas es un paso importante para afirmar que sus necesidades específicas pueden atenderse y para descubrir dónde pueden ser necesarias mitigaciones adicionales.*

## Premisas

SPIFFE y SPIRE están destinados a usarse como base para identidad distribuida y autenticación consistente en arquitecturas de diseño cloud native (<https://github.com/cncf/toc/blob/master/DEFINITION.md>) . SPIRE admite Linux y la familia BSD (incluido macOS). Windows no es compatible actualmente, aunque se han hecho algunos prototipos iniciales en esta área.

SPIRE se adhiere al modelo de seguridad de redes zero trust, en el que se asume que la comunicación de red es hostil o presuntamente totalmente comprometida. Dicho esto, también se asume que el hardware en el que se ejecutan los componentes SPIRE, así como sus operadores, son confiables. Si los implantes de hardware o las amenazas internas forman parte del modelo de amenazas, se deben hacer consideraciones cuidadosas sobre la ubicación física de los SPIRE Servers y la seguridad de sus parámetros de configuración.

Puede haber confianza implícita en plataformas o softwares de terceros, dependiendo de los métodos elegidos de node y workload attestation. Afirmar confianza por medio de múltiples mecanismos independientes proporciona una mayor garantía de confianza. Por ejemplo, aprovechar node attestation basada en AWS o GCP implica que la plataforma de cómputo se asume como confiable, y aprovechar Kubernetes para workload attestation implica que el despliegue de Kubernetes se asume como confiable.

![Figura](media/image24.png)

*Figura 4.10: Componentes considerados en el modelo de amenazas.*

## Fronteras de Seguridad

Las fronteras de seguridad se entienden formalmente como la línea de intersección entre dos áreas con diferentes niveles de confianza. Existen tres fronteras de seguridad principales definidas por SPIFFE/SPIRE: una entre workloads y agentes, una entre agentes y servidores, y otra entre servidores en diferentes trust domains. En este modelo, los workloads son totalmente no confiables, al igual que los servidores en otros trust domains y, como se mencionó anteriormente, la comunicación de red es siempre totalmente no confiable.

![Figura](media/image25.png)*\
Figura 4.11: Fronteras de seguridad de SPIFFE/SPIRE.*

|  |  |
|----|----|
| **Frontera** | **Comportamiento y garantías** |
| **Workload ↔ Agent** | Los workloads son totalmente no confiables. El agent identifica al workload vía verificaciones fuera de banda (kernel, SO), y nunca confía en datos proporcionados por el propio workload. Cualquier selector cuyo valor pueda ser manipulado por el workload es inherentemente inseguro. |
| **Agent ↔ Server** | Los agents son más confiables que los workloads, pero menos que los servers. Un agent comprometido solo puede obtener identidades de los workloads autorizados a ejecutarse en aquel nodo, no identidades arbitrarias. Sigue el principio de menor privilegio. |
| **Server ↔ Server (trust domains diferentes)** | Cada SPIRE Server solo firma SVIDs para su propio trust domain. Las claves recibidas de trust domains externos permanecen limitadas al dominio de origen. A diferencia de la Web PKI, las claves no se mezclan simplemente en un único repositorio. |

## Impacto del Compromiso de Componentes

Aunque los workloads siempre se consideran comprometidos, se espera que los agentes no lo estén. Si un agente es comprometido, el atacante podrá acceder a cualquier identidad que el respectivo agente esté autorizado a gestionar. En despliegues en los que hay una relación 1:1 entre workload y agente, esto es una preocupación menor. En despliegues en los que los agentes gestionan múltiples workloads, este es un punto importante a comprender.

Los agentes están autorizados a gestionar una identidad cuando son referenciados como padre (parent) de esa identidad. Por esa razón, es una buena práctica mantener el alcance de los Parent IDs de los registration entries lo más restringido posible, razonablemente.

En caso de compromiso de un servidor, el atacante podrá emitir identidades arbitrarias dentro de ese trust domain. El SPIRE Server es, sin duda, el componente más sensible de todo el sistema; por eso, se recomienda encarecidamente que los SPIRE Servers se coloquen en hardware distinto de los workloads no confiables que gestionan. SPIRE resuelve el compromiso de nodo, pues los workloads no son confiables, pero si los SPIRE Servers se ejecutan en el mismo host que workloads no confiables, los servidores pierden la protección que la frontera agente/servidor anteriormente confería.

### La Salvedad del Agente

SPIRE maneja el compromiso de nodos al limitar los privilegios de un agente únicamente a las identidades que está directamente autorizado a gestionar. Sin embargo, si un atacante logra comprometer múltiples agentes —o tal vez todos ellos—, la situación es decididamente peor.

Los SPIRE Agents no tienen ningún camino de comunicación entre sí, lo que limita significativamente la posibilidad de movimiento lateral. Esta es una decisión de diseño importante destinada a mitigar el impacto de una posible vulnerabilidad en un agente. No obstante, se debe entender que ciertas configuraciones o elecciones de despliegue pueden perjudicar esta mitigación en parte o totalmente. Por ejemplo, el SPIRE Agent admite exponer un endpoint de métricas de Prometheus; sin embargo, si todos los agentes exponen ese endpoint y hay una vulnerabilidad en él, el movimiento lateral se vuelve trivial en ausencia de controles de red adecuados. Por esa razón, exponer el SPIRE Agent a conexiones de red entrantes está fuertemente desaconsejado.
