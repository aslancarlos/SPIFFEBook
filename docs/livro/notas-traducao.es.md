# Notas de Traducción

Esta es una traducción independiente al español latinoamericano de Solving the Bottom Turtle — a SPIFFE Way to Establish Trust in Your Infrastructure via Universal Identity (1.ª edición, 2020), escrito colectivamente por Daniel Feldman, Emily Fox, Evan Gilman, Ian Haken, Frederick Kautz, Umair Khan, Max Lambrecht, Brandon Lum, Agustín Martínez Fayó, Eli Nesterov, Andres Vega y Michael Wardrop. La obra original está licenciada bajo la Creative Commons Attribution 4.0 International (CC BY 4.0), y esta traducción se distribuye bajo los mismos términos. La referencia canónica sigue siendo el texto original en inglés, disponible en thebottomturtle.io.

Estas notas reúnen las decisiones de traducción adoptadas a lo largo del libro. El objetivo es preservar la precisión técnica de un área cuyo vocabulario, en gran parte, se usa en inglés en el día a día, sin sacrificar la fluidez de la lectura. Para la definición de los principales términos, consulte también el Glosario, al final del libro.

## Sobre el título y la metáfora de la tortuga

El título original, Solving the Bottom Turtle, alude a la anécdota "it's turtles all the way down" ("son tortugas hasta el fondo"): el mundo se apoya sobre una tortuga, que se apoya en otra, y así sucesivamente, infinitamente. En seguridad, ocurre algo parecido: cada secreto necesita otro secreto para protegerlo, en una regresión sin fin. La "tortuga del fondo" (bottom turtle) es la base sólida que sostiene a todas las demás, papel que SPIFFE y SPIRE se proponen desempeñar. Mantuvimos la metáfora y el nombre propio Zero, la Tortuga (Zero the Turtle), personaje de la portada que representa esa fundación de confianza.

## Términos mantenidos en inglés

Buena parte del vocabulario de SPIFFE/SPIRE y de la computación nativa en la nube no posee una traducción consagrada en español y circula en inglés entre profesionales del área. Para evitar ambigüedades y preservar la correspondencia con la documentación oficial, los términos a continuación se mantuvieron en el original:

SPIFFE / SPIRE — Nombres propios del estándar (Secure Production Identity Framework for Everyone) y de su implementación de referencia. No se traducen ni se flexionan.

Trust Domain, Trust Bundle, Federation — Componentes nombrados por la especificación SPIFFE; se mantienen tal como aparecen en la documentación.

Workload — Se mantiene en los nombres compuestos de la especificación (Workload API, Workload Attestation). En texto corrido, cuando el sentido es genérico, también aparece como "carga de trabajo".

Node Attestation / Workload Attestation — Procesos de atestación de nodo y de carga de trabajo en SPIRE; se mantienen por ser términos técnicos de la herramienta.

Registration Entries — Entradas de registro mantenidas por el SPIRE Server.

SPIRE Server / SPIRE Agent — Los dos componentes de SPIRE.

Service Mesh, Sidecar, Overlay Network — Patrones de arquitectura ampliamente conocidos por sus nombres en inglés.

Zero Trust — Modelo de seguridad consagrado en inglés.

Blast Radius — El "radio de impacto" de un compromiso; se mantiene como jerga.

Allowlist, Secret Manager, Standalone — Se mantienen por su uso corriente en el área.

Big Rocks / Low Hanging Fruit / Bridged Islands — Metáforas de planificación de adopción; se mantienen con una traducción de apoyo entre paréntesis en la primera aparición ("grandes rocas", "frutos al alcance de la mano", "islas conectadas").

## Siglas

Las siglas técnicas se preservaron en su forma original y, cuando resultó útil, se acompañaron de su expansión en español en la primera aparición: SVID (Documento de Identidad Verificable SPIFFE), JWT (JSON Web Token), TLS / mTLS (Seguridad de la Capa de Transporte / TLS Mutuo), PKI (Infraestructura de Clave Pública), RBAC (Control de Acceso Basado en Roles), ABAC (Control de Acceso Basado en Atributos), OIDC (OpenID Connect), OPA (Open Policy Agent) y CNCF (Cloud Native Computing Foundation).

## Términos traducidos

Los conceptos generales de seguridad, por tener equivalentes estables en español, se tradujeron: authentication → autenticación; authorization → autorización; access control → control de acceso; secret → secreto; trust → confianza; workload (genérico) → carga de trabajo; cryptographic identity → identidad criptográfica; microservices → microservicios. Las definiciones completas están en el Glosario.

## Código, comandos y nombres propios

Los bloques de código, comandos, rutas de archivo, nombres de campos de configuración y URLs se mantuvieron exactamente como en el original. Los nombres de productos y proyectos (Kubernetes, HashiCorp Vault, Envoy, Ghostunnel, Kerberos, Active Directory, OAuth) no se traducen. Los nombres de las empresas en los estudios de caso (Uber, Pinterest, ByteDance, Anthem, Square) permanecen inalterados.

Traducción al español latinoamericano por Aslan Carlos M. Ramos — <aslancarlos@gmail.com>.\
La traducción inicial, el libro y sus actualizaciones pueden consultarse en el repositorio: <https://github.com/aslancarlos/SPIFFEBook>

Esta traducción es un trabajo de la comunidad. Las eventuales correcciones y mejoras son bienvenidas, respetando la licencia CC BY 4.0 de la obra original.

Facilitación del Book Sprint: Barbara Rühling

Editores de texto: Raewyn Whyte y Christine Davis

Diseño del libro HTML: Manuel Vazquez

Ilustraciones y diseño de la portada: Henrik Van Leeuwen

Fuentes: Work Sans creada por Wei Huang; Iosevka por Belleve Invis

## Participantes del Book Sprint

Daniel Feldman es Ingeniero de Software Principal en Hewlett Packard Enterprise

Emily Fox es Copresidenta del Special Interest Group for Security (SIG-Security) de la Cloud Native Computing Foundation (CNCF)

Evan Gilman es ingeniero Staff en VMware

Ian Haken es ingeniero Sénior de Seguridad de Software en Netflix

Frederick Kautz es Head de Infraestructura de Edge en Doc.ai

Umair Khan es gerente Sénior de Marketing de Producto en Hewlett Packard Enterprise

Max Lambrecht es ingeniero de Software Sénior en Hewlett Packard Enterprise

Brandon Lum es ingeniero de Software Sénior en IBM

Agustín Martínez Fayó es ingeniero de software Principal en Hewlett Packard Enterprise

Eli Nesterov es gerente de Ingeniería de Seguridad en ByteDance

Andres Vega es gerente de Línea de productos en VMware

Michael Wardrop es ingeniero Staff en Cohesity

![Figura](media/image2.png)
**Sobre el Libro**

Este libro presenta el estándar SPIFFE para identidad de servicios y SPIRE, la implementación de referencia de SPIFFE. Estos proyectos proporcionan un plano uniforme de control de identidad para infraestructuras modernas y heterogéneas. Ambos son de código abierto y forman parte de la Cloud Native Computing Foundation (CNCF).

A medida que las organizaciones expanden sus arquitecturas de aplicaciones para aprovechar al máximo las nuevas tecnologías de infraestructura, sus modelos de seguridad también necesitan evolucionar. El software pasó de ser un monolito que corría en un único servidor a decenas o cientos de microservicios fuertemente integrados, distribuidos por miles de máquinas virtuales en nubes públicas o en centros de datos privados.

En este nuevo mundo de infraestructura, SPIFFE y SPIRE ayudan a mantener los sistemas seguros.

Este libro busca condensar la experiencia de los mayores especialistas en SPIFFE y SPIRE para ofrecer una comprensión profunda del problema de identidad y de cómo resolverlo. Con estos proyectos, los desarrolladores y operadores pueden construir software usando nuevas tecnologías de infraestructura, al mismo tiempo que permiten que los equipos de seguridad abandonen procesos manuales costosos y lentos.
