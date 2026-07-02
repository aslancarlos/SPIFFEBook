# Capítulo 3 — Conceptos Generales de Identidad

## ¿Qué es una identidad?

Para los seres humanos, la identidad es compleja. Los humanos son individuos únicos que no pueden clonarse ni tener sus mentes reemplazadas por código alternativo, y que pueden portar múltiples identidades sociales a lo largo de sus vidas. Los servicios de software también son complejos.

Un único programa puede escalar a miles de nodos o tener su código modificado muchas veces al día, a medida que un sistema de build envía nuevas actualizaciones. En ese entorno de cambios rápidos, una identidad debe representar el propósito específico y lógico del servicio (por ejemplo, una base de datos de facturación de clientes) y estar asociada a una autoridad establecida o root of trust (por ejemplo, mycompany.example.org o la autoridad emisora para mis workloads de producción).

Tras la emisión de identidades para todos los servicios de una organización, estas pueden usarse para autenticación: comprobar que un servicio es lo que afirma ser. Una vez que los servicios pueden autenticarse mutuamente, pueden usar las identidades para autorización (controlar quién puede acceder a esos servicios) y para confidencialidad (mantener en secreto los datos que intercambian entre sí). Si bien SPIFFE no incluye autenticación, autorización ni confidencialidad en sí mismo, las identidades que emite pueden usarse para todos esos fines.

Designar identidades de servicio para una organización es similar a diseñar cualquier otra parte de la infraestructura de la organización: depende íntimamente de las necesidades de esta. Cuando un servicio escala, cambia de código o de ubicación, puede ser lógico que mantenga la misma identidad.

## Identidad Confiable

Ahora que definimos identidad, ¿cómo la representamos? ¿Cómo sabemos que, cuando un software (o carga de trabajo, workload) reivindica su identidad, esa reivindicación es confiable? Para empezar a explorar estas cuestiones, necesitamos analizar cómo se establece una identidad.

### Identidad para Humanos

*Vamos a explicar estos conceptos con algo que todos compartimos: nuestras identidades en el mundo real.*

**<u>Documentos de identidad</u>**

Si un nombre es la identidad de una persona, la prueba de esa identidad es un documento de identidad. Un pasaporte es un documento que permite a una persona comprobar su identidad; por lo tanto, es un documento de identidad. Así como los pasaportes de distintos países, los diferentes tipos de documentos de identidad de software pueden tener aspectos distintos y no siempre contienen la misma información. Pero, para ser útiles, todos suelen contener al menos alguna información común, como el nombre del usuario.

¿Cuál es la diferencia entre un pasaporte y una servilleta con su nombre garabateado?

La diferencia más significativa es la fuente. Con los pasaportes, confiamos en que la autoridad emisora verificó su identidad y tenemos la capacidad de validar que el pasaporte fue emitido por esa autoridad confiable (validación). En cuanto a la servilleta, no sabemos de dónde vino y no tenemos forma de confirmar si es del restaurante que usted dice que es. Tampoco podemos confiar en que el restaurante haya escrito el nombre correcto en la servilleta ni haya verificado la exactitud de su nombre cuando usted lo comunicó.

**<u>Confiar en una autoridad emisora</u>**

Confiamos en un pasaporte porque implícitamente confiamos en una autoridad que los emite. Confiamos en el proceso mediante el cual emiten esos documentos de identidad: tienen registros y controles para garantizar que la identidad se emita únicamente al individuo correcto. Confiamos en la gobernanza de ese proceso y, por lo tanto, sabemos que los pasaportes emitidos por la autoridad son una representación fiel de la identidad de alguien.

**<u>Verificar el documento de identidad</u>**

Dado esto, ¿cómo podemos diferenciar un pasaporte real de uno falso? Aquí es donde entra la verificación. Las organizaciones necesitan una forma de verificar si el documento de identidad fue emitido por la autoridad en la que confían. Esto se hace típicamente mediante marcas de agua difíciles de replicar, pero fáciles de verificar.

**<u>Autenticar a la persona que presenta el documento</u>**

Los pasaportes contienen diversa información sobre la persona que la identidad representa. En primer lugar, incluyen una foto de la persona, que puede usarse para verificar si quien presenta el pasaporte es la misma persona visible en la foto. También pueden incluir otros atributos físicos de la persona, como estatura, peso y color de ojos. Todos esos atributos pueden usarse para autenticar a una persona que presenta un pasaporte.

<p><strong>En resumen</strong></p>
<p>Los pasaportes son nuestros documentos de identidad, y los usamos para identificarnos mutuamente porque confiamos en la Autoridad Emisora y tenemos una forma de verificar que el documento proviene de esa autoridad. Por último, podemos autenticar a la persona que presenta el pasaporte cruzando el contenido del pasaporte con la persona que lo porta.</p>

**Identidad en el Mundo Digital: Identidades Criptográficas**

Volviendo a la identidad de workloads, ¿cómo se mapean los conceptos anteriores a los sistemas computacionales? En lugar de pasaportes, se usan documentos de identidad digitales. Los certificados X.509, los JSON Web Tokens (JWT) firmados y los tickets Kerberos son ejemplos de documentos de identidad digital. Los documentos de identidad digital pueden verificarse mediante técnicas criptográficas. Entonces, el sistema computacional puede autenticarse, tal como una persona con un pasaporte.

Una de las técnicas más útiles y prevalentes para esto es la Infraestructura de Clave Pública (PKI — Public Key Infrastructure). Una PKI se define como un conjunto de funciones, políticas, hardware, software y procedimientos necesarios para crear, gestionar, distribuir, usar, almacenar y revocar certificados digitales, así como para gestionar la criptografía de clave pública. Con PKI, los documentos de identidad digital pueden validarse localmente, offline, contra un conjunto pequeño y estático de trust bundles raíz.

### Una Visión General de X.509

Cuando el Sector de Normalización de las Telecomunicaciones de la Unión Internacional de Telecomunicaciones (ITU-T) (https://www.itu.int/en/ITU-T/about/) lanzó, en 1988, el estándar X.509 para PKI, era extraordinariamente ambicioso para la época y aún se lo considera así. El estándar originalmente contemplaba la emisión de certificados para humanos, servidores y otros dispositivos, formando un enorme sistema de comunicación globalmente integrado y seguro. Aunque X.509 nunca alcanzó el alcance originalmente pretendido, es la base esperada para prácticamente todos los protocolos de comunicación segura.

**<u>Cómo funciona X.509 con una única autoridad</u>**

El siguiente flujo ilustra el proceso de solicitud y uso de un certificado:

1.  La computadora de Bob necesita un certificado. Genera una clave privada aleatoria y también una solicitud de firma de certificado (CSR — Certificate Signing Request), que incluye información básica sobre su computadora, como el nombre de la computadora (llamémosla bobsbox). Un CSR es un poco como una solicitud de pasaporte.

2.  Bob envía su CSR a una Autoridad Certificadora (CA). La CA valida que Bob es realmente Bob. La forma exacta en que ocurre esa validación puede variar: puede implicar a un humano verificando los papeles de Bob o una verificación automática.

3.  La CA entonces crea un certificado, codificando la información presentada en el CSR y agregando una firma digital, que da fe de que la CA verificó que la información contenida es verdadera y correcta. Envía el certificado de vuelta a Bob.

4.  Cuando Bob quiere establecer comunicaciones seguras con Alice, su computadora puede presentar su certificado y demostrar criptográficamente que posee la clave privada de Bob, sin jamás compartir el contenido de esa clave privada con nadie.

5.  La computadora de Alice puede verificar si el certificado de Bob es realmente el de Bob, comprobando si la Autoridad Certificadora lo firmó. Ella confía en que la Autoridad Certificadora verificó adecuadamente la identidad de Bob antes de firmar el certificado.

![Figura](media/image12.png)

*Figura 3.1: Ilustración de Bob solicitando un certificado a la Autoridad Certificadora y usándolo para probar su identidad a Alice.*

![Figura](media/image13.png)

*Figura 3.2: La PKI 'en pocas palabras'.*

**<u>X.509 con autoridades certificadoras intermedias</u>**

![Figura](media/image14.png)

*Figura 3.3: Ilustración de autoridades certificadoras intermedias.*

En muchos casos, la CA que firmó un determinado certificado no es ampliamente conocida. En cambio, la CA posee su propia clave y certificado, que están firmados por otra CA. Al firmar ese certificado de CA, la CA padre certifica que la CA de orden inferior está autorizada a emitir identidades digitales. Esa autorización de CA de orden inferior por parte de CA de orden superior se conoce como delegación.

La delegación puede ocurrir repetidamente, con CA de orden inferior delegando aún más su poder, formando un árbol arbitrariamente alto de autoridades certificadoras. La CA de orden más alto se conoce como CA raíz y debe poseer un certificado ampliamente reconocido. Todas las demás CA de la cadena se conocen como CA intermedias. El beneficio de este enfoque es que menos claves necesitan ser ampliamente conocidas, lo que permite que la lista cambie con menos frecuencia.

<p><strong>⚠ Vulnerabilidad importante de X.509</strong></p>
<p>Cualquier CA puede firmar cualquier certificado, sin restricciones. Si un atacante decide crear su propia CA intermedia y consigue la aprobación de cualquier CA intermedia existente, puede efectivamente emitir cualquier identidad que quiera. Es vital que cada CA ampliamente conocida sea completamente confiable, y que cada CA intermedia a la que deleguen también sea completamente confiable.</p>

## Ciclo de Vida del Certificado y de la Identidad

Existen varios recursos adicionales en la PKI que hacen que la gestión y la autenticación de identidades digitales sean más fáciles y seguras: delegación de autoridad, revocación de identidad y tiempos de vida limitados para los documentos de identidad, entre otros.

### Emisión de identidad

Siempre hay un momento en que una nueva identidad debe emitirse. Los humanos nacen, se escriben nuevos servicios de software y, en cada uno de esos casos, necesitamos emitir una identidad donde no había ninguna antes.

Primero, un servicio necesita solicitar una nueva identidad. Para un humano, esto puede ser un formulario en papel. En el contexto del software, se trata de un documento X.509 llamado Certificate Signing Request (CSR), creado con la respectiva clave privada. El CSR es similar a un certificado, pero como aún no ha sido firmado por ninguna Autoridad Certificadora, nadie lo reconocerá como válido. El servicio entonces envía el CSR de forma segura a la Autoridad Certificadora.

A continuación, la Autoridad Certificadora verifica cada detalle del CSR en relación con el servicio para el cual se solicitó el certificado. Originalmente, este proceso era manual: los humanos verificaban la documentación y tomaban decisiones individualmente. Hoy, las verificaciones y el proceso de firma suelen estar totalmente automatizados; quien haya usado la popular Autoridad Certificadora Let's Encrypt conoce bien este proceso.

Una vez satisfecha, la Autoridad Certificadora adjunta su firma digital al CSR, transformándolo en un certificado completo y enviándolo de vuelta al servicio. Junto con la clave privada generada anteriormente, el servicio puede identificarse de forma segura en todo el mundo.

### Revocación de certificado

¿Qué sucede si un servicio se ve comprometido? ¿Y si la laptop de Bob es hackeada, o Bob deja la empresa y ya no debería tener acceso?

Este proceso de revocación de certificado se llama deshacer la confianza. La Autoridad Certificadora mantiene un archivo llamado Lista de Revocación de Certificados (CRL — Certificate Revocation List) con los ID únicos de los certificados revocados y distribuye una copia firmada del archivo a quien lo solicite.

La revocación es complicada por varios motivos. Primero, la CRL necesita alojarse y servirse desde un endpoint en algún lugar, lo que introduce desafíos para garantizar que el endpoint esté activo y accesible. Cuando no lo está… ¿la PKI deja de funcionar? En la práctica, la mayoría de los softwares fallan de forma abierta, continuando con la confianza en los certificados cuando las CRL no están disponibles, lo que las vuelve efectivamente inútiles.

En segundo lugar, las CRL pueden volverse grandes y difíciles de gestionar. Un certificado revocado debe permanecer en la CRL hasta que expire, y los certificados suelen tener larga duración (del orden de años). Esto puede provocar problemas de rendimiento en el servicio, en la descarga y el procesamiento de las listas en sí. Se han desarrollado diversas tecnologías para hacer que la revocación de certificados sea más simple y confiable, como el Online Certificate Status Protocol (OCSP). La variedad de enfoques hace que la revocación de certificados sea un desafío continuo.

### Expiración de certificado

Todo certificado tiene una fecha de expiración incorporada. Las fechas de expiración son una parte vital de la seguridad de X.509 por varios motivos: gestionar la obsolescencia, limitar la posibilidad de cambio en la identidad indicada por el certificado, limitar el tamaño de las CRL y reducir la posibilidad de robo de la clave.

Los certificados existen desde hace mucho tiempo. Cuando se desarrollaron por primera vez, muchas CA usaban el algoritmo de hash MD2, de 1989, que rápidamente se consideró inseguro. Si esos certificados aún fueran válidos, los atacantes podrían falsificarlos.

Otro aspecto importante de un tiempo de vida limitado es que la CA tiene una única oportunidad de validar la identidad del solicitante, pero no hay garantía de que esa información permanezca correcta a lo largo del tiempo. Por ejemplo, los nombres de dominio frecuentemente cambian de propietario y son una de las informaciones más críticas que suelen constar en un certificado.

Si las listas de revocación de certificados están en uso, cada certificado aún válido tiene el potencial de ser revocado. Si los certificados duraran para siempre, la lista de revocación podría crecer indefinidamente. Para mantener la CRL pequeña, los certificados necesitan expirar. Por último, cuanto más largo es el tiempo de vida de un certificado, mayor es el riesgo de que la clave privada —ya sea la de él o la de cualquier certificado que lo lleve hasta la raíz— sea robada.

### Renovación frecuente de certificados

Un punto intermedio para resolver los desafíos impuestos por la revocación es confiar más en la expiración. Si el tiempo de vida del certificado es muy corto (quizás solo algunas horas), la CA puede repetir con frecuencia cualquier verificación que originalmente realizó. Si los certificados se renuevan con suficiente frecuencia, las CRL podrían ni siquiera ser necesarias, ya que puede ser más rápido simplemente esperar la expiración del certificado.

|  |  |
|----|----|
| **⏱ Ciclo de vida más corto** | **🗓 Ciclo de vida más largo** |
| Si un documento es robado, su validez es más corta | Menor carga sobre las Autoridades Certificadoras (humanas y automatizadas) |
| CRL más pequeñas — y quizás innecesarias | Menor carga sobre la red |
| Menos documentos de identidad en circulación al mismo tiempo (más fácil de rastrear) | Mayor resiliencia en caso de que un nodo no logre renovar su certificado por falta de conectividad |

### Otro tipo de identidad criptográfica: JSON Web Tokens (JWT)

Otro documento de identidad de clave pública, los JSON Web Tokens (RFC7519), también se comportan como un sistema similar a la PKI. En lugar de certificados, usa un token JSON y tiene una estructura llamada JSON Web Key Set, que actúa como un CA Bundle para autenticar los tokens JSON. Existen diferencias importantes entre certificados y JWT que están más allá del alcance de este libro, pero, al igual que los certificados X.509, la autenticidad de un JWT puede verificarse mediante PKI.

### La confiabilidad de las identidades externas

Cualquiera que sea el tipo de identidad utilizado, alguna autoridad confiable necesita emitirla. En muchos casos, no todos confían en las mismas autoridades ni en el proceso mediante el cual fueron emitidas. La licencia de conducir de Alice, del Estado de Nueva York, es una identificación válida en Nueva York, pero no es válida en Londres, pues las autoridades londinenses no confían en el gobierno del Estado de Nueva York. Sin embargo, el pasaporte estadounidense de Bob es válido en Londres, porque las autoridades británicas confían en las autoridades del gobierno estadounidense, y las autoridades londinenses confían en las autoridades británicas.

La situación es idéntica en el ámbito de los Documentos de Identidad Digital. Alice y Bob pueden tener certificados firmados por CA completamente independientes, siempre que ambos confíen en esas CA, y así pueden autenticarse mutuamente. Esto no significa que Alice necesite confiar en Bob, sino solo que puede identificarlo de forma segura.

## Cómo puede usarse la identidad de software

Una vez que un software posee un documento de identidad digital, ese documento puede utilizarse para diversos fines. Ya analizamos el uso de documentos de identidad para autenticación. También pueden usarse para TLS mutuo, autorización, observabilidad y medición.

|  |  |
|----|----|
| **Uso** | **Descripción** |
| 🔐 Autenticación | Probar que un servicio es quien afirma ser, usando X.509 o JWT en protocolos de autenticación servicio a servicio. |
| 🔒 Confidencialidad e Integridad | Vía TLS: impide que los atacantes vean o alteren mensajes en tránsito. El TLS mutuo autentica ambos lados de la conexión. |
| ✅ Autorización | Tras autenticar una identidad, esta se usa para controlar qué servicios pueden hacer solicitudes. Ocurre siempre después de la autenticación. |
| 👁 Observabilidad | Las identidades únicas por servicio permiten rastrear comunicaciones misteriosas o no documentadas y crear pistas de auditoría. |
| 📊 Medición (Metering) | En arquitecturas de microservicios, las identidades únicas permiten gestionar cuotas de solicitudes por segundo o denegar el acceso por completo. |

### Autenticación

El uso más común de un documento de identidad es como base para la autenticación. Para las identidades de software, existen varios protocolos de autenticación que usan certificados X.509 o JWT para probar la identidad de un servicio a otro.

### Confidencialidad e integridad

Confidencialidad significa que los atacantes no pueden ver el contenido de un mensaje, mientras que integridad significa que no pueden alterarlo en tránsito. El Transport Layer Security (TLS) es un protocolo ampliamente utilizado para establecer conexiones seguras que proporciona autenticación, confidencialidad e integridad de los mensajes sobre una conexión de red no confiable, usando certificados X.509.

Una característica del TLS es que cualquiera de las partes de la conexión puede autenticarse mediante certificados. Como ejemplo: cuando usted se conecta al sitio de su banco, su navegador autentica al banco usando un certificado X.509 presentado por este, pero su navegador no presenta un certificado al banco (usted inicia sesión con nombre de usuario y contraseña, no con un certificado).

Cuando dos softwares se comunican, es común que ambos lados de la conexión tengan certificados X.509 y se autentiquen mutuamente. Esto se llama TLS con autenticación mutua (mutual TLS).

### Autorización

Una vez autenticada, una identidad digital puede usarse para autorizar el acceso a servicios. Típicamente, cada servicio tendría una allowlist de otros servicios con permiso para hacerle solicitudes. La autorización solo puede ocurrir después de la autenticación.

### Observabilidad

La identidad también puede ser útil para aumentar la observabilidad en la infraestructura de su organización. En organizaciones grandes, es sorprendentemente común que servicios antiguos o descontinuados se comuniquen de maneras misteriosas y no documentadas. Las identidades únicas para cada servicio pueden resolver este problema junto con herramientas de observabilidad. Para fines de logging, una identidad irrefutable del solicitante puede ser útil en caso de que algo salga mal posteriormente.

### Medición (Metering)

En arquitecturas de microservicios, una necesidad común es limitar las solicitudes para que un microservicio rápido no sobrecargue a otro lento. Si cada microservicio tiene una identidad única, esa identidad puede usarse para gestionar una cuota de solicitudes por segundo, a fin de resolver este problema, o para denegar el acceso por completo.

## Resumen del Capítulo

<p><strong>Conceptos clave de este capítulo</strong></p>
<p>Tanto los humanos como los softwares tienen identidades, y ambos pueden usar documentos de identidad para probarlas. Para los humanos, los pasaportes son una forma típica de documento de identidad. Para el software, la forma más común de documento de identidad digital es el certificado X.509. Los certificados son emitidos por Autoridades Certificadoras, que necesitan validar adecuadamente las entidades para las cuales crean certificados y gestionar el ciclo de vida de estos. Tras la emisión del certificado, quien lo usa necesita confiar en la autoridad certificadora que lo emitió. Una vez disponibles los documentos de identidad digital confiables, tienen muchos usos diferentes: crear una conexión TLS con autenticación mutua (que incluye autenticación, confidencialidad e integridad), autorización, observabilidad y medición de tráfico. Con autenticación, confidencialidad, integridad y autorización, las conexiones entre servicios son seguras.</p>
