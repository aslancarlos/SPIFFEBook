# Capítulo 2 — Beneficios

*Los beneficios de implementar SPIFFE y SPIRE en su infraestructura, desde las perspectivas de negocio y de tecnología.*

## Para Todos, en Todo Lugar

SPIFFE y SPIRE tienen como objetivo fortalecer la identificación estandarizada de componentes de software, aprovechable en sistemas distribuidos por cualquier persona, en cualquier lugar. El panorama tecnológico de infraestructura moderno es intrincado. Los entornos se vuelven cada vez más heterogéneos, con combinaciones de inversiones en hardware y en software. Mantener la seguridad del software estandarizando cómo los sistemas definen, atestiguan y mantienen la identidad del software —independientemente de dónde o por quién se implemente— confiere innumerables beneficios.

<p><strong>💼 Para Líderes de Negocio</strong></p>
<p>SPIFFE y SPIRE pueden reducir significativamente los costos asociados al overhead de gestionar y emitir documentos de identidad criptográfica (como certificados X.509), además de acelerar el desarrollo y la implementación al eliminar la necesidad de que los desarrolladores comprendan las tecnologías de identidad y autenticación exigidas para proteger la comunicación servicio a servicio.</p>

<p><strong>🔌 Para Proveedores de Servicio y Proveedores de Software</strong></p>
<p>SPIFFE y SPIRE resuelven un problema crítico de identidad común al interconectar diversas soluciones en un producto. SPIFFE puede usarse como base para las capacidades TLS de un producto y para la gestión/autenticación de usuarios de una sola vez. En otro ejemplo, SPIFFE puede sustituir la necesidad de gestionar y emitir API tokens para el acceso a la plataforma, aportando rotación automática y eliminando la carga de almacenamiento y gestión de esos tokens.</p>

<p><strong>🛡️ Para Profesionales de Seguridad</strong></p>
<p>SPIFFE y SPIRE entregan autenticación mutua en entornos no confiables sin la necesidad de intercambiar secretos. Los límites de seguridad y administrativos pueden delinearse fácilmente, y la comunicación puede ocurrir entre ellos cuando y donde la política lo permita, además de resolver el problema de root of trust y de conformidad regulatoria.</p>

<p><strong>⚙️ Para Desarrolladores, Ops y DevOps</strong></p>
<p>SPIFFE y SPIRE son compatibles con innumerables herramientas a lo largo del ciclo de vida de desarrollo de software y entregan abstracción de la gestión de identidad con interoperabilidad para workloads y aplicaciones cloud native. Los desarrolladores pueden enfocarse directamente en la lógica de negocio, sin preocuparse por certificados, claves privadas y JSON Web Tokens (JWTs).</p>

## Para Líderes de Negocio

### Las organizaciones modernas tienen necesidades modernas

En el entorno de negocios actual, entregar rápidamente experiencias innovadoras al cliente por medio de aplicaciones y servicios diferenciados es esencial para la ventaja competitiva. Como resultado, las organizaciones son testigos de un cambio en la forma en que las aplicaciones y los servicios se diseñan, construyen e implementan. Nuevas tecnologías, como la nube y los containers, ayudan a las organizaciones a lanzar productos más rápidamente y a escala. Los servicios necesitan desarrollarse a alta velocidad e implementarse en una amplia variedad de plataformas. A medida que el desarrollo se acelera, estos sistemas se vuelven cada vez más interdependientes e interconectados para ofrecer una experiencia consistente al cliente.

Las organizaciones pueden verse impedidas de alcanzar alta velocidad y conquistar participación de mercado por razones como la conformidad regulatoria, la escasez de expertise y los desafíos de interoperabilidad entre equipos, organizaciones y soluciones existentes.

### El impacto de la interoperabilidad

A medida que los sistemas evolucionan, la necesidad de interoperabilidad crece indefinidamente. Equipos desconectados construyen servicios aislados y desconocidos entre sí, aunque eventualmente necesiten volverse conscientes unos de otros. Ocurren adquisiciones, lo que exige que nuevos sistemas, o incluso nunca vistos, se integren a los sistemas existentes. Se establecen relaciones de negocio, lo que demanda nuevos canales de comunicación con servicios que pueden residir en las capas más profundas del stack. Todos estos desafíos giran en torno a la pregunta: "¿Cómo conecto todos estos servicios de forma segura, cada uno con sus propias propiedades e historial únicos?"

La integración tecnológica resultante de convergencias organizacionales puede ser un desafío cuando diferentes stacks tecnológicos necesitan integrarse e interoperar. Alinearse en un estándar común y aceptado por la industria para la comunicación sistema a sistema con identidad y autenticación simplifica los aspectos técnicos de la interoperabilidad y la integración plena entre múltiples stacks.

SPIFFE aporta una comprensión compartida sobre lo que constituye la identidad de software. Al aprovechar aún más SPIFFE Federation, componentes en sistemas distintos de diferentes organizaciones o equipos pueden establecer confianza para comunicarse de forma segura, sin el overhead adicional de construcciones como túneles VPN, certificados sueltos o credenciales compartidas.

### Conformidad y auditabilidad

La auditabilidad en la implementación SPIRE garantiza que las identidades que ejecutan acciones no puedan repudiarlas, gracias a la aplicación de la autenticación mutua en el entorno. Además, los documentos de identidad emitidos por SPIFFE/SPIRE habilitan el uso generalizado de TLS con autenticación mutua, resolviendo efectivamente uno de los desafíos más difíciles asociados a proyectos de esta naturaleza. Beneficios adicionales del TLS con autenticación mutua incluyen el cifrado nativo de los datos en tránsito entre servicios, protegiendo no solo la integridad de las comunicaciones, sino también la confidencialidad de datos sensibles o propietarios.

![Figura](media/image8.png)

*Figura 2.1: Cumpliendo objetivos de conformidad y regulatorios de forma integrada a SPIFFE.*

Otro requisito común de conformidad es impuesto por el Reglamento General de Protección de Datos (GDPR), que exige que los datos de la Unión Europea (UE) residan enteramente en la UE, sin transitar ni ser procesados por entidades fuera de su jurisdicción. Con múltiples raíces de confianza, las organizaciones globales pueden garantizar que las entidades de la UE se comuniquen únicamente con otras entidades de la UE.

### \
Equipo de especialistas

Garantizar que los equipos de desarrollo, seguridad y operaciones estén equipados con el conocimiento y la experiencia correctos para manejar adecuadamente sistemas sensibles a la seguridad sigue siendo un desafío significativo. Las empresas necesitan poder contratar desarrolladores con conjuntos de habilidades basados en estándares, reduciendo el tiempo de onboarding y mejorando el time-to-market con menor riesgo.

Resolver el problema de entregar identidad criptográfica a cada instancia de software de forma automatizada —y habilitar la rotación de credenciales desde la raíz— representa un gran desafío. Para los equipos de seguridad y operaciones, el expertise necesario para implementar tales sistemas es escaso. Mantener las operaciones del día a día sin depender del conocimiento comunitario o de la industria agrava el problema, llevando a indisponibilidades y a conflictos entre equipos.

No se puede esperar razonablemente que los desarrolladores conozcan o se conviertan en especialistas en cuestiones prácticas de seguridad, especialmente en lo que respecta a la identidad de servicios en entornos organizacionales. Además, el pool de profesionales de seguridad con profundidad de conocimiento en desarrollo, operaciones y ejecución de cargas de trabajo es limitado. Aprovechar un estándar y una especificación abiertos para resolver problemas críticos de identidad permite que individuos sin experiencia previa amplíen su conocimiento por medio de una comunidad bien apoyada y en crecimiento de usuarios y profesionales de SPIFFE/SPIRE.

### Ahorro de costos

La adopción de SPIFFE/SPIRE posibilita ahorro de costos en varios frentes, incluyendo la reducción del lock-in en la nube o en la plataforma, la mejora de la productividad de los desarrolladores y la menor dependencia de expertise especializado, entre otros.

Al abstraer las interfaces de identidad de los proveedores de nube en un conjunto de APIs comunes bien definidas, construidas sobre estándares abiertos, SPIFFE reduce significativamente la carga de desarrollar y mantener aplicaciones conscientes de la nube. Como SPIFFE es agnóstico de plataforma, puede implementarse prácticamente en cualquier lugar. Este diferencial ahorra tiempo y dinero cuando se necesita un cambio de tecnología de plataforma y puede incluso fortalecer las posiciones de negociación con los proveedores de plataforma existentes. Históricamente, los servicios de gestión de identidad y acceso son el comando y control de todas las implementaciones de una organización: los proveedores de servicios de nube lo saben y explotan esa restricción como el principal mecanismo de lock-in.

También hay ahorros significativos en la productividad de los desarrolladores. Dos aspectos importantes de SPIFFE/SPIRE desbloquean estos ahorros: la emisión y gestión totalmente automatizadas de identidad criptográfica y de su ciclo de vida asociado, y la uniformidad y descarga de la autenticación y el cifrado de comunicación, servicio a servicio. Al eliminar los procesos manuales asociados al primer aspecto, y el tiempo dedicado a investigación y ensayo/error en el segundo, los desarrolladores pueden enfocarse mejor en lo que les importa: la lógica de negocio.

|  |  |
|----|----|
| **Impulsando la Productividad de los Desarrolladores — Métrica** | **Valor** |
| Tiempo promedio dedicado por dev a obtener credenciales y configurar protocolos de autenticación/confidencialidad por componente de aplicación (horas) | 2 |
| Reducción en el tiempo dedicado por el dev a obtener credenciales por componente | 95% |
| Tiempo promedio dedicado por el dev a aprender e implementar controles de API gateways, secret stores, etc. (horas) | 1 |
| Reducción en el tiempo de los devs para aprender e implementar controles de API gateways, secret stores, etc. | 75% |
| Número de nuevos componentes de aplicación desarrollados en el año | 200 |
| Horas ahorradas proyectadas con mayor productividad de los devs | 530 |

Como hemos visto históricamente, organizaciones del Fortune 50 que emplean ingenieros altamente calificados y especializados tardaron décadas en resolver este problema de identidad. Agregar SPIFFE/SPIRE al catálogo de soluciones cloud native de una organización permite construir sobre años de talento hiper especializado en seguridad y desarrollo sin el costo correspondiente.

Con una comunidad robusta que soporta implementaciones de algunas decenas a cientos de miles de nodos, la experiencia de SPIFFE/SPIRE, al operar en entornos complejos y de gran escala, puede atender las necesidades de la organización.

## Para Proveedores de Servicio y Proveedores de Software

Reducir la carga impuesta al cliente durante el uso de un producto es siempre el objetivo número uno de cualquier buen product manager. Es importante comprender las implicaciones prácticas de funcionalidades que parecen inofensivas a primera vista. Por ejemplo, si un producto de base de datos necesita soportar TLS por exigencia de conformidad del cliente, puede parecer simple agregar algunos parámetros configurables al producto y dar el trabajo por terminado.

Lamentablemente, esto transfiere desafíos significativos al cliente. Desafíos similares surgen incluso en la gestión aparentemente simple de usuarios. Considere las siguientes dificultades del cliente que ambas funcionalidades comunes introducen por defecto:

- ¿Quién genera los certificados y las contraseñas, y cómo?

- ¿Cómo se distribuyen con seguridad a las aplicaciones que los necesitan?

- ¿Cómo se restringe el acceso a claves privadas y contraseñas?

- ¿Cómo se almacenan estos secretos para que no se filtren a los backups?

- ¿Qué sucede cuando un certificado expira o cuando una contraseña necesita cambiarse? ¿El proceso es disruptivo?

- ¿Cuántas de estas tareas involucran necesariamente a un operador humano?

> ![Figura](media/image9.png)

Todas estas preguntas necesitan responderse antes de que estas funcionalidades sean viables desde el punto de vista del cliente. Con frecuencia, las soluciones inventadas o implementadas por el cliente son operacionalmente dolorosas.

Estas cargas para el cliente son muy reales. Algunas organizaciones tienen equipos enteros dedicados a gestionarlas. Con solo soportar SPIFFE, todas las preocupaciones anteriores se alivian. El producto puede integrarse a la infraestructura existente y obtener soporte de TLS gratuitamente. Además, la identidad del cliente (usuario) conferida por SPIFFE puede eliminar la necesidad de gestionar directamente las credenciales del usuario, como las contraseñas.

### Gestión de acceso a la plataforma

Acceder a un servicio o plataforma —como un servicio SaaS— involucra desafíos similares. En última instancia, estos desafíos se reducen a la dificultad inherente de la gestión de credenciales, especialmente cuando la credencial es un secreto compartido.

Considere los tokens de API por un momento: el uso de tokens de API es común entre los proveedores de SaaS para autenticar llamadores de API no humanos. Son, de hecho, contraseñas y cada uno debe ser cuidadosamente gestionado por el cliente. Todos los desafíos listados anteriormente se aplican aquí. Las plataformas que soportan autenticación SPIFFE alivian enormemente las cargas del cliente asociadas al acceso a la plataforma, resolviendo de una sola vez los problemas de almacenamiento, emisión y ciclo de vida. Aprovechando SPIFFE, el problema se reduce simplemente a conceder a un determinado workload los privilegios deseados.

## Para profesionales de seguridad

La innovación técnica no puede ser un obstáculo para productos seguros. Las herramientas y los controles de seguridad necesitan una integración fluida con productos y métodos modernos que no comprometan la autonomía del desarrollo de software ni representen una carga para el éxito de la organización. Las organizaciones necesitan productos de software fáciles de usar que ofrezcan seguridad adicional a las herramientas existentes.

SPIRE no es la solución definitiva para todos los problemas de seguridad. No elimina la necesidad de prácticas de seguridad robustas y de defensa en profundidad o de seguridad en capas. Sin embargo, aprovechar SPIFFE/SPIRE para proporcionar una root of trust en redes no confiables permite que las organizaciones den un paso significativo hacia una arquitectura zero trust como parte de una estrategia de seguridad integral.\
https://csrc.nist.gov/publications/detail/sp/800-207/final

### Seguridad por defecto (Secure-by-default)

SPIRE puede ayudar a mitigar diversas amenazas importantes de OWASP. (https://owasp.org/www-project-top-ten/ . Para reducir la probabilidad de brecha derivada del compromiso de credenciales, SPIRE proporciona una identidad fuertemente atestiguada para autenticación en toda la infraestructura. La automatización que mantiene la promesa de garantía hace que la plataforma sea segura por defecto, eliminando una carga adicional de configuración para los equipos de desarrollo.

Para organizaciones que buscan resolver los problemas de root of trust y de identidad en sus productos o servicios, SPIFFE/SPIRE también atiende las necesidades de seguridad del cliente al habilitar la autenticación mutua TLS generalizada, garantizando comunicaciones seguras entre workloads, independientemente de dónde estén implementados. Además, como todo producto open source, la comunidad y los contribuidores detrás del código base proporcionan múltiples pares de ojos para examinar el código antes y después del merge, una implementación de la "Ley de Linus" (https://en.wikipedia.org/wiki/Linus%27s_law) que va más allá del principio de cuatro ojos para garantizar que posibles bugs o problemas de seguridad conocidos se detecten antes de llegar a la distribución.

### Aplicación de políticas

Las APIs de SPIRE proporcionan un mecanismo para que los equipos de seguridad apliquen políticas de autenticación consistentes entre plataformas y unidades de negocio de forma fácil de usar. Cuando se combina con una política bien definida, las interacciones entre servicios pueden mantenerse al mínimo, garantizando que solo los workloads autorizados puedan comunicarse entre sí. Esto restringe la superficie de ataque potencial de una entidad maliciosa y puede activar alertas en la regla de denegación por defecto del motor de política.

SPIRE utiliza un poderoso motor de atestación multifactorial que opera en tiempo real para determinar, con certeza, la emisión de identidades criptográficas. También emite, distribuye y renueva automáticamente credenciales de corta duración para garantizar que la arquitectura de identidad de la organización refleje con precisión el estado operacional de los workloads.

### Zero trust

Adoptar un modelo zero trust en la arquitectura reduce el radio de impacto (blast radius) en caso de brecha. La autenticación mutua y la revocación de confianza pueden impedir que un servidor de aplicación front-end comprometido exfiltre datos de bases de datos no relacionadas que puedan estar disponibles en la red o dentro de un cluster. Aunque sea improbable en organizaciones con seguridad de red rigurosa, SPIFFE/SPIRE ciertamente agrega capas de defensa para mitigar vulnerabilidades y puntos de exposición derivados de firewalls mal configurados o de inicios de sesión predeterminados no modificados. También desplaza las decisiones de seguridad de direcciones IP y números de puerto —que pueden manipularse de forma indetectable— hacia identificadores criptográficos que cuentan con mecanismos de verificación de integridad.

![Figura](media/image10.png)

### Logging y monitoreo

SPIRE puede ayudar a mejorar la observabilidad de la infraestructura. Los eventos críticos de SPIRE —como solicitudes y emisiones de identidad— son eventos registrables que ayudan a proporcionar una visión más completa de la infraestructura. SPIRE también genera eventos para una variedad de acciones, incluyendo registros de identidad, cancelaciones de registro, intentos de atestación, emisión de identidad y rotaciones. Estos eventos pueden agregarse y enviarse a la solución de gestión de información y eventos de seguridad (SIEM) de la organización para monitoreo centralizado.

**Para Dev, Ops y DevOps**

*Aunque sea posible cuantificar mejoras en la productividad del desarrollador o incluso de la operación al adoptar y soportar SPIFFE/SPIRE independientemente del entorno, el resultado es que esto alivia gran parte del trabajo repetitivo (toil) que enfrentan los equipos, reintroduciendo foco, flujo y satisfacción en el trabajo diario.*

### Foco

La seguridad no puede ser un obstáculo para la innovación técnica. Las herramientas y los controles de seguridad necesitan una integración fluida con productos y métodos modernos que no comprometan la autonomía del desarrollo ni representen una carga para el equipo de operaciones.

SPIFFE y SPIRE proporcionan un plano de control de identidad de servicios uniforme disponible por medio de una API consistente entre plataformas y dominios, para que el equipo pueda concentrarse en entregar aplicaciones y productos sin preocupaciones ni configuraciones especiales para el destino. Cada desarrollador puede aprovechar esta API para autenticar de forma segura y fácil entre plataformas y dominios.

Los desarrolladores también pueden solicitar y recibir identidades para construir controles adicionales específicos de la aplicación, mientras que operadores y equipos de DevOps pueden gestionar y escalar identidades de forma automatizada, implementando y ejecutando simultáneamente políticas que consumen esas identidades. Además, los equipos pueden usar OIDC Federation para correlacionar identidades SPIFFE con varios sistemas de autenticación en la nube, como AWS IAM, reduciendo la necesidad de gestionar secretos complejos.

### Flujo

Toda credencial que se genera sufre del mismo problema: en algún momento, necesitará cambiarse o revocarse. Cuando llega el momento, el proceso suele ser manual y doloroso, y, al igual que en las implementaciones, cuanto menos frecuente, más doloroso se vuelve. La falta de familiaridad con el proceso y las indisponibilidades derivadas de falta de agilidad o de procedimientos de actualización complicados son comunes.

Cuando la rotación es necesaria, frecuentemente exige cambios de contexto costosos para operadores y desarrolladores. SPIFFE/SPIRE aborda esto al tratar la rotación como una función central crítica. Está totalmente automatizada y ocurre regularmente sin intervención humana. La frecuencia de rotación es una elección del operador e involucra trade-offs; sin embargo, no es inusual que las credenciales SPIFFE roten cada hora. Este enfoque frecuente y automatizado minimiza las interrupciones de operadores y desarrolladores derivadas de la gestión del ciclo de vida de las credenciales.

Es importante observar que no solo la rotación está automatizada. La emisión inicial de la credencial —más comúnmente en forma de un certificado X.509— también está totalmente automatizada. Esto agiliza el flujo del desarrollador, retirando de la checklist la tarea de generar u obtener la credencial al iniciar un nuevo servicio.

![Figura](media/image11.png)

### Interoperabilidad

Los desarrolladores e integradores ya no necesitan frustrarse con la falta de interoperabilidad entre las soluciones de identidad segura y de autenticación de la organización. SPIRE proporciona un modelo de plugins que permite a desarrolladores e integradores extender SPIRE para atender sus necesidades. Esta capacidad es particularmente importante si la organización requiere un conjunto de APIs propietarias para generar las claves de SPIRE, o si las claves de firma intermedias de SPIRE deben residir en un Key Management Service (KMS) propietario específico. Los desarrolladores tampoco necesitan preocuparse por desarrollar wrappers personalizados para nuevos workloads a incorporar, pues la organización se adhiere a una especificación abierta.

Muchos equipos temen alterar o eliminar reglas de firewall que permiten el tráfico entre redes por el potencial efecto adverso sobre la disponibilidad de sistemas críticos. Los operadores pueden limitar el alcance de las identidades y de sus políticas asociadas a las aplicaciones en lugar de aplicarlas globalmente. Las identidades y políticas de alcance local dan a los operadores la confianza para realizar cambios sin miedo a causar impacto en sistemas dependientes.

### Mejora del trabajo diario

Sin un sistema robusto de identidad de software, la gestión de acceso de servicio a servicio se realiza frecuentemente por medio de controles de nivel de red (por ejemplo, políticas basadas en IP/puerto). Lamentablemente, este enfoque genera una cantidad significativa de trabajo operacional repetitivo asociado a la gestión de listas de control de acceso de red (ACLs). A medida que la infraestructura elástica sube y baja y las topologías de red cambian, estas ACLs necesitan atención y mantenimiento constantes. Pueden incluso impedir la activación de nueva infraestructura, pues los sistemas existentes necesitan ser informados sobre la existencia de las nuevas partes.

SPIFFE y SPIRE buscan reducir este trabajo repetitivo, pues el concepto de identidad de software es relativamente estable en comparación con el arreglo de hosts y de workloads en una red. Además, abren el camino para delegar la decisión de autorización a los propios dueños del servicio, que están en mejor posición para tomarlas. Por ejemplo, los dueños de servicio que desean conceder acceso a un nuevo consumidor no necesitan preocuparse por detalles de nivel de red en la creación de la política de acceso: simplemente declaran el nombre del servicio al que desean conceder acceso y siguen adelante.

SPIFFE/SPIRE también mejora la observabilidad, el monitoreo y, en última instancia, la adherencia a los Service Level Objectives (SLOs). Al normalizar la identidad de software en muchos tipos diferentes de sistemas —no necesariamente solo containerizados o cloud-native— y al proporcionar un rastro de auditoría de las emisiones y del uso de identidad, SPIFFE/SPIRE puede mejorar significativamente la conciencia situacional antes, durante y después de un incidente. Los equipos más maduros pueden incluso descubrir que mejoran su capacidad de prever problemas antes de que afecten la disponibilidad del servicio.
