# Capítulo 8 — Usando Identidades SPIFFE para Informar la Autorización

## Construyendo autorización Sobre SPIFFE

SPIFFE se enfoca en la emisión y la interoperabilidad de identidades criptográficas seguras para software, pero no aborda directamente el uso o el consumo de esas identidades. SPIFFE frecuentemente actúa como la piedra angular de un sistema de autorización robusto, y los SPIFFE ID, en sí mismos, desempeñan un papel importante en esa historia.

## Autenticación vs. Autorización (AuthN vs. AuthZ)

Una vez que un workload tiene una identidad criptográfica segura, puede probar su identidad a otros servicios — lo que es autenticación. Una vez autenticado, el servicio puede elegir qué acciones están permitidas — esto es autorización. En algunos sistemas, cualquier entidad autenticada también está autorizada. Como SPIFFE concede identidades automáticamente a los servicios al iniciarse, es vital entender claramente que no toda entidad capaz de autenticarse debe ser autorizada.

## Modelos de Autorización

|  |  |  |  |
|----|----|----|----|
| **Modelo** | **Cómo funciona** | **Ventajas** | **Desafíos** |
| Allowlist | Lista de SPIFFE ID autorizados por recurso. | Simple, fácil de entender. Ideal para ecosistemas pequeños. | No escala: cada nuevo servicio puede exigir la actualización de muchas listas. |
| RBAC(Role-Based) | Los servicios son asignados a roles; el acceso es controlado por rol. | Escala mejor: los nuevos servicios se asignan a roles existentes. | El SPIFFE ID debe ser estático — los roles deben mapearse externamente, no codificarse en el ID. |
| ABAC(Attribute-Based) | Decisiones basadas en atributos (región, entorno, organización) codificados o derivados del SPIFFE ID. | Muy flexible; soporta políticas complejas y situacionales. | Mayor complejidad de diseño y mantenimiento de las políticas. |
| OPA (Open Policy Agent) | Motor de políticas CNCF con lenguaje Rego; se integra con Envoy y SPIRE. | Políticas elaboradas con ABAC/RBAC; testeables con unit tests; gestionadas vía CI/CD. | Curva de aprendizaje del lenguaje Rego; infraestructura adicional. |

### Allowlists

En ecosistemas pequeños, o al comenzar con SPIFFE y SPIRE, mantener las cosas simples es la mejor opción. Una allowlist es una lista de identidades autorizadas asociada a cada recurso. La ventaja es la simplicidad — pero la escalabilidad se vuelve un obstáculo cuando la organización tiene cientos o miles de identidades: cada nuevo servicio puede exigir la actualización de muchas listas.

|                                                             |
|-------------------------------------------------------------|
| ghostunnel server --allow-uri spiffe://example.com/blog/web |

### RBAC — Control de Acceso Basado en Roles

En RBAC, los servicios son asignados a roles y el control de acceso se define con base en esos roles. Aunque es posible codificar el rol de un servicio en su SPIFFE ID, esto generalmente es una mala práctica — el SPIFFE ID es estático, mientras que los roles pueden necesitar cambiar. Lo mejor es usar un mapeo externo de SPIFFE ID a los roles.

### ABAC — Control de Acceso Basado en Atributos

En ABAC, las decisiones de autorización se basan en atributos asociados a un servicio. En conjunto con RBAC, ABAC puede ser una herramienta poderosa para fortalecer las políticas de autorización. Por ejemplo, para cumplir requisitos legales, puede ser necesario limitar el acceso a una base de datos a servicios de una región específica — esa información de región puede ser un atributo en el modelo ABAC codificado en el esquema de SPIFFE ID.

**Diseñando esquemas de SPIFFE ID para autorización**

La especificación SPIFFE no especifica ni limita qué información puede codificarse en un SPIFFE ID. Las únicas limitaciones provienen del tamaño máximo de la extensión SAN y de los caracteres permitidos.

<p><strong>⚠ Cuidado extremo al codificar metadatos de autorización en el SPIFFE ID</strong></p>
<p>Use cautela extrema al codificar metadatos de autorización en el formato del SPIFFE ID de su organización. El SPIFFE ID es estático y puede ser difícil de migrar — los cambios en el esquema afectan a todos los sistemas que dependen de la identidad.</p>

## Ejemplos de Esquemas SPIFFE

Para tomar una decisión de autorización con base en substrings del SPIFFE ID, es necesario definir el significado de cada parte de la identidad. Un esquema puede ser ordenado — donde la primera parte representa la región, la segunda el entorno, y así sucesivamente:

<p>spiffe://trust.domain.org/&lt;region&gt;/&lt;dev|staging|prod&gt;/&lt;organizacion&gt;/&lt;workload&gt;</p>
<p>Ejemplo:</p>
<p>spiffe://trust.domain.org/us-east/prod/pagos/checkout-api</p>

![Figura](media/image52.png)

*Figura 8.1: Componentes de un SPIFFE ID y sus posibles significados en una organización.*

![Figura](media/image53.png)

*Figura 8.2: Ilustración de otro esquema potencial de SPIFFE ID, variando según el orquestador (Kubernetes vs. OpenShift).*

## Evolución del Esquema — Compatibilidad y Versionado

Las organizaciones cambian, y los requisitos del esquema de identidad también. Dos mecanismos ayudan a lidiar con esto:

### Esquema basado en pares clave-valor

Los pares clave-valor son, por naturaleza, no ordenados, lo que facilita la adición de nuevos campos sin grandes cambios. Usando un delimitador conocido (como ':'):

|  |
|----|
| spiffe://trust.dominio.org/entorno:dev/region:br-sp/org:pagos/nombre:checkout |

Con este modelo, se pueden agregar nuevos campos sin alterar la estructura subyacente del esquema. Los consumidores procesan la identidad como un conjunto de pares clave-valor.

### Versionado

Otra solución es incorporar versionado al esquema — lo que permite evolucionarlo manteniendo compatibilidad con versiones anteriores. El resto de los sistemas sigue el mapeo entre versiones y entidades codificadas:

<p>spiffe://trust.domain.org/v1/region/entorno/org/workload</p>
<p>spiffe://trust.domain.org/v2/region/datacenter/entorno/org/workload</p>

**Ejemplos de autorización con HashiCorp Vault**

Vault es un secret store: los administradores pueden usarlo para almacenar de forma segura secretos, como contraseñas, claves de API y claves privadas que los servicios puedan necesitar. Como muchas organizaciones aún necesitan almacenar secretos de forma segura, usar SPIFFE para acceder a Vault es una necesidad común.

## Configurando Vault para Identidades SPIFFE

Vault maneja tareas de autenticación y autorización de identidad al tratar solicitudes de clientes. Vía TLS Certificate Auth Method o JWT/OIDC Auth Method, puede configurarse para reconocer y validar JWTs y X509-SVIDs generados por SPIFFE. El trust bundle necesita configurarse en esas interfaces para que los SVIDs puedan autenticarse.

## Ejemplo RBAC con SPIFFE en Vault

Vault permite crear reglas que definen qué identidades pueden acceder a qué secretos. En un ejemplo de política RBAC simple, dos identidades específicas reciben acceso a un conjunto de permisos:

<p>{</p>
<p>"display_name": "medical-access-role",</p>
<p>"allowed_common_names": [</p>
<p>"spiffe://example.org/eu-de/prod/medical/data-proc-1",</p>
<p>"spiffe://example.org/eu-de/prod/medical/data-proc-2"</p>
<p>],</p>
<p>"token_policies": "medical-use"</p>
<p>}</p>

Esta regla concede a las dos identidades acceso al secret medical-use. Vault se encarga del mapeo de dos SPIFFE ID distintos a la misma política de control de acceso — lo que hace que esto sea RBAC, en lugar de una simple allowlist.

## Ejemplo ABAC con SPIFFE en Vault

En algunos casos, es más fácil diseñar políticas de autorización basadas en atributos. Con el uso de wildcards, es posible crear una política que autorice workloads con un determinado prefijo de SPIFFE ID — útil para batch jobs efímeros que reciben sufijos aleatorios:

<p>{</p>
<p>"display_name": "medical-access-role",</p>
<p>"allowed_common_names": [</p>
<p>"spiffe://example.org/eu/prod/medical/batch-job*"</p>
<p>],</p>
<p>"token_policies": "medical-use"</p>
<p>}</p>

Otra variación usa un wildcard regional para autorizar únicamente data-proc workloads en cualquier data center de la UE — de modo que los nuevos data centers europeos son automáticamente cubiertos por la política existente:

|  |
|----|
| "allowed_common_names": \["spiffe://example.org/eu-\*/prod/medical/data-proc"\] |

## Open Policy Agent (OPA)

Open Policy Agent (OPA) es un proyecto de la CNCF que ofrece autorización avanzada. Usando un lenguaje de dominio específico llamado Rego, evalúa eficientemente las propiedades de una solicitud entrante y determina a qué recursos debe tener acceso. Con Rego, es posible diseñar políticas elaboradas, incluyendo ABAC y RBAC — y almacenarlas en archivos de texto, gestionarlas vía CI/CD y someterlas a pruebas unitarias.

<p># Permite que el servicio Backend acceda al servicio DB</p>
<p>allow {</p>
<p>http_request.path == "/good/db"</p>
<p>http_request.method == "GET"</p>
<p>svc_spiffe_id == "spiffe://domain.test/eu-du/backend-server"</p>
<p>}</p>

El proxy Envoy se integra tanto con SPIRE como con OPA, permitiendo comenzar inmediatamente sin alterar el código de los servicios. Para políticas de autorización más elaboradas, OPA es una excelente opción.

## Resumen del Capítulo 8

La autorización es un tema enorme y complejo por sí solo, mucho más allá del alcance de este libro. Sin embargo, como en muchos otros aspectos del ecosistema que interactúa con la identidad, es útil entender la relación de la identidad con la autorización y, de forma más amplia, con las políticas. En este capítulo, se presentaron diversas formas de pensar sobre la autorización usando identidades SPIFFE, así como consideraciones de diseño relacionadas con ellas — lo que ayudará a orientar mejor el diseño de su solución de identidad para atender las necesidades de autorización y de política de su organización.
