# Capítulo 5 — Antes de Empezar

## Prepare a las personas

Si leyó los capítulos anteriores, debe estar entusiasmado por empezar a usar SPIRE para gestionar identidades de forma que puedan aprovecharse en diversos tipos de sistemas y en todos los servicios de su organización. Sin embargo, antes de empezar, es necesario considerar que implementar SPIRE representa un gran cambio en la infraestructura, con potencial para afectar muchos sistemas diferentes. Este capítulo trata sobre cómo iniciar la planificación de una implementación de SPIRE: obtener adhesión, habilitar el soporte a SPIRE de forma no disruptiva y, luego, usarlo para implementar nuevos controles de seguridad.

## Arme el equipo e identifique a los stakeholders

Para implementar SPIRE, deberá identificar a los stakeholders de los equipos de seguridad, de desarrollo de software y de DevOps. Algunas preguntas esenciales que responder antes de empezar:

- ¿Quién mantendrá los SPIRE Servers?

- ¿Quién implementará los agentes?

- ¿Quién escribirá los registration entries?

- ¿Quién integrará las funcionalidades SPIFFE en las aplicaciones?

- ¿Cómo impactará esto en los pipelines de CI/CD existentes?

- Si ocurre una interrupción del servicio, ¿quién la resolverá?

- ¿Cuáles son los requisitos de desempeño y los objetivos de nivel de servicio (SLOs)?

En este libro, así como en muchos posts de blogs públicos y charlas en conferencias, hay ejemplos de organizaciones que implementaron SPIRE con éxito, que pueden servir tanto como patrón a seguir como material útil para evangelizar SPIRE ante sus colegas.

## Presente su caso y obtenga adhesión

SPIRE atraviesa transversalmente varios silos tradicionales de TI; por lo tanto, espere ver más colaboración entre los equipos de DevOps, desarrollo de software y seguridad. Es importante que trabajen juntos para garantizar una implementación exitosa y transparente. Cada uno de estos equipos tiene necesidades y prioridades diferentes que deberán atenderse para obtener su adhesión.

Al planificar la implementación de SPIRE, deberá comprender cuáles resultados son más importantes para el negocio y enmarcarlos como motivadores del proyecto y como valor de la solución que usted entregará. Cada equipo necesita ver los beneficios de SPIRE tanto para sí mismo como para el negocio en su conjunto.

|  |  |
|----|----|
| **Equipo** | **Argumentos más convincentes** |
| **🔒 Equipo de Seguridad** | Elimina la gestión manual de cientos o miles de certificados. Ninguna credencial fácilmente robada o mal utilizada. Prueba auditable de que los servicios correctos se comunican con seguridad. Limita el radio de impacto incluso si un servicio se ve comprometido. |
| **💻 Equipo de Desarrollo** | Elimina la espera por tickets o workflows manuales para aprovisionar certificados. Llega a su fin la gestión de secretos en secret stores. Nuevos caminos arquitectónicos: servicios que antes no podían comunicarse con seguridad ahora pueden hacerlo, mediante identidades SPIFFE. |
| **⚙️ Equipo de DevOps** | Los servicios pueden implementarse en cualquier data center, proveedor de nube o región: las decisiones de implementación pasan a ser independientes de los requisitos de seguridad. Todas las solicitudes llegan etiquetadas con un SPIFFE ID, lo que facilita el logging, la medición y el monitoreo a gran escala. |

**Cree un Plan**

El primer objetivo al planificar una implementación de SPIRE es determinar si todos los servicios necesitan ser SPIFFE-aware, o si 'islas' de servicios no-SPIFFE aún pueden satisfacer los requisitos. Mover todos los servicios a SPIFFE es la opción más directa, pero puede ser desafiante implementarlos de una sola vez, especialmente en organizaciones muy grandes.

## Planificando Islas y Puentes

Algunos entornos son complejos, con múltiples organizaciones representadas o con una combinación de sistemas heredados y nuevos desarrollos. En estos escenarios, con frecuencia existe el deseo de habilitar SPIFFE solo en un subconjunto del entorno. Dos modelos arquitectónicos deben considerarse, según el nivel de integración entre los sistemas y su complejidad: las 'Islas Independientes' y las 'Islas Conectadas'.

Cada isla se considera un trust domain propio y, en cada una, hay workloads o 'residentes'.

### Islas Independientes

![Figura](media/image26.png)

*Figura 5.1: Dos implementaciones SPIFFE independientes (Islas Independientes).*

El modelo de islas independientes permite que los trust domains operen de forma independiente entre sí. Esta es frecuentemente la opción más fácil porque cada isla puede ejecutar SPIRE de la forma que tenga sentido para esa isla. No hay comunicación entre los trust domains: cada uno resuelve sus problemas de identidad de forma autónoma.

### Islas Conectadas (Bridged Islands)

![Figura](media/image27.png)

*Figura 5.2: Dos implementaciones SPIFFE independientes conectadas mediante Federation, lo que permite que los servicios de cada isla confíen unos en otros y se comuniquen.*

![Figura](media/image28.png)

*Figura 5.3: Agregar gateways a una isla no-SPIFFE es una forma de conectar islas SPIFFE y no-SPIFFE.*

![Figura](media/image29.png)

*Figura 5.4: Un ecosistema habilitado para SPIFFE (el continente) con una bolsa de servicios no-SPIFFE en su interior (la isla en el lago). Para que se comuniquen, es necesario un gateway.*

![Figura](media/image30.png)

*Figura 5.5: Arquitectura de Islas Conectadas.*

El modelo de islas conectadas permite que un servicio no-SPIFFE en una isla no-SPIFFE hable con un gateway. El gateway luego reenvía la solicitud al residente habilitado para SPIFFE al que está destinada. Desde la perspectiva de ese residente, el gateway envió la solicitud. Los servicios habilitados para SPIFFE pueden autenticarse en el gateway y enviar mensajes a servicios en la isla no-SPIFFE.

Con la arquitectura de Islas Conectadas, los gateways se crean en islas no-SPIFFE. Existen muchas razones por las cuales estas islas no-SPIFFE pueden no lograr adoptar fácilmente una arquitectura SPIFFE: puede haber software heredado que no pueda modificarse o actualizarse fácilmente; la isla puede estar usando su propio ecosistema de identificación, como Kerberos; o el sistema puede estar ejecutando workloads en tecnologías poco adecuadas a los modelos de solución SPIFFE existentes.

Cuando un workload habilitado para SPIFFE quiere hablar con un workload en la isla no habilitada para SPIFFE, crea una conexión autenticada con el gateway, que luego crea una conexión con el workload de destino. Esa conexión con el workload de destino puede no estar autenticada o puede usar la solución de identidad no SPIFFE de esa isla. De forma similar, cuando un workload no-SPIFFE quiere conectarse a un workload habilitado para SPIFFE, el workload no-SPIFFE se conecta al gateway, que luego crea una conexión SPIFFE autenticada con el workload de destino habilitado para SPIFFE.

<p><strong>🔁 El contexto de autenticación se termina en el gateway</strong></p>
<p>En este escenario, la autenticación entre el gateway y el workload habilitado para SPIFFE se termina en el gateway. Esto significa que el workload habilitado para SPIFFE puede verificar que está hablando con el gateway apropiado, pero no puede verificar que está hablando con el workload correcto del otro lado. De la misma forma, el workload de destino solo sabe que el servicio de gateway envió una solicitud, perdiendo el contexto de autenticación del workload habilitado para SPIFFE original.</p>

En casos en que las solicitudes y los workflows pasan por una isla no-SPIFFE, puede ser útil utilizar JWT-SVIDs para la propagación entre solicitudes. Aún mejor: usar X509-SVIDs para firmar documentos (como HTTP Message Request Signing) en lugar de solo usar mTLS servicio a servicio, de modo que la autenticidad del mensaje completo pueda ser validada por los workloads habilitados para SPIFFE del otro lado.

## Documentación e Instrumentación

Al prepararse para una implementación, es importante instrumentar los servicios para que se emitan métricas y logs de flujo de forma que:

- Los responsables de la implementación sepan cuáles (y cuántos) servicios están habilitados para SPIFFE y cuáles no.

- Un desarrollador cliente sepa cuáles de los servicios que llama están habilitados para SPIFFE y cuáles no.

- Un dueño de servicio sepa cuántos de sus clientes están llamando al endpoint habilitado para SPIFFE y cuántos aún están llamando al endpoint heredado.

También es importante crear herramientas para ayudar en tareas comunes de debug y resolución de problemas. Introducir SPIFFE en su organización debe empoderar a los desarrolladores y eliminar obstáculos: dejar a los stakeholders con la impresión de que usted está agregando trabajo o creando fricción, en última instancia, ralentizará o detendrá la adopción más amplia.

|  |  |
|----|----|
| **Paso de planificación** | **Consideraciones y observaciones** |
| **Definir para cuáles funciones de seguridad se usará SPIFFE** | Las identidades SPIFFE pueden usarse para crear conexiones mTLS, autorización, logs de auditoría y otros fines. |
| **Determinar los formatos de SVID a usar y para qué finalidad** | Lo más común es usar X509-SVIDs para mTLS; verifique si esto aplica a su caso y si habrá otros usos. |
| **Determinar el número de workloads que necesitarán identidades** | No todo workload necesita identidad, especialmente al inicio de la implementación. |
| **Determinar el número de trust domains separados necesarios** | Cada trust domain necesita su propia implementación de SPIRE Server. Los detalles para tomar esta decisión están en el próximo capítulo. |
| **Mapear lenguajes, frameworks y tecnologías IPC en uso** | Para X509-SVIDs con mTLS, identifique qué web servers (Apache, NGINX, Tomcat, Jetty, etc.) y bibliotecas de cliente están en uso. Verifique la compatibilidad con la verificación de hostname DNS si aplica. |

## Implicaciones de Desempeño

Las implicaciones de desempeño deben considerarse en la planificación de su implementación. Como parte de la preparación, verifique benchmarks de una variedad de workloads representativos de las aplicaciones que su organización ejecuta en producción. Esto garantiza que esté al menos al tanto —e, idealmente, preparado para lidiar— con cualquier problema de desempeño que pueda surgir durante la implementación.

### Desempeño del TLS

En muchas organizaciones, la primera preocupación de los desarrolladores y de los equipos de operaciones es que establecer conexiones mTLS entre servicios será demasiado lento. En hardware moderno, con implementaciones de TLS actuales, el impacto en el desempeño del TLS es mínimo. Grandes empresas como Google y Facebook ya han demostrado públicamente que TLS a escala tiene un overhead despreciable en términos de CPU, memoria y red.

En general, las implicaciones de desempeño dependen de múltiples factores, incluyendo la topología de red, los API gateways, los firewalls L4-L7 y muchos otros. Los protocolos utilizados, su implementación y el tamaño de los certificados y de las claves también pueden afectar el desempeño.

> *"En nuestras máquinas frontend en producción, SSL/TLS representa menos del 1% de la carga de la CPU, utiliza menos de 10 KB de memoria por conexión y genera menos del 2% de sobrecarga en la red. Muchas personas creen que SSL/TLS consume mucho poder de procesamiento, y esperamos que estos números ayuden a aclarar ese mito." — Adam Langley, Google, Overclocking SSL (ver:https://www.imperialviolet.org/2010/06/25/overclocking-ssl.html), 2010*
>
> *"Implementamos TLS a gran escala utilizando balanceadores de carga tanto de hardware como de software. Constatamos que las implementaciones TLS modernas basadas en software, ejecutadas en procesadores convencionales (commodity CPUs), son suficientemente rápidas para manejar tráfico HTTPS intenso sin necesidad de recurrir a hardware criptográfico especializado." — Doug Beaver, Facebook, HTTP2 Expression of Interest (ver: https://lists.w3.org/Archives/Public/ietf-http-wg/2012JulSep/0251.html), 2012*

La tabla a continuación proporciona datos sobre el overhead para dos fases diferentes en comparación con TCP:

|  |  |  |  |  |
|----|----|----|----|----|
| **Fase TLS** | **Overhead de protocolo** | **Latencia** | **CPU** | **Memoria** |
| Handshake | 2 kB (TLS) / 3 kB (mTLS) / +1 kB por cert adicional | 12–17 ms | ~0,5% más que TCP | \<10 kB/conn |
| Transferencia de datos | 22 B/paquete | \<3 µs | \<1% más que TCP | \<10 kB/conn |

**Realizando el Cambio hacia SPIFFE y SPIRE**

*Existe una rica historia de estudios sobre cómo las organizaciones reaccionan, realizan y procesan los cambios, así como sobre la aceptación y adopción de nuevas tecnologías. Hacer justicia a estos temas está más allá del alcance de este libro, pero sería una negligencia no mencionarlos dada su relevancia para una implementación SPIFFE exitosa.*

## Convenciendo de que el Cambio Ocurra

Existen varias formas de convencer a otros de que un cambio debe ocurrir dentro de su organización. A continuación se presentan las palancas que pueden utilizarse para promover la adopción de SPIFFE y SPIRE:

- Utilidad percibida: cuánto cree alguien que SPIFFE será útil para mejorar su desempeño en el trabajo. La capacidad de demostrar resultados tangibles ayuda a mejorar la utilidad percibida.

- Facilidad de uso percibida: cuánto cree alguien que SPIFFE será fácil de usar. La dedicación a la experiencia del usuario por parte de desarrolladores y operadores es esencial.

- Influencia de pares: la percepción de otros respetados en la organización respecto a la adopción de SPIFFE. Tener capital político acumulado en la organización es valioso. Muchas veces, convencer a las personas correctas es más importante que intentar convencer a todos.

- Imagen: el grado en que adoptar SPIFFE elevará el estatus de alguien en la organización.

- Voluntariedad: la medida en que los potenciales adoptantes perciben la adopción como voluntaria u obligatoria. El efecto de esto depende de la cultura de la empresa y de las personalidades individuales.

![Figura](media/image31.png)

*Figura 5.6: Curva de adopción de tecnología (adaptada de la curva normal de Rogers y del Ciclo de la Ilusión de Gartner). El área azul bajo el gráfico representa la cantidad de cambio y el número de adoptantes de SPIFFE (ver:https://en.wikipedia.org/wiki/Technology_adoption_life_cycle). La línea roja representa el entusiasmo y las expectativas de los adoptantes de SPIFFE.*

## Actores de Adopción

Los actores de adopción corresponden a la curva de tecnología y pueden ayudar a definir expectativas sobre cómo ocurrirá la transición hacia SPIFFE y SPIRE. Además de los actores cubiertos en la curva de adopción de tecnología, se agregaron dos más que probablemente enfrentará:

|  |  |
|----|----|
| **Actor** | **Características y estrategia recomendada** |
| **🚀 Innovadores** | Usted mismo: leyó este libro y está liderando el proceso. Necesitan soporte de 'guante blanco': elija voluntarios con buena relación de la categoría Low Hanging Fruit para los primeros pasos. |
| **🌱 Early Adopters** | Destile las lecciones de los innovadores en documentación accesible, herramientas útiles y canales de soporte escalables. Invierta en habilitar las herramientas precursoras para que los desarrolladores queden desbloqueados. |
| **👥 Mayoría temprana y tardía** | El proceso de habilitación ya es una máquina bien aceitada. CI/CD, orquestadores, service meshes y plataformas de contenedores deben estar habilitados para SPIFFE, cubriendo todo el ciclo de vida de la aplicación. |
| **🐢 Rezagados** | Cultura conservadora, personalidad individual o exigencias de compliance. No saque conclusiones precipitadas: investigue la causa raíz y trátela adecuadamente. |
| **⚡ Convertidos forzados** | El último cliente de un servicio ya habilitado puede sentirse forzado. Garantice que su experiencia de adopción sea positiva y ofrezca soporte adicional. |
| **🚧 Resistentes** | Ocurrirán. Facilite e incentive la adopción, destaque ejemplos de éxito. Espere brindar soporte y acompañamiento extra mientras son guiados por el proceso. |

## Consideraciones para Elegir Quién Migra y Cuándo

Mantener la máxima compatibilidad en toda la organización es crítico al seleccionar quién migra y cuándo. Los servicios deben mantener sus interfaces de API y puertos existentes tal como están e introducir sus APIs habilitadas para SPIFFE en nuevos puertos. Esto permite una transición suave y facilita el rollback si es necesario. Los equipos de servicio con clientes de muchos otros equipos deben esperar mantener y dar soporte a ambos endpoints durante un período prolongado (más de 6 meses). Una vez que todos los clientes de un servicio se vuelvan habilitados para SPIFFE y las APIs no-SPIFFE dejen de usarse, los endpoints heredados pueden apagarse.

<p><strong>⚠ No apague los endpoints heredados prematuramente</strong></p>
<p>Preste especial atención a los batch jobs, tareas programadas y otros tipos de patrones de llamada infrecuentes o irregulares. Usted no quiere ser la persona que causó la falla de un job de conciliación de fin de trimestre o fin de año fiscal.</p>

Si su entorno es demasiado grande o complejo para un enfoque totalmente simultáneo, es importante ser criterioso al elegir el orden en que los servicios se vuelven habilitados para SPIFFE. Puede ser útil pensar en términos de grandes rocas (big rocks), frutos bajos (low-hanging fruit) y precursores y habilitadores.

### Grandes Rocas (Big Rocks)

Las grandes rocas son los servicios con el mayor número de clientes únicos y los clientes que se conectan al mayor número de servicios únicos. Atacar las grandes rocas temprano puede ser tentador para acelerar la adopción, pero puede resultar en morder más de lo que se puede masticar, causando problemas y desincentivando a otros a adoptar SPIFFE.

![Figura](media/image32.png)

*Figura 5.7: Grafo simplificado de las llamadas entre microservicios.*

Observando el grafo de llamadas, las grandes rocas pueden identificarse por los nodos con más conexiones: servicios llamados por muchos clientes, clientes que llaman a muchos servicios, y servicios que son simultáneamente cliente y servidor. Migrar estos servicios trae tanto beneficios como riesgos:

- Beneficios: elección atractiva, potencial de adopción rápida, alcance amplio y motivación para que otros adopten.

- Riesgos: mantener 2 endpoints durante un período prolongado, aumento del costo de mantenimiento, complejidad, sobrecarga organizacional, adopción forzada y equipos descontentos.

### Frutos Bajos (Low Hanging Fruit)

Los frutos más bajos son los servicios con uno o pocos clientes, o clientes que se conectan a uno o pocos servicios. Estos son generalmente los más fáciles de guiar en la transición y los adoptantes iniciales ideales. Al decidir cuáles servicios mínimamente conectados migrar primero, es sabio elegir aquellos para los que será más fácil mantener endpoints dobles (heredado y SPIFFE) o aquellos que tendrán que mantener una pila doble por menos tiempo.

- Beneficios: menos riesgo, transición completa más fácil, buenas oportunidades de aprendizaje y de práctica.

- Riesgos: la implementación puede percibirse como lenta y no ser suficientemente visible ni impactante para motivar a los principales dueños de servicios.

### Acelerando la Adopción

Varios precursores y habilitadores pueden impulsar la adopción de SPIFFE en entornos complejos y heterogéneos. Cada uno viene con un conjunto diferente de beneficios y desafíos. Las consideraciones anteriores también se aplican aquí: elija sistemas que tendrán el impacto más amplio y no apague funcionalidades no-SPIFFE hasta tener certeza de que todos los consumidores no-SPIFFE fueron convertidos.

Los precursores incluyen herramientas y servicios (como CI/CD y motores de workflow) que ayudan a otros a adoptar SPIFFE. Las herramientas de desarrollo y operación deben ponerse a disposición de los primeros adoptantes y mejorarse iterativamente a medida que ingresan los early adopters. El objetivo es que las herramientas y servicios habilitadores hayan alcanzado su madurez cuando llegue la mayoría temprana.

**<u>Herramientas para desarrolladores</u>**

Tener herramientas que ayuden a mejorar la productividad es esencial para una implementación exitosa de SPIFFE. Reúna una lista de las herramientas existentes en su organización, usadas a lo largo del ciclo de vida de la aplicación —del desarrollo a las operaciones y al fin de vida— y considere cuáles deben habilitarse para SPIFFE y si nuevas herramientas necesitan construirse, comprarse o implementarse. El tiempo y esfuerzo dedicados a la creación, integración y mejora de herramientas frecuentemente tienen un efecto multiplicador, ahorrando tiempo y esfuerzo a otros.

**<u>Sistemas de Integración y Despliegue Continuo (CI/CD)</u>**

La implementación de SPIFFE en herramientas de CI/CD puede tener un gran impacto en la adopción de SPIFFE por parte de los demás servicios de la organización, pues la mayoría de los equipos interactúa regularmente con sistemas de CI/CD. Por otro lado, esto significa que es una gran tarea volver a todos los consumidores de los sistemas CI/CD SPIFFE-aware, y puede llevar mucho tiempo desactivar todas las integraciones no-SPIFFE.

**<u>Orquestadores de contenedores</u>**

Si su organización ya usa un orquestador de contenedores, como Kubernetes, ¡ya está a mitad de camino! Los orquestadores facilitan la colocación de proxies SPIFFE-aware frente a sus workloads, de modo que los desarrolladores no tengan que preocuparse por ello.

**<u>Service Mesh</u>**

Las arquitecturas de service mesh para microservicios a gran escala son particularmente relevantes como habilitadoras de una implementación de SPIFFE, porque introducir soporte a SPIFFE en el service mesh es una excelente manera de implementar soporte de forma amplia sin necesidad de involucrar a los equipos de desarrollo. La relevancia del service mesh también viene con riesgos: romper un service mesh puede tener efectos de largo alcance en un entorno y resultar en fallas catastróficas.

**Planificando las Operaciones de SPIRE**

## Ejecutando SPIRE día tras día

Se recomienda que el equipo responsable de gestionar y brindar soporte a la infraestructura SPIRE se involucre lo antes posible. Dependiendo de la estructura de su organización, puede ser el caso de que su equipo de seguridad o de plataforma sea responsable de todo el ciclo de vida.

Otro aspecto a considerar es cómo divide las operaciones que involucren cambios que afecten la seguridad, el desempeño y la disponibilidad del sistema. Controles y aprobaciones más rigurosos pueden ser necesarios para alterar cualquier cosa relacionada con su PKI, HSM, rotaciones de claves y operaciones relacionadas. Es posible que ya tenga un proceso de gestión de cambios para esto y, si no lo tiene, este es un excelente momento para empezar a implementarlo.

Su equipo necesita crear Runbooks para diferentes escenarios de falla y probarlos para saber qué hacer y cuáles indicadores esenciales monitorear. Comprender los datos de telemetría y métricas disponibles del SPIRE Server y del Agent y qué significan esos datos, ayudará a sus equipos a evitar indisponibilidades.

## Probando la resiliencia

Los ejercicios de inyección de fallas ayudan a los operadores a analizar el comportamiento del sistema bajo determinadas condiciones de falla. La siguiente lista es un punto de partida —no una guía completa— para construir la checklist de su entorno y modelo de implementación específicos. Es mejor ejecutar todas estas pruebas con diferentes duraciones de inactividad: más cortas que la mitad del TTL configurado y más largas:

1.  Si la implementación SPIRE usa una única instancia de la base de datos, derríbela.

2.  Si está usando una base de datos en clúster con una réplica de escritura y múltiples réplicas de lectura, derribe la instancia de escritura.

3.  Simule la pérdida de una base de datos y pruebe la recuperación de datos. ¿Qué ocurre si no logra recuperar los datos o solo logra recuperarlos a partir de un backup de hace un mes?

4.  Derribe varios de los SPIRE Servers en una implementación de alta disponibilidad (HA).

5.  Derribe el Load Balancer en una implementación HA.

6.  Derribe los agentes después de ser atestados, o simule la pérdida completa del SPIRE Server.

7.  Si está usando una upstream authority, simule la falla de la upstream authority.

8.  Simule el compromiso, la rotación y la revocación de CAs raíz e intermedias.

Defina cuáles métricas son más útiles en cada escenario de prueba, documente los intervalos esperados de valores saludables y peligrosos y mídalos a lo largo del tiempo. Estos escenarios deben estar bien documentados, con los outputs esperados bien definidos, e implementados mediante pruebas automatizadas ejecutadas periódicamente.

## Logging

Como en todos los sistemas, el logging es una parte esencial de SPIRE. Sin embargo, los logs producidos por SPIRE también sirven como evidencia en auditorías e incidentes de seguridad. La inclusión de información de emisión de identidad, así como de detalles de attestation observables, puede usarse para comprobar el estado de determinados workloads y servicios. Como los logs pueden considerarse evidencia, considere las siguientes cuestiones al armar una solución de logging:

- La retención de logs debe cumplir con los requisitos legales de su organización.

- El sistema de logging debe tener alta disponibilidad tanto en la admisión de logs como en el almacenamiento.

- Los logs deben ser a prueba de adulteración y necesitan proporcionar evidencia de ello.

- El sistema de logging debe ser capaz de proporcionar una cadena de custodia.

## Monitoreo

Además de la salud habitual de los componentes SPIRE para garantizar que el sistema esté funcionando correctamente, debe configurar el monitoreo de las configuraciones de servidores, agentes y trust bundles para detectar cambios no autorizados, pues estos componentes son la base de la seguridad del sistema. Además, el monitoreo de la emisión de identidades y de la comunicación entre servidores y agentes puede realizarse para detectar anomalías.

SPIRE ofrece soporte flexible para reportes de métricas mediante telemetría, permitiendo la recolección de métricas con múltiples recolectores. Los recolectores de métricas actualmente soportados son Prometheus, Statsd, DogStatsd y M3. Múltiples recolectores pueden configurarse simultáneamente, tanto en los servidores como en los agentes.

<table>
<colgroup>
<col style="width: 25%" />
<col style="width: 74%" />
</colgroup>
<tbody>
<tr>
<td><strong>Componente</strong></td>
<td><strong>Métricas disponibles</strong></td>
</tr>
<tr>
<td><strong>Server</strong></td>
<td><ul>
<li><p>Operaciones de Management API</p></li>
<li><p>Operaciones de base de datos por API</p></li>
<li><p>Operaciones de API de emisión de SVID</p></li>
<li><p>Rotación y gestión de claves</p></li>
</ul></td>
</tr>
<tr>
<td><strong>Agent</strong></td>
<td><ul>
<li><p>Interacciones con el Server</p></li>
<li><p>Rotación de SVID y mantenimiento de cache</p></li>
<li><p>Workload attestation</p></li>
</ul></td>
</tr>
</tbody>
</table>
