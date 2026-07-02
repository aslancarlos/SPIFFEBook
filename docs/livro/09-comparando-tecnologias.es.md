# Capítulo 9 — Comparando SPIFFE con Otras Tecnologías de Seguridad

*Los problemas que SPIFFE y SPIRE resuelven no son nuevos — todo sistema distribuido necesita alguna forma de identidad para ser seguro. Sin embargo, las formas existentes de identidad no son adecuadas para identificar servicios internos dentro de una organización. SPIFFE y SPIRE son actualmente la única solución completa para el problema de identidad de servicios.*

|  |  |  |  |
|----|----|----|----|
| **Tecnología** | **Qué ofrece** | **Limitaciones para servicios internos** | **Cómo SPIFFE/SPIRE complementa o supera** |
| Web PKI | Emisión y renovación automáticas vía Domain Validation (DV). | Requiere DNS individual por servicio; cualquier servicio local puede obtener certificado vía token HTTP; inadecuado para servicios internos sin DNS. | SPIRE usa attestation basada en kernel/plataforma — sin dependencia de DNS ni tokens HTTP interceptables. |
| Active Directory + Kerberos | Ticket-based; TGS centralizado; soporte a machine accounts. | Requiere llamada al TGS por cada recurso accedido; acoplamiento fuerte a hostnames; la rotación de claves exige coordinación manual. | Los SVIDs se validan localmente en el trust domain — sin roundtrip por recurso. Rotación automática sin coordinación entre servicios. |
| OAuth 2.0 / OIDC | Delegación de acceso con tokens; soporte a service accounts. | El workload necesita una credencial preexistente (client secret, refresh token) para obtener el token — perpetúa el problema del 'secret zero'. | SPIRE emite SVIDs sin ninguna credencial previa; los SVIDs pueden actuar como tokens OAuth, complementando el ecosistema. |
| Secret Managers (Vault, etc.) | Almacenamiento seguro, auditoría y rotación de secretos. | El workload aún necesita una credencial para autenticarse ante el secret manager — 'credential zero' no resuelto. | SPIFFE resuelve la autenticación ante el secret manager (ej.: Vault TLS Cert Auth), eliminando el credential zero. |
| Service Meshes (Istio, Consul) | Proxy automático, mTLS, autorización y observabilidad. | Identidad frecuentemente acoplada a primitivas específicas (ej.: Kubernetes); sin soporte a servicios off-mesh. | SPIRE provee identidad universal — on-mesh y off-mesh. Los meshes pueden usar SPIRE como identity provider para interoperabilidad. |
| Overlay Networks | Red virtual unificada entre plataformas vía encapsulamiento IP. | No atestan la identidad de los servicios antes de permitir la conexión; dependen de un certificado preexistente. | SPIFFE es complementario: proporciona certificados atestados para nodos de overlay networks. |

## Web PKI

Web PKI funciona muy bien para sitios seguros en internet, pero no es adecuado para identidad de servicios internos: muchos servicios internos no tienen nombres DNS individuales; el proceso de validación de certificados vía Domain Validation (DV) puede ser comprometido por cualquier servicio que logre responder al token HTTP; y cualquier servicio en la red local puede obtener un certificado.

## Active Directory (AD) y Kerberos

Kerberos requiere una llamada al Ticket Granting Service (TGS) por cada recurso accedido — lo que resulta en protocolos más verbosos y reduce la confiabilidad. La rotación de material de clave exige coordinación entre el servicio y el TGS, y el protocolo acopla servicios a hostnames. SPIRE supera estas limitaciones: los SVIDs se validan localmente en el trust domain, sin roundtrip por recurso; la rotación es automática y sin coordinación; y múltiples SVIDs por workload se soportan nativamente.

## OAuth y OpenID Connect (OIDC)

OAuth fue diseñado para personas y delegación de acceso, no para entidades no humanas. Para que un workload obtenga un token OAuth, necesita una credencial preexistente (client secret, contraseña o refresh token) — lo que no resuelve el problema de la 'tortuga del fondo'. SPIRE permite que los SVIDs se usen para autenticarse ante el proveedor OAuth, eliminando la necesidad de gestionar credenciales OAuth directamente. Los SVIDs pueden complementar el ecosistema OAuth, pero no sustituirlo.

## Secret Managers

Los secret managers mejoran significativamente la postura de seguridad de sistemas que dependen de secretos compartidos, pero perpetúan el uso de secretos compartidos. El desafío central — cómo se autentica el workload ante el Secret Manager — no lo resuelve el Secret Manager. SPIFFE resuelve exactamente ese problema: usando SVIDs para autenticarse ante el secret manager (como el Vault TLS Cert Auth), elimina el 'credential zero'.

## Service Meshes

La mayoría de las implementaciones de service mesh incluyen mecanismos de autenticación de servicio nativos de la plataforma — y muchas implementan partes de la especificación SPIFFE (como Istio y Consul). Sin embargo, soluciones como Istio acoplan la identidad a primitivas específicas de Kubernetes, sin soporte a servicios fuera del mesh. SPIRE proporciona un plano de control de identidad universal — tanto dentro como fuera del mesh. Los service meshes son complementarios a SPIFFE/SPIRE, no alternativas.

## Overlay Networks

Las redes overlay simulan una red unificada para servicios en múltiples plataformas, usando conceptos de red estándar, como direcciones IP y tablas de enrutamiento. Las implementaciones más recientes tienen funciones de autenticación, pero generalmente no atestan la identidad de los servicios antes de permitir conexiones — dependiendo de un certificado preexistente. SPIFFE es complementario, proporcionando certificados atestados para nodos de overlay networks.

<table style="width:99%;">
