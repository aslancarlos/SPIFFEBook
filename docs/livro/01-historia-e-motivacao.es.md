# Capítulo 1 — Historia y Motivación del SPIFFE

<p><em>Este capítulo contextualiza la motivación para el surgimiento del SPIFFE y la forma en que fue creado.</em></p>

## Motivación y Necesidad Abrumadora

No llegamos a donde estamos hoy sin antes pasar por algunos dolores del crecimiento.

Cuando internet se volvió ampliamente disponible en 1981, había apenas 213 servidores distintos y la seguridad apenas se consideraba una preocupación [^1]. Con el aumento del número de computadoras interconectadas, la seguridad siguió siendo un punto débil: vulnerabilidades fácilmente explotables llevaron a ataques masivos, como el Morris Worm [^2], que comprometió la mayoría de los servidores Unix en internet en 1988, y el gusano Slammer [^3], que se propagó por cientos de miles de servidores Windows en 2003.

Con el paso de las décadas, los estándares convencionales de defensa de perímetro existentes no se adaptan a las arquitecturas computacionales ni a los límites en constante evolución de la tecnología moderna. Soluciones puntuales y tecnologías se fueron apilando unas sobre otras para cubrir las grietas crecientes en las que los conceptos básicos de seguridad de red no acompañaron las tendencias de modernización.

Entonces, ¿por qué el modelo de perímetro sigue siendo tan prevalente y qué necesitamos hacer para corregir sus deficiencias?

A lo largo de los años, hemos observado tres tendencias considerables que evidencian los estándares convencionales de perímetro como obstáculos para el futuro de las redes:

- El software ya no se ejecuta en servidores individuales controlados por la organización. Desde 2015, el nuevo software se construye típicamente como una colección de microservicios que pueden escalarse individualmente o migrarse a proveedores de hospedaje en la nube. Si no se puede trazar una línea precisa alrededor de los servicios que necesitan protegerse, es imposible construir una barrera a su alrededor.

[^1]: <https://tools.ietf.org/html/rfc1296>
[^2]: <https://spaf.cerias.purdue.edu/tech-reps/823.pdf>

[^3]: <https://www.caida.org/publications/papers/2003/sapphire/sapphire.html>

[^4]: <https://nvd.nist.gov/vuln/search/statistics>

No se puede confiar en todo, ni siquiera en el software de la propia empresa. Antes pensábamos que las vulnerabilidades de software eran como moscas que podíamos espantar individualmente; ahora parecen más un enjambre de abejas. En promedio, el National Vulnerability Database [^4] reporta más de 15.000 nuevas vulnerabilidades de software por año. Si usted escribe o compra un software, probablemente tendrá vulnerabilidades en algún momento.

- Tampoco se puede confiar plenamente en las personas: cometen errores, quedan insatisfechas y tienen acceso total a los servicios internos. Primero, decenas de miles de ataques exitosos anualmente se basan en phishing o en el robo de credenciales válidas de empleados. Segundo, con la llegada de las aplicaciones en la nube y de los equipos de trabajo móviles, los empleados pueden acceder a recursos legítimamente desde diversas redes. Construir una barrera ya no tiene sentido cuando las personas necesitan cruzarla constantemente solo para realizar su trabajo.

Como puede ver, la seguridad de perímetro ya no es una solución realista para las organizaciones de hoy. Cuando se aplica rigurosamente, impide que las organizaciones usen microservicios y la nube; cuando es laxa, permite la entrada de atacantes. En 2004, el Jericho Forum reconoció la necesidad de un sucesor del perímetro de seguridad. Diez años después, en 2014, Google publicó un estudio de caso sobre la arquitectura de seguridad BeyondCorp (<https://research.google/pubs/pub43231/>). Sin embargo, ninguno de los dos enfoques alcanzó una adopción generalizada.

**La Red Solía Ser Amigable, Mientras Estábamos Entre Nosotros**

El caso de uso original de internet estaba enfocado en la academia, con la intención de compartir información, no de impedir el acceso. A medida que otras organizaciones comenzaron a usar sistemas computacionales en red para casos de uso sensibles al negocio, dependían fuertemente de perímetros físicos y attestations físicas para garantizar que los individuos que accedían a la red estuvieran autorizados a hacerlo. El concepto de amenaza interna confiable aún no existía. A medida que las redes evolucionaron de casos de uso académicos a casos de uso orientados al negocio y el software evolucionó de monolitos a microservicios, la seguridad se convirtió en una barrera para el crecimiento.

![Figura](media/image3.png)

*Figura 1.1: Evolución de las redes, desde los confines del campus universitario hasta la red global de redes.*

Inicialmente, los métodos convencionales de protección contra el acceso físico a las computadoras, con paredes y guardias, fueron emulados mediante firewalls, segmentación de red, espacio de direcciones privadas y ACLs. Esto tenía sentido en aquel entonces, especialmente considerando el número limitado de puntos que necesitaban control.

Con la proliferación de las redes y el aumento de los puntos de acceso para usuarios y socios de negocio, la verificación de identidad física (con paredes y guardias) se virtualizó mediante el intercambio seguro y la gestión de claves, credenciales y tokens, todo lo cual se volvió cada vez más problemático a medida que la tecnología y las necesidades evolucionaron.

## Adoptando la nube pública

La migración de las operaciones convencionales on-premises y de centro de datos hacia la nube pública amplificó los problemas existentes. Con la nueva libertad de crear recursos computacionales en la nube, los equipos de desarrollo y de operaciones dentro de las organizaciones pasaron a colaborar más de cerca, formando nuevos equipos en torno al concepto de DevOps, enfocado en el despliegue y la gestión automatizados de software.

El entorno dinámico y en rápida evolución de la nube pública permitió que los equipos desplegaran con mucha más frecuencia, pasando de un despliegue cada pocos meses a muchos por día. La capacidad de aprovisionar y desaprovisionar recursos bajo demanda posibilitó la creación, a alta velocidad, de conjuntos de servicios especializados, enfocados y desplegables de forma independiente, con un alcance de responsabilidad menor, coloquialmente llamados microservicios. Esto, a su vez, aumentó la necesidad de identificar y acceder a servicios en diferentes clusters de despliegue.

Este entorno altamente dinámico y elástico rompió los conceptos aceptados de seguridad de perímetro, exigiendo una mejor interacción a nivel de servicio, independientemente de la red subyacente. La aplicación convencional de límites usaba IPs y puertos para autenticación, autorización y auditabilidad, lo que, bajo los paradigmas de computación en la nube, ya no se correspondía claramente con las cargas de trabajo (workloads).

Patrones impulsados por la adopción de la nube pública, como los API gateways y los load balancers gestionados para workloads con múltiples servicios, reforzaron la necesidad de identidades independientes de la topología de red y del camino. Proteger la integridad de esas comunicaciones servicio a servicio se volvió cada vez más importante, especialmente para equipos que necesitaban uniformidad entre los workloads.

![Figura](media/image4.png)

*Figura 1.2: A medida que las redes de una organización aumentan en complejidad —con nube, SaaS y trabajadores móviles—, construir y mantener la seguridad de perímetro se vuelve cada vez más insostenible.*

## Houston, tenemos un problema

A medida que las organizaciones adoptan nuevas tecnologías —como containers, microservicios, computación en la nube y funciones serverless—, una tendencia se vuelve clara: hay un número mayor de piezas más pequeñas de software. Esto aumenta tanto el número de vulnerabilidades potenciales que un atacante puede explotar como hace que la gestión de las defensas de perímetro sea cada vez más impracticable.

La presión por hacer más y más rápido significa que cada vez más componentes se despliegan en infraestructuras automatizadas, con frecuencia en detrimento de la seguridad. Sortear procesos manuales —como tickets de reglas de firewall o cambios en security groups— no es inusual. En este nuevo mundo moderno, los controles de acceso orientados a la red se vuelven rápidamente obsoletos y exigen mantenimiento constante, independientemente del entorno de despliegue.

![Figura](media/image5.png)

*Figura 1.3: Los entornos de infraestructura y las demandas operativas asociadas a ellos se vuelven cada vez más complejos con la proliferación de nuevas innovaciones tecnológicas.*

La gestión de esas reglas y excepciones puede automatizarse; sin embargo, necesita ocurrir rápidamente, lo que puede ser desafiante en infraestructuras más grandes. Además, la topología de red —como el Network Address Translation (NAT)— puede volverlo difícil y propenso a fallas. A medida que la infraestructura se vuelve más grande y más dinámica, los sistemas con humanos en el bucle simplemente no escalan. Al fin y al cabo, nadie quiere pagar por un equipo que esté ajustando las reglas de firewall todo el día, sin lograr seguir el ritmo.

La dependencia de detalles específicos de ubicación —como nombres de servidores, nombres de DNS y detalles de interfaces de red— presenta varias deficiencias en un mundo de aplicaciones dinámicamente agendadas y elásticamente escaladas. Aunque los constructos de red se utilizan ampliamente, el modelo es un análogo ineficaz de identidad de software. Avanzando hacia la capa de aplicación, el uso de combinaciones convencionales de nombre de usuario y contraseña, o de otras credenciales fijas, confiere algún grado de identidad, pero se trata más de autorización que de autenticación.

Integrar la seguridad e introducir retroalimentación más temprano en los ciclos de vida de desarrollo de software ofrece a los desarrolladores mayor control operativo sobre los mecanismos mediante los cuales sus workloads pueden ser identificados y pueden intercambiar información. Con este cambio, las decisiones de política de autorización pueden delegarse a los responsables individuales de servicios o productos, aquellos más adecuados para tomar decisiones relevantes para el componente en cuestión.

## Reimaginando el Control de Acceso

La lista cada vez mayor de problemas que enfrentan las organizaciones —antes de la adopción de la nube pública y, de forma aún más dolorosa, como resultado de esa adopción— reforzó la idea de que los perímetros convencionales son insuficientes y de que deben existir mejores soluciones. En última instancia, la desintegración significó que las organizaciones necesitaban descubrir cómo identificar su software y habilitar el control de acceso servicio a servicio.

### Secretos como solución

Los secretos compartidos, como contraseñas y claves de API, ofrecen una alternativa simple para el control de acceso en sistemas distribuidos. Pero esta solución trae muchos problemas. Las contraseñas y las API keys pueden comprometerse fácilmente (intente buscar en GitHub términos como "client_secret" y vea lo que sucede). En organizaciones de gran tamaño, puede ser difícil rotar los secretos en respuesta a un compromiso, ya que cada servicio debe ser informado sobre el cambio de forma coordinada, y dejar un servicio fuera puede causar indisponibilidad.

Herramientas y repositorios de secretos, como un Vault, fueron desarrollados para mitigar las dificultades de la gestión y del ciclo de vida de esos secretos. Y aunque existen muchas otras herramientas que intentan resolver este problema, tienden a ofrecer soluciones aún más limitadas con resultados mediocres. Con todas estas opciones, siempre volvemos al mismo problema: ¿cómo deben los workloads obtener acceso a ese repositorio de secretos? Alguna API key, contraseña u otro secreto seguirá siendo necesario.

Todas estas soluciones terminan con un problema de "tortugas hasta el fondo":

- Habilitar el control de acceso a un recurso —como una base de datos o un servicio— requiere un secreto, como una clave de API o una contraseña.

- Esa clave o contraseña necesita protegerse; por ejemplo, usted podría protegerla con cifrado. Pero entonces aún necesita preocuparse por una clave de descifrado.

- Esa clave de descifrado podría almacenarse en un repositorio de secretos, pero aún necesitaría alguna credencial —como una contraseña o una clave de API— para acceder a él.

- En última instancia, proteger el acceso a un secreto resulta en un nuevo secreto que usted necesita proteger.

Para romper este ciclo, necesitamos encontrar una tortuga del fondo, es decir, algún secreto que proporcione acceso al resto de los secretos que necesitamos para la autenticación y el control de acceso. Una opción es aprovisionar manualmente secretos en los servicios durante el despliegue. Sin embargo, esto no escala bien en ecosistemas altamente dinámicos. A medida que las organizaciones migran a la computación en la nube, con pipelines de despliegue rápidos y recursos escalables automáticamente, se vuelve inviable aprovisionar secretos manualmente a medida que se crean nuevas unidades de cómputo. Y cuando un secreto se ve comprometido, invalidar la credencial antigua puede representar el riesgo de derribar todo el sistema.

Incrustar un secreto en la aplicación para que no necesite ser aprovisionado manualmente tiene implicaciones de seguridad aún peores. Los secretos incrustados en el código fuente tienden a aparecer en repositorios públicos. Aunque el secreto pudiera incrustarse en imágenes de máquina durante el build, esas imágenes aún pueden ser accidentalmente enviadas a un repositorio público de imágenes o extraídas del repositorio interno como segunda etapa de una kill chain.

Queremos una solución que no incluya secretos de larga duración (que pueden comprometerse fácilmente y son difíciles de rotar) y que no exija el aprovisionamiento manual de secretos para los workloads. Para lograr esto —ya sea en hardware o en el proveedor de nube—, debe haber una raíz de confianza (root of trust) sobre la cual construir una solución automatizada centrada en la identidad de software (workload). Esa identidad, entonces, sirve de base para todas las interacciones que exigen autenticación y autorización. Para evitar crear otra tortuga del fondo, el workload necesita ser capaz de obtener esa identidad sin secreto ni ninguna otra credencial.

![Figura](media/image6.png)

*Figura 1.4: No más 'tortugas hasta el fondo', con un sólido 'cimiento' de identidad.*

### Pasos hacia el futuro

Múltiples iniciativas para resolver el problema de identidad de software se han desarrollado desde 2010. El Low Overhead Authentication Service (LOAS) de Google —posteriormente denominado Application Layer Transport Security (ALTS) [^5]— estableció un nuevo formato de identidad y un protocolo de red para recibir la identidad de software del entorno de ejecución y aplicarla a todas las comunicaciones de red. Este modelo se llamó "dial tone security" (seguridad por tono de marcado).

En otro ejemplo, la solución desarrollada internamente por Netflix —con el nombre en clave Metatron [^6]— establece identidad de software instancia a instancia, aprovechando las APIs de nube para atestar la imagen de máquina en ejecución en las instancias y la integración con CI/CD para establecer vínculos criptográficos entre imágenes de máquina e identidad de código. Esta identidad de software toma la forma de certificados X.509 para realizar autenticación mutua en la comunicación de servicio a servicio, incluyendo el acceso al servicio de secretos desarrollado como parte de esa solución, que habilita la gestión de secretos sobre ese cimiento.

Diversos otros esfuerzos en la industria —incluidos los de empresas como Facebook [^7]— comprueban la necesidad de un sistema así y resaltan la dificultad de su implementación.

### La Visión de un Secure Production Identity Framework For Everyone (SPIFFE)

Antes de que pudiera existir una solución generalizada, era necesario establecer principios que se codificaran en un framework. Reflexionando sobre su experiencia con diversas tecnologías en empleos anteriores que facilitaban la vida de los equipos de ingeniería, el ingeniero fundador de Kubernetes, Joe Beda, lanzó, en 2016, un llamado a la acción para crear una solución de identidad para producción: una solución construida específicamente para resolver un problema común, que pudiera ser aprovechada por muchos tipos diferentes de sistemas, superando las soluciones intermedias de hacer PKI de la forma difícil. Ese enorme esfuerzo colaborativo entre empresas para desarrollar un nuevo estándar de identidad de servicios basado en PKI dio origen al SPIFFE.

El artículo de Beda fue presentado en GlueCon en 2016 y expuso un problema difícil con los siguientes parámetros:

- Resolver el Secret Zero, aprovechando la introspección basada en el kernel, para obtener información sobre el llamador sin que este necesite presentar credenciales.

- Usar X.509, ya que la mayoría del software ya es compatible con ese estándar.

- Disociar efectivamente el concepto de identidad de los localizadores de red.

[^5]: <https://cloud.google.com/security/encryption-in-transit/application-layertransport-security/>

[^6]: <https://www.usenix.org/sites/default/files/conference/protectedfiles/enigma_haken_slides.pdf>

[^7]: <https://engineering.fb.com/security/service-encryption/>

Tras la introducción del concepto SPIFFE, se realizó una reunión en el campus de Netflix con especialistas en identidad de servicios para discutir el formato y la viabilidad de la propuesta original. Muchos de los participantes habían implementado, continuado mejorando y resuelto de nuevo el problema de identidad de workloads, lo que evidencia una oportunidad de colaboración comunitaria. Los participantes deseaban alcanzar interoperabilidad entre sí y con otras organizaciones. Esos especialistas percibieron que habían implementado soluciones similares para resolver el mismo problema y que podrían trabajar juntos para definir un estándar común.

Los objetivos iniciales para resolver el problema de identidad de workloads fueron: establecer una especificación abierta y una implementación de producción correspondiente. El framework necesitaba ofrecer interoperabilidad entre diferentes implementaciones y software listo para usar (off-the-shelf), estableciendo, en su núcleo, una raíz de confianza en un entorno no confiable, exorcizando la confianza implícita. Y, finalmente, migrar de una identidad centrada en la red para alcanzar mayor flexibilidad y mejores propiedades de escalabilidad.

![Figura](media/image7.png)

*Figura 1.5: Donde todo comenzó: la reunión de 2016 en Netflix, en la cual especialistas en seguridad comenzaron a esbozar los conceptos del SPIFFE.*
