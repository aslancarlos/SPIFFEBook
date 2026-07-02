# Capítulo 6 — Diseñando una Implementación de SPIRE

*El diseño de su implementación de SPIRE debe atender a los requisitos técnicos de su equipo y organización, incorporando requisitos de disponibilidad, confiabilidad, seguridad, escalabilidad y desempeño. Ese diseño servirá de base para todas las actividades de implementación.*

## Su esquema de nombramiento de identidades

Como vimos en el Capítulo 4, un SPIFFE ID es una cadena estructurada que representa el nombre de identidad de una carga de trabajo (workload). La sección del identificador del workload (la parte de ruta del URI), sumada al nombre del trust domain (la parte del host del URI), puede componerse para transmitir significado sobre la propiedad de un servicio, indicar en qué plataforma se ejecuta, quién lo posee, su finalidad prevista u otras convenciones. Es deliberadamente flexible y personalizable.

Su esquema de nombramiento puede ser jerárquico, como en las rutas de archivos. Dicho esto, para reducir la ambigüedad, los esquemas de nombres no deben terminar con una barra (/) al final. A continuación, tres convenciones distintas que usted puede seguir — o crear la suya propia:

### Identificando servicios directamente

Usted puede encontrar útil identificar un servicio directamente por la funcionalidad que presenta y el ambiente en el que se ejecuta. Por ejemplo:

<p>spiffe://staging.ejemplo.com/pagos/mysql</p>
<p>spiffe://staging.ejemplo.com/pagos/web-fe</p>

Los dos SPIFFE IDs anteriores se refieren a dos componentes diferentes — el servicio MySQL y el frontend web — de un servicio de pagos ejecutándose en ambiente de staging. 'staging' representa el ambiente y 'payments' el servicio de alto nivel.

### Identificando dueños del servicio

Los orquestadores y plataformas de alto nivel frecuentemente tienen sus propios conceptos de identidad (como los service accounts de Kubernetes, o los service accounts de AWS/GCP). En ese caso, es útil mapear directamente las identidades SPIFFE a esas identidades. Por ejemplo:

| spiffe://k8s-workload-cluster.ejemplo.com/ns/staging/sa/default |
|-----------------------------------------------------------------|

En este ejemplo, el administrador del trust domain example.com está ejecutando un cluster Kubernetes k8s-workload-cluster.example.com, que tiene un namespace 'staging' y, dentro de él, un service account (SA) llamado 'default'.

### Identidad SPIFFE opaca

La ruta SPIFFE puede ser opaca, y los metadatos pueden mantenerse en una base de datos secundaria, consultable para recuperar cualesquiera metadatos asociados al identificador SPIFFE. Por ejemplo:

| spiffe://ejemplo.com/9eebccd2-12bf-40a6-b262-65fe0487d4 |
|---------------------------------------------------------|

**Modelos de Implementación de SPIRE**

Presentamos aquí los tres modelos más comunes de ejecución de SPIRE en producción. El foco estará en las arquitecturas de implementación del servidor, dado que, generalmente, hay un agente instalado en cada nodo.

## Cuántos: Trust Domains Grandes vs. Menores

El número de trust domains tiende a ser relativamente fijo — revisado ocasionalmente, sin grandes variaciones a lo largo del tiempo. En cambio, el número de nodos en un trust domain y el número de workloads oscilan frecuentemente conforme a la carga y el crecimiento.

Elegir entre centralizar en un único trust domain grande o distribuir y aislar en múltiples trust domains menores depende de varios factores: límites de dominios administrativos, número de workloads, requisitos de disponibilidad, número de proveedores de nube y requisitos de autenticación.

| **Criterio** | **Trust Domain Único** | **SPIRE Anidado** | **SPIRE Federado** |
|:--:|:--:|:--:|:--:|
| **Tamaño de la implementación** | Grande | Muy Grande | Grande |
| **Multi-región** | No | Sí | Sí |
| **Multi-cloud** | No | Sí | Sí |

*Tabla 6.1: Tabla de decisión para el dimensionamiento del trust domain.*

## Modelo 1: Trust Domain Único — Cluster SPIRE Único

Un único SPIRE Server, en configuración de alta disponibilidad, es el mejor punto de partida para ambientes con un único trust domain.

![Figura](media/image33.png)

*Figura 6.1: Trust domain único.*

Sin embargo, al implementar un único SPIRE Server en un trust domain que abarca regiones, plataformas y ambientes de proveedores de nube, pueden surgir problemas de escalabilidad cuando los agentes dependen de un SPIRE Server distante. En ese escenario, la solución consiste en configurar los SPIRE Servers en una topología anidada.

## Modelo 2: SPIRE Anidado (Nested SPIRE)

Una topología anidada para sus SPIRE Servers mantiene la comunicación entre agentes y servidores lo más cercana posible. En esa configuración, los SPIRE Servers de nivel superior guardan los certificados y claves raíz, mientras que los servidores downstream solicitan un certificado de firma intermedio para usar como su autoridad de firma X.509. Si el nivel superior cae, los servidores intermedios continúan operando — lo que confiere resiliencia a la topología.

La topología anidada es ideal para implementaciones multi-cloud. Gracias a la capacidad de combinar node attestors, los servidores downstream pueden residir y proporcionar identidades a workloads y agentes en diferentes ambientes de proveedores de nube.

![Figura](media/image34.png)

*Figura 6.2: Topología SPIRE anidada.*

![Figura](media/image35.png)

*Figura 6.3: Arquitectura con un SPIRE Server upstream y dos SPIRE Servers anidados. Cada servidor anidado puede tener su propia configuración (relevante para AWS y Azure) y, si uno falla, el otro no se verá afectado.*

<p><strong>⚠ SPIRE anidado no agrega seguridad extra</strong></p>
<p>Aunque el SPIRE anidado aumenta la flexibilidad y escalabilidad, no proporciona seguridad adicional. Como X.509 no ofrece una forma de restringir los poderes de las autoridades certificadoras intermedias, todo SPIRE Server puede generar cualquier certificado. Si un SPIRE Server es comprometido, toda la red puede estar vulnerable — independientemente de cuán reforzado esté el servidor upstream. Por eso, es esencial que cada SPIRE Server se mantenga seguro.</p>

## Modelo 3: SPIRE federado

Las implementaciones pueden requerir múltiples roots of trust — por ejemplo, cuando una organización tiene diferentes divisiones con administradores distintos, o cuando hay ambientes separados de staging y producción que ocasionalmente necesitan comunicarse. Otro caso de uso es la interoperabilidad SPIFFE entre organizaciones, como entre un proveedor de nube y sus clientes.

![Figura](media/image36.png)

*Figura 6.4: SPIRE Server usando trust domains federados.*

Estos casos exigen un método bien definido e interoperable para que un workload en un trust domain autentique a otro workload en un trust domain diferente. En el SPIRE federado, la confianza entre trust domains se establece primero autenticando el bundle endpoint respectivo, seguido de la obtención del bundle del trust domain externo vía endpoint autenticado.

## SPIRE Servers Standalone

La forma más simple de ejecutar SPIRE es en un servidor dedicado — especialmente si hay un único trust domain y el número de workloads no es elevado. Usted puede co-hospedar un data store en el mismo nodo usando SQLite o MySQL, simplificando la implementación. No obstante, al usar el modelo de co-hospedaje, recuerde considerar la replicación o los backups de la base de datos: si el nodo se pierde, usted podrá ejecutar rápidamente el SPIRE Server en otro nodo, pero todos los agentes y workloads necesitarán re-atestar para obtener nuevas identidades en caso de que la base de datos se pierda.

![Figura](media/image37.png)

*Figura 6.5: Un único SPIRE Server dedicado.*

### Evitando un punto único de falla

La simplicidad siempre viene con un trade-off. Si hay un solo SPIRE Server y se pierde, todo se pierde y necesitará ser reconstruido. La disponibilidad del sistema puede mejorarse con más de un servidor, que compartirán un data store y conectividad segura con replicación de datos.

Para escalar el SPIRE Server horizontalmente, configure todos los servidores en el mismo trust domain para leer y escribir en el mismo data store compartido. El data store es donde el SPIRE Server persiste información dinámica de configuración, como los registration entries y las políticas de mapeo de identidad. SQLite viene empaquetado con el SPIRE Server y es el data store predeterminado.

![Figura](media/image38.png)

*Figura 6.6: Múltiples instancias de SPIRE Server en alta disponibilidad (HA).*

**Modelado del Data Store**

Al trabajar en el diseño del data store, su foco principal debe ser la redundancia y la alta disponibilidad. Usted necesita determinar si cada cluster de SPIRE Server tendrá un data store dedicado o compartido. La elección del tipo de base de datos puede verse influenciada por los requisitos de disponibilidad de todo el sistema y por la capacidad del equipo de operaciones — por ejemplo, si tiene experiencia en dar soporte y escalar MySQL, esa debe ser la elección principal.

| **Modelo** | **Ventajas** | **Desafíos** |
|:---|:---|:---|
| Data store dedicado por cluster | ✅ Aislamiento — una falla en una región no afecta a otra ✅ Autonomía por ambiente (AWS, GCP, VPC) | ⚠ Los agentes necesitan re-atestar al migrar entre clusters ⚠ Los registration entries necesitan ser restaurados por backup |
| Data store compartido | ✅ Resuelve problemas de sincronización entre clusters ✅ Los agentes no necesitan re-atestar en failover | ⚠ Diseño y operación más complejos ⚠ Requiere infraestructura de base de datos en cada dominio de disponibilidad |

![Figura](media/image39.png)*\
Figura 6.7: ¿Qué sucede cuando es necesario migrar todos los agentes de un cluster a otro? \[Datastore Dedicado por cluster\]*

![Figura](media/image40.png)

*Figura 6.8: Dos clusters usando un esquema de data store global compartido. \[Data store compartido\]*

**Gestión de Fallas**

Cuando ocurre una interrupción en la infraestructura, la principal preocupación es cómo continuar emitiendo SVIDs a los workloads que los necesitan para operar correctamente. El cache de SVIDs del SPIRE Agent en memoria fue diseñado para ser la principal línea de defensa contra interrupciones de corto plazo.

El SPIRE Agent busca periódicamente los SVIDs autorizados del SPIRE Server, quedando preparado para entregarlos a los workloads cuando sea necesario — antes de cualquier solicitud de SVID por parte de un workload.

## Desempeño y Confiabilidad del Cache

El cache de SVIDs ofrece dos ventajas: desempeño y confiabilidad. Cuando un workload solicita su SVID, el agente no necesita pedirle al SPIRE Server que lo mint — ya lo tendrá en cache, evitando un roundtrip al servidor. Además, si el SPIRE Server no está disponible en el momento en que el workload solicita su SVID, esto no afectará la emisión del SVID, pues el agente ya lo tendrá en cache.

Hay una distinción importante entre X509-SVIDs y JWT-SVIDs: los JWT-SVIDs no pueden generarse anticipadamente, pues el agente no conoce el audience específico que necesita el workload. Por eso, el agente pre-almacena en cache solo X509-SVIDs. No obstante, el SPIRE Agent mantiene un cache de JWT-SVIDs ya emitidos, permitiendo servirlos sin contactar al SPIRE Server mientras el JWT-SVID en cache sea válido.

## Time-to-live (TTL)

Un atributo importante de un SVID es su time-to-live (TTL). El SPIRE Agent renovará un SVID en el cache si el tiempo de vida restante es inferior a la mitad del TTL — un enfoque conservador que garantiza la renovación antes de la expiración.

<p><strong>⚖ Trade-off entre seguridad y disponibilidad en el TTL</strong></p>
<p>Los TTLs más largos ofrecen más tiempo para remediar interrupciones de infraestructura, pero exponen los SVIDs (y las claves asociadas) por un período mayor.</p>
<p>Los TTLs más cortos reducen la ventana de tiempo que un actor malicioso puede aprovechar un SVID comprometido, pero exigen respuestas más rápidas a las interrupciones.</p>
<p>No existe un TTL 'mágico' que sea la mejor elección para todas las implementaciones. La decisión debe tomarse considerando el trade-off aceptable entre la ventana de tiempo para resolver interrupciones y la exposición de los SVIDs emitidos.</p>

## SPIRE en Kubernetes

Kubernetes es un orquestador de contenedores que puede gestionar la implementación y disponibilidad de software en muchos proveedores de nube diferentes, y también en hardware físico. SPIRE incluye diversas formas de integración con Kubernetes.

## SPIRE Agents en Kubernetes

Kubernetes incluye el concepto de DaemonSet — un contenedor implementado automáticamente en todos los nodos, con una copia ejecutándose por nodo. Esa es la forma perfecta de ejecutar el SPIRE Agent, pues debe haber un agente por nodo. A medida que nuevos nodos de Kubernetes entran en línea, el scheduler inicia automáticamente nuevas copias del SPIRE Agent.

Primero, cada agente necesita una copia del Bootstrap Trust Bundle. La manera más fácil de distribuirlo es por medio de un ConfigMap de Kubernetes. Una vez que el agente tenga el Bootstrap trust bundle, necesita probar su propia identidad ante el servidor. Kubernetes ofrece dos tipos de tokens de autenticación:

- Service Account Tokens (SATs) — no son ideales para fines de seguridad, pues permanecen válidos indefinidamente y tienen alcance ilimitado.

- Projected Service Account Tokens (PSATs) — son mucho más seguros, pero requieren una versión reciente de Kubernetes y la feature flag específica habilitada.

SPIRE soporta tanto SATs como PSATs para node attestation.

## SPIRE Server en Kubernetes

El SPIRE Server interactúa con Kubernetes de dos formas: al actualizar su trust bundle, necesita publicarlo en un ConfigMap de Kubernetes; y, a medida que los agentes entran en línea, necesita validar sus tokens SAT o PSAT usando la TokenReview API. Ambos se configuran vía plugins de SPIRE y requieren los privilegios de API de Kubernetes relevantes.

El SPIRE Server puede ejecutarse completamente en Kubernetes, junto a los workloads. No obstante, por seguridad, puede ser deseable ejecutarlo en un cluster Kubernetes separado o en hardware standalone — de esa forma, si el cluster principal es comprometido, las claves privadas de SPIRE no corren riesgo.

![Figura](media/image41.png)

*Figura 6.9: SPIRE Server en el mismo cluster que los workloads.*

![Figura](media/image42.png)

*Figura 6.10: SPIRE Server en un cluster separado por motivos de seguridad.*

## Workload Attestation en Kubernetes

El SPIRE Agent incluye un plugin Kubernetes Workload Attestor. Ese plugin usa llamadas de sistema para identificar el PID del workload y, en seguida, hace llamadas locales al Kubelet para obtener el nombre del pod, la imagen y otras características — que pueden usarse como selectors en los registration entries.

## Registration Entries Automáticos en Kubernetes

Una extensión de SPIRE llamada Kubernetes Workload Registrar puede crear automáticamente entradas de registro de nodo y de workload, actuando como puente entre el servidor de API de Kubernetes y el SPIRE Server. Soporta varios métodos de identificación de pods en ejecución y ofrece flexibilidad en las entradas que crea.

## Agregando Sidecars

Para workloads que aún no han sido adaptados para usar la Workload API, Kubernetes facilita la adición de sidecars que lo hacen. Un sidecar puede ser un proxy SPIFFE-aware como Envoy. Alternativamente, puede ser un sidecar desarrollado junto a SPIRE, llamado 'SPIFFE Helper', que monitorea la Workload API y reconfigura el workload cuando el SVID del workload cambia.

![Figura](media/image43.png)

*Figura 6.11: Workloads en un cluster k8s, con contenedores sidecar implementados.*

**Consideraciones de Desempeño de SPIRE**

A medida que el número de SPIRE Agents conectados al servidor crece, aumenta también la carga sobre el servidor, el data store y la red. Múltiples factores contribuyen a la carga: número de nodos, número de workloads por nodo y frecuencia de rotación de claves.

Al usar JWT-SVIDs con el modelo SPIRE anidado, las claves públicas necesitan mantenerse sincronizadas — lo que aumenta la cantidad de información intercambiada entre el agente y el servidor.

Por defecto, el tiempo de sincronización entre el agente y el servidor es de 5 segundos. Si esto está generando una presión excesiva en el sistema, ese valor puede aumentarse. Manténgase atento a algunos factores críticos de desempeño:

- Los TTLs de SVID muy cortos aumentan la carga de firma en el SPIRE Server en la misma proporción que la frecuencia de rotación.

- Agregar un nuevo workload a todos los nodos simultáneamente puede provocar un pico de carga en todo el sistema.

- Los JWT-SVIDs no se generan preventivamente en el agente y necesitan ser firmados bajo demanda, lo que puede aumentar la latencia cuando el agente y el servidor están sobrecargados.

- Usar JWT-SVIDs con la topología anidada exige la sincronización de claves públicas entre todos los servidores, aumentando el tráfico interno.

**Plugins de Attestor**

SPIRE dispone de varios plugins de attestor para Node attestation y workload attestation. La elección del plugin depende de los requisitos de attestation y del soporte proporcionado por la infraestructura subyacente.

Para workload attestation, la elección depende principalmente del tipo de workloads orquestados: en un cluster Kubernetes, se usa el Kubernetes workload attestor; en una plataforma OpenStack, el OpenStack Attestor — y así sucesivamente.

Para node attestation, es importante determinar los requisitos de seguridad y conformidad. En escenarios que exigen geofencing de workloads, usar un node attestor de un proveedor de nube que pueda atestar la ubicación geográfica proporciona esas garantías. En industrias altamente reguladas, puede ser necesario usar attestation basada en hardware — como el Trusted Platform Module (TPM) —, que puede incluir la medición del estado del software del sistema (firmware, versión del kernel, módulos del kernel e incluso contenido del sistema de archivos).

## Diseñando la Attestation para Diferentes Plataformas de Nube

En ambientes de nube, es una buena práctica verificar la identidad del nodo con base en los metadatos proporcionados por el proveedor de nube. SPIRE ofrece una manera simple de hacerlo con node attestors personalizados diseñados específicamente para cada nube. La mayoría de los proveedores de nube dispone de una API que permite identificar al llamador.

![Figura](media/image44.png)

*Figura 6.12: Arquitectura y flujo del Node Attestor.*

Hay Node Attestors y Resolvers disponibles para Amazon Web Services (AWS), Azure y Google Cloud Platform (GCP). El propósito del attestor es atestar el nodo antes de emitir una identidad para el SPIRE Agent que se ejecuta en él. Una vez establecida la identidad, el SPIRE Server puede tener un plugin Resolver instalado, que permite crear selectors adicionales mapeados a los metadatos del nodo — cuyos metadatos disponibles son específicos de cada nube.

En contrapartida, si un proveedor de nube no ofrece soporte a la attestation de nodo, es posible hacer el bootstrap con un join token — que, sin embargo, ofrece un conjunto muy limitado de garantías.

**Gestión de Registration Entries**

El SPIRE Server soporta dos formas de agregar registration entries: vía interfaz de línea de comandos (CLI) o por medio de una Registration API (que permite acceso solo a administradores). SPIRE necesita entradas de registro para operar.

![Figura](media/image45.png)

*Figura 6.13: Registro manual de workloads.*

Un proceso manual no escala en implementaciones grandes o cuando la infraestructura crece rápidamente — además de estar sujeto a errores e incapaz de rastrear todos los cambios. Usar un proceso automatizado para crear registration entries vía API de SPIRE es la elección más adecuada para implementaciones con un gran número de entries.

![Figura](media/image46.png)

*Figura 6.14: Ejemplo de creación automática de registration entries de workload usando un 'Identity Operator' que se comunica con el orquestador de workloads.*

**Consideraciones de seguridad y modelado de amenazas**

Cualquier decisión de diseño y arquitectura afectará el modelo de amenazas del sistema como un todo, y posiblemente el de otros sistemas que interactúan con él. A continuación, las principales áreas de atención al diseñar una implementación SPIRE segura.

## Diseño de PKI

La estructura de su PKI — cómo define los trust domains para establecer fronteras de seguridad, dónde mantiene sus claves privadas y con qué frecuencia las rota — son cuestiones centrales en esta fase. Cada organización tendrá una jerarquía de certificados diferente, pues cada una tiene requisitos distintos.

![Figura](media/image47.png)

*Figura 6.15: Ejemplo de implementación de SPIRE con tres trust domains, cada uno usando una CA corporativa diferente, todas usando la misma CA raíz. En cada capa, los certificados tienen un TTL más corto.*

## TTL, Revocación y Renovación

Al lidiar con PKI, las cuestiones de expiración, reemisión y revocación de certificados siempre surgen. Las siguientes consideraciones influyen en las decisiones en esta área:

- Overhead de desempeño para expiración/reemisión — cuánto overhead de desempeño puede tolerarse. Cuanto menor el TTL, mayor el overhead.

- Latencia de entrega de los documentos — el TTL debe ser mayor que la latencia esperada de entrega de los documentos de identidad, para que los servicios no queden sin identidad válida.

- Madurez del ecosistema de PKI — ¿hay mecanismos de revocación en vigor? ¿Están siendo mantenidos y actualizados?

- Apetito de riesgo de la organización — si la revocación no está habilitada, ¿cuál es el tiempo aceptable para que una identidad comprometida y detectada permanezca válida?

- Vida útil esperada de los objetos — el TTL no debe definirse por un período excesivamente largo, con base en la vida útil esperada de los objetos.

## Blast Radius

Durante la fase de diseño de la PKI, es muy importante considerar cómo el compromiso de uno de los componentes afectará al resto de la infraestructura. Por ejemplo, si el SPIRE Server mantiene claves en memoria y el servidor es comprometido, todos los SVIDs downstream necesitan ser cancelados y reemitidos. Para minimizar el impacto de este tipo de ataque, usted puede diseñar la infraestructura SPIRE con múltiples trust domains para diferentes segmentos de red, Virtual Private Clouds o proveedores de nube.

## Tabla de Consideraciones de Seguridad

| **Área de atención** | **Consideración de seguridad** |
|:---|:---|
| 🔑 Claves privadas | Nunca almacene claves de la CA raíz en disco plano. Use un KMS (software o hardware) o el plugin Upstream Authority para integrar con una PKI existente. Los Key Managers son configurables vía plugins en el SPIRE Server. |
| 🗄 Data store | El compromiso del data store permite que un atacante registre workloads arbitrarios y agregue claves al trust bundle. Use TLS en la conexión con la base de datos, autenticación robusta y restrinja quién tiene acceso. En producción, nunca coexista la base de datos en el mismo host del SPIRE Server. |
| 📦 Trust bundle del agente | El bootstrap trust bundle distribuido al agente debe protegerse contra la adulteración. Un atacante que agregue claves a él puede realizar ataques man-in-the-middle sobre todos los workloads atendidos por ese agente. |
| ⚙ Configuración del agente | El archivo de configuración del agente debe mantenerse seguro. Si un atacante lo modifica, puede apuntar el agente hacia un SPIRE Server comprometido y controlar las identidades emitidas. |
| 📊 Telemetría y health checks | Los health checks y plugins de telemetría (como Prometheus) pueden exponer puertos adicionales. El modelo de amenazas asume que el agente expone solo la Workload API vía Unix socket local. Cualquier exposición extra debe ser cuidadosamente evaluada para evitar DoS, RCE y fugas de memoria. |
| 🔀 Plugins de node attestor | La elección del attestor desplaza la root of trust hacia el sistema subyacente. Garantice que ese sistema atienda a los estándares de seguridad y disponibilidad de la organización. Para los join tokens, evalúe rigurosamente los procedimientos operativos de creación y uso. |

![Figura](media/image48.png)*\
Figura 6.16: Típicamente, el data store del SPIRE Server es una base de datos conectada vía red por razones de disponibilidad y desempeño — lo que representa un desafío de seguridad a ser abordado.*

*\*
