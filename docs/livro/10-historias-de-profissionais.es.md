# Capítulo 10 — Historias de Profesionales

<p><em>Historias reales de organizaciones que adoptaron SPIFFE y SPIRE en producción.</em></p>
<h2 id="section-1"></h2>

Este capítulo incluye cinco historias de profesionales, ingenieros de empresas reales que implementaron SPIFFE y SPIRE.

## Uber: Protegiendo Infraestructura de Próxima Generación y Heredada con Identidad Criptográfica

Ryan Turner, Software Engineer 2, Uber

En la última década, Uber se convirtió en el principal ejemplo de crecimiento explosivo. A medida que el número de servicios de software y la escala geográfica en que operamos crecieron, la complejidad y el riesgo también aumentaron. Para atender las necesidades crecientes, comenzamos a construir nuestra plataforma de infraestructura de próxima generación. Simultáneamente, hace algunos años, vimos cierta tracción inicial en los proyectos de código abierto SPIFFE y SPIRE.

Inmediatamente vimos el valor que SPIFFE podía aportar al permitirnos fortalecer la postura de seguridad de nuestra infraestructura de próxima generación. Implementamos SPIRE en Uber y ahora la estamos usando para establecer confianza en varios entornos de carga de trabajo (workload) usando identidades criptográficamente verificables. Comenzamos con algunos servicios de aplicación e internos, como un motor de flujo de trabajo que enruta múltiples workloads dinámicos para completar tareas específicas, accediendo a datos en toda la plataforma. SPIRE provee identidades SPIFFE para nuestros workloads a lo largo de todo nuestro ciclo de aplicación. SPIFFE se usa para autenticar servicios y nos ayuda a evitar configuraciones incorrectas que pueden resultar en problemas en producción.

## Adaptando SPIRE a la Pila Heredada

SPIRE ahora es un componente clave de la infraestructura de próxima generación de Uber, pero también estamos usando un enfoque de sidecar para adaptar la autenticación a la infraestructura heredada. Aunque SPIFFE y SPIRE son conocidas por funcionar en arquitecturas cloud native modernas, podemos adaptar los proyectos a nuestra pila heredada propietaria rápidamente. SPIRE puede proveer un puente crítico de confianza dentro de la infraestructura de próxima generación y heredada de Uber e impactar positivamente la seguridad interna y la eficiencia del desarrollador.

Durante nuestro recorrido, la comunidad SPIFFE fue muy solidaria al ayudarnos a encontrar soluciones. Como resultado, nuestros ingenieros han contribuido activamente con código a los proyectos también.

## Los Equipos de Seguridad, Desarrollo y Auditoría se Están Beneficiando de SPIFFE

SPIFFE le da a nuestro equipo de seguridad más confianza en la infraestructura de backend y menos dependencia de controles de seguridad basados en red. A medida que manejamos datos financieros y operamos a través de límites geográficos, necesitamos controlar el acceso a datos financieros y de clientes. Con SPIRE, podemos proveer una identidad fuertemente atestada para el control de acceso. Nos ayuda a cumplir esos requisitos y reduce la carga de los equipos de auditoría en el proceso.

Nuestros equipos de desarrollo en Uber usan bibliotecas de cliente consistentes para crear políticas de AuthZ usando identidades basadas en SPIFFE. Los proyectos permitieron que los equipos de desarrollo aprovecharan primitivas de identidad de workload, como X.509 y JWT, sin necesitar una comprensión profunda de temas complejos, como inicialización de confianza, introducción segura, aprovisionamiento de credenciales o rotación.

## Pinterest: Superando la Crisis de Identidad con SPIFFE

Jeremy Krach, Senior Security Engineer, Pinterest

En 2015, Pinterest estaba atravesando una crisis de identidad. La infraestructura de la empresa estaba creciendo en direcciones diversas y divergentes. Cada nuevo sistema resolvía la autenticación —el problema de identidad— a su manera única. Los desarrolladores gastaban horas cada mes en reuniones y revisiones de seguridad para diseñar, modelar amenazas e implementar sus soluciones de identidad personalizadas o integrar su nuevo servicio a modelos de identidad dispares de sus dependencias. Quedó claro que el equipo de seguridad necesitaba construir una infraestructura común para proveer identidad de forma genérica que pudiera usarse en nuestros servicios heterogéneos.

El borrador inicial de este sistema asignó identidad a las máquinas por medio de certificados X.509 basados en nombres de host. Se usaba mucho para gestión de secretos, pero una adopción más amplia todavía no había ocurrido. A medida que continuamos escalando, particularmente con sistemas multi-tenant como Kubernetes, necesitábamos identidades más refinadas, no ligadas a hosts específicos en nuestra infraestructura, sino a la identidad del propio servicio.

Entra SPIFFE.

## Simplificando Complejidades con SPIFFE

SPIFFE ahora provee identidad uniforme en la mayor parte de nuestra infraestructura. Inicialmente, comenzamos con Kubernetes, pues la necesidad era más clara en ese entorno multi-tenant. Después, movimos el resto de la infraestructura a SPIFFE como su identidad principal. Como resultado, casi todo servicio en Pinterest tiene un nombre estandarizado que podemos usar, y no hay convenciones oscuras ni esquemas desconectados. Nos ayudó a unificar y estandarizar nuestras convenciones de identidad, que se alinearon con las de otros proyectos internos para identificar atributos de servicio, como la propiedad del servicio.

Aprovechamos SPIFFE como la identidad en las ACL para gestión de secretos, comunicación mTLS de servicio a servicio e incluso políticas de autorización genéricas. Knox, servicio de gestión de secretos de código abierto de Pinterest, usa certificados de identidad SPIFFE X.509 como un método de autenticación soportado.

## Dev, Sec y Ops están en armonía nuevamente

SPIFFE facilita que el equipo de seguridad escriba políticas de autorización. La velocidad de los desarrolladores es significativamente mayor, pues nuestros ingenieros no necesitan preocuparse por esquemas personalizados o integraciones dispares de autenticación. Como ahora tenemos una forma estándar de interpretar identidad en toda nuestra infraestructura, es mucho más fácil para los equipos de facturación y propiedad determinar quién es el propietario de un servicio. Tener un fuerte sentido de identidad también es conveniente para la consistencia del logging y del rastreo. Estamos entusiasmados con el futuro del proyecto SPIFFE y agradecidos por su capacidad de ayudarnos a resolver nuestra crisis de identidad.

## ByteDance: Proveyendo Autenticación de Marcación para Servicios a Escala Web

Eli Nesterov, Security Engineering Manager, ByteDance

ByteDance, la empresa detrás de TikTok, construyó e implementó servicios de internet a gran escala en todo el mundo que sirven a millones de usuarios. Su infraestructura que da soporte a esos servicios es una mezcla de data centers privados y proveedores de nube pública. Sus aplicaciones se ejecutan en múltiples clústeres Kubernetes y nodos dedicados en plataformas en forma de miles de microservicios.

A medida que crecimos en escala y tamaño, teníamos múltiples mecanismos de autenticación en nuestras plataformas usando de todo, desde PKI, tokens JWT, Kerberos, OAuth y estructuras personalizadas. Agregue innumerables lenguajes de programación a esos mecanismos de autenticación, y la complejidad operativa y el riesgo aumentaron aún más. Operativamente se volvió complejo para nuestro equipo de seguridad y operaciones gestionar esos esquemas de autenticación. En el caso de una vulnerabilidad conocida en un framework de autenticación, no podíamos movernos rápidamente, pues cada framework tenía que tratarse por separado. En algunos casos, tenían dependencias a nivel de código, lo que lo hacía aún más difícil de cambiar. La auditoría y el cumplimiento a través de límites geográficos eran desafiantes, pues cada enfoque de autenticación específico de plataforma tenía que revisarse y gobernarse por separado.

Un cambio hacia una arquitectura basada en zero trust en general, y un esfuerzo por mejorar nuestra productividad del desarrollador, nos obligó a construir un plano de gestión de identidad unificado para nuestros servicios que escalara a nuestras necesidades crecientes.

## Construyendo PKI a Escala Web con SPIRE

Es difícil construir un sistema de identidad que funcione a través de diferentes islas de infraestructura o plataformas como la nuestra. Podríamos haber creado el nuestro propio, pero habría requerido una cantidad significativa de esfuerzo. Seguimos adelante con SPIRE, pues proporcionó la escala y flexibilidad en el soporte de una amplia variedad de plataformas que necesitábamos y a escala web. Como ofrece identidad criptográfica basada en certificados X.509 estándar, nos ayuda a habilitar fácilmente mTLS, que por defecto cumple muchos de los requisitos de cumplimiento. La extensibilidad y ser de código abierto fueron otro plus, pues podíamos integrarlo fácilmente con nuestras pilas de plano de control y datos existentes.

## Autenticación Transparente Simplificó las Operaciones

Con SPIRE podemos implementar una autenticación consistente de "marcación" en todas nuestras plataformas. La carga de la autenticación y la seguridad ahora está encapsulada de los desarrolladores para que puedan enfocarse en la lógica de negocio o de aplicación. Esto mejoró nuestra velocidad general de implementación. También tenemos menos probabilidad de obtener "errores de producción" debido a problemas de configuración, como usar credenciales de desarrollo en producción. La autenticación estandarizada con SPIRE también simplificó el cumplimiento y la auditoría, ya que tenemos mTLS a través de trust domains y plataformas. SPIRE también nos permitió movernos a un modelo más semi-descentralizado en términos de distribución de identidad, donde el sistema de identidad es local a, digamos, un data center. Esto mejora nuestra disponibilidad general y nos posiciona bien para la recuperación.

Estamos prácticamente "a prueba de futuro" con SPIRE, pues puede escalar y adaptarse para atender nuestras necesidades crecientes de negocio.

## Anthem: Protegiendo Aplicaciones Healthcare Cloud Native con SPIFFE

Bobby Samuel, VP AI Engineering, Anthem

Los costos crecientes de healthcare en la industria están obligando a organizaciones como Anthem a innovar rápidamente y repensar cómo interactuamos con proveedores, grupos de empleadores e individuos. Como parte de esta iniciativa, estamos desarrollando una serie de aplicaciones que nos ayudarán a reducir costos abriendo de forma segura el acceso a datos de healthcare. Comenzamos a construir la infraestructura de próxima generación de soporte basada en tecnologías cloud native como Kubernetes. Esta nueva infraestructura impulsará innovación rápida y comprometerá a un ecosistema más amplio de organizaciones y desarrolladores. Un ejemplo de esto sería nuestra plataforma HealthOS, que permitirá que terceros construyan capacidades para entregar en interfaces front-end, aprovechando un océano de datos de salud desidentificados.

Pero en casi toda gran empresa, especialmente organizaciones de healthcare, alguien está intentando obtener sus datos con intención maliciosa. La Información de Healthcare Protegida se vende por mucho más que la información financiera; así, actores maliciosos como los hackers encuentran los sistemas de healthcare altamente lucrativos. Con la adopción de arquitecturas cloud native, el riesgo y la complejidad aumentan aún más. El riesgo de una brecha es todavía mayor, pues el radio de amenaza aumenta significativamente mientras las revisiones de seguridad manuales y los procesos se vuelven inhibidores a escala de nube.

## Construyendo una Base para Arquitectura Zero Trust

No podíamos confiar en herramientas de seguridad basadas en parámetros tradicionales y procesos para proteger nuestras aplicaciones e infraestructura de próxima generación. Zero trust, un enfoque de seguridad automatizado y refinado, tenía mucho sentido para nosotros, especialmente a futuro, pues planeamos operar a través de límites organizacionales y proveedores de nube. La identidad y la autenticación tanto para usuarios como para servicios están entre los principios centrales del modelo de seguridad zero trust. Zero trust nos permite confiar menos en controles basados en red que en la autenticación de cada sistema o workload. SPIFFE y SPIRE habilitaron una capa de autenticación fundamental para nuestra arquitectura de seguridad zero trust. Permiten que cada workload pruebe criptográficamente "quién es" antes de comenzar a comunicarse.

## Un Alejamiento de la Gestión de Secretos

Típicamente cuando uno piensa en autenticación, piensa en nombres de usuario, contraseñas y bearer tokens. Lamentablemente, esos tipos de credenciales se estaban convirtiendo en un riesgo y una fuente de complejidad en Anthem. Tienden a ser de larga vida, y la gestión o rotación de estas era complicada. Queríamos alejarnos de ese tipo de prácticas de gestión de secretos en general. En lugar de preguntarle a un servicio "qué tienes", queremos preguntar "quién eres". En resumen, queríamos movernos hacia identidades criptográficas como SPIFFE. Podemos ver beneficios adicionales del uso de una identidad fuertemente atestada a futuro, como establecer mTLS entre workloads y elevar la identidad hasta las aplicaciones.

## Construyendo Seguridad como Parte de la Infraestructura con SPIFFE

La seguridad frecuentemente se considera un inhibidor para la implementación por parte de los equipos de desarrollo. Los equipos DevOps quieren implementar nuevos recursos innovadores más rápidamente. Sin embargo, tienen que pasar por tickets manuales, procesos, integraciones y revisiones relacionadas con los controles de seguridad. En Anthem, redoblamos nuestra estrategia eliminando obstáculos para nuestros equipos de desarrollo al hacer de la seguridad una función de la infraestructura. Con la adopción de tecnologías como SPIFFE, podemos abstraer la complejidad de los controles de seguridad de los equipos de desarrollo y proveer reglas consistentes en varias plataformas. SPIFFE, junto con otras tecnologías basadas en zero trust, nos ayudará a reducir nuestro tiempo de aprovisionamiento de sistema de tres meses a menos de dos semanas en la mayoría de los escenarios. La seguridad se está convirtiendo en un facilitador en Anthem con SPIFFE liderando la carga.

## Square: Extendiendo la Confianza hacia la Nube

Michael Weissbacher y Mat Byczkowski, Senior Security Engineers, Square

Square provee una amplia variedad de servicios financieros. Durante su vida, la empresa hizo crecer nuevas unidades de negocio desde dentro de la empresa, como Capital y Cash, pero también adquirió empresas como Weebly y Stitch Labs. Diferentes unidades de negocio usan diferentes tecnologías y pueden operar desde diferentes data centers y nubes mientras aún necesitan comunicarse sin problemas.

Nuestro sistema de identidad de servicio desarrollado internamente necesitaba escalar más allá de la arquitectura interna que Square desarrolló para sus data centers. Queríamos expandir el sistema hacia la nube y queríamos proveer un sistema igualmente seguro que también nos sirviera bien por los próximos años. Idealmente buscábamos una herramienta basada en un estándar abierto que también se integrara perfectamente con el proxy Envoy. Tanto SPIFFE como SPIRE apoyaban nuestros objetivos de crecimiento y plataformas independientes trabajando con múltiples nubes y herramientas de implementación.

## Un Estándar Abierto que Funciona con Proyectos de Código Abierto Populares

Como SPIFFE estaba basado en estándares abiertos existentes como los Certificados X.509, proveyó un camino de actualización claro respecto a cómo hacíamos identidad de servicio. Envoy es el bloque de construcción fundamental de cómo las apps se comunican en Square. Como SPIRE soporta la API de Descubrimiento de Secretos de Envoy, obtener X509-SVIDs fue fácil. Envoy tiene controles de acceso integrados que pueden usar identidades SPIFFE para decidir cuáles apps están permitidas a comunicarse.

Implementamos la arquitectura SPIRE en paralelo con el sistema de identidad de servicio existente, luego hicimos cambios en varias herramientas internas y frameworks para soportar ambos sistemas. Enseguida, integramos SPIRE con el sistema de implementación para registrar todos los servicios en SPIRE. Esto significaba que podíamos probar la carga de SPIRE con rotación frecuente de SVID. Finalmente, usamos feature flags para lentamente ir habilitando servicios para que comenzaran a usar SVIDs en sus llamadas servicio a servicio.

## Conectividad Segura y sin Fricción a Través de Nube y Data Centers

SPIFFE y SPIRE están habilitando a nuestro equipo de Infraestructura de Seguridad a proveer un puente crítico para conectar de forma segura diferentes plataformas y tecnologías. Todavía estamos en la etapa inicial de migración hacia SPIRE, pero los cambios que pusimos en marcha nos permitieron conectar sin problemas nuestra infraestructura AWS EKS de producción con servicios implementados en los data centers de Square. Ahora estamos trabajando en una federación automatizada entre nuestros trust domains, pues antes solo federábamos manualmente. Usamos identidad SPIFFE como un estándar, incluso para el trabajo de identidad personalizado que hacemos en la empresa.

También estamos realmente felices de involucrarnos con la comunidad SPIFFE, todos han sido amigables y serviciales durante nuestro recorrido. La comunidad proveyó un beneficio adicional de un buen lugar para discutir ideas de diseño de sistema para sistemas zero trust en general.
