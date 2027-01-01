# CVEs Monorepo: vulnerabilities explained with runnable code

Each folder in this repo is a small, runnable example of a real security
vulnerability. Every example shows the bug happening on the affected version,
then shows it gone on the patched version. The goal is simple: read the plain
words explanation, run the code, and see the bug with your own eyes.

## Educational use only

Every vulnerability in this repo is already patched and publicly documented by
the vendor. These examples exist for learning and defense: understanding how a
bug worked so you can spot the same pattern in your own code and configuration.
Run them only on your own machine. Do not point these techniques at systems you
do not own.

## Index, sorted by severity

42 examples: 26 Critical, 12 High, 3 Medium, 1 Low.

| CVE | Severity | What went wrong, in plain words | Affected | Fixed | Example |
| --- | --- | --- | --- | --- | --- |
| CVE-2026-131524 | Critical (10.0) | Cisco ASA and FTD VPN web server had a heap buffer overflow reachable before login, so a stranger could run code on the firewall | ASA and FTD releases below the first fixed release | Cisco first fixed releases (see module) | [cisco/CVE-2026-131524-asa-ftd-vpn-rce](cisco/CVE-2026-131524-asa-ftd-vpn-rce) |
| CVE-2026-120017 | Critical (10.0) | SAP NetWeaver SAML sign-on did not properly verify assertion signatures, so a forged SAML response could log the attacker in as any user | SAP_BASIS 702, 731, 740, 750 to 758, 816, 920 to 922 with SAML 2.0 sign-on | SAP Security Note 3849308 | [sap/CVE-2026-120017-netweaver-saml-bypass](sap/CVE-2026-120017-netweaver-saml-bypass) |
| CVE-2026-19295 | Critical (9.9) | Langflow saved a flow template type field as text, then resolved it through an eval() path, so a signed-in user ran operating system commands as the server even with custom components switched off; exploitation recorded by VulnCheck canaries on 29 December 2026 | Langflow OSS 1.0.0 to 1.11.1 | 1.11.2 (go to a current supported release) | [langflow/CVE-2026-19295-type-field-eval](langflow/CVE-2026-19295-type-field-eval) |
| CVE-2026-138442 | Critical (9.3 ServiceNow, 10.0 NVD) | ServiceNow AI Platform script sandbox used outside input to select which class or code ran, so a stranger with no account could escape the sandbox and execute code on the instance; exploited before the fix, CISA KEV since 22 December 2026 | Yokohama, Zurich, Australia, Brazil builds below fixed builds in KB3241765 | Fixed builds per family in KB3241765 (see module) | [servicenow/CVE-2026-138442-unsafe-reflection-sandbox](servicenow/CVE-2026-138442-unsafe-reflection-sandbox) |
| CVE-2026-41940 | Critical (9.8) | cPanel wrote the username into a session file without cleaning newlines, so injected fields like hasroot=1 turned a stranger into a logged in admin | cPanel and WHM after 11.40 below fixed builds, DNSOnly, WP Squared | Fixed builds per branch, for example 11.136.0.5 | [cpanel/CVE-2026-41940-auth-bypass](cpanel/CVE-2026-41940-auth-bypass) |
| CVE-2026-134176 | Critical (9.8) | Apache Roller installer took its page title from the request and looked it up as a message key, and Struts evaluated part of an unknown key as an OGNL expression, so a stranger could run server commands with one request | Apache Roller 6.1.6 through 6.1.7 | 6.1.8 | [apache-roller/CVE-2026-134176-installer-title-ognl](apache-roller/CVE-2026-134176-installer-title-ognl) |
| CVE-2026-129701 | Critical (9.8) | Grails Spring Security REST accepted encrypted JWTs without a signature, so anyone with the public key could log in as any user | Grails Spring Security REST 7.0.0-M4 to 7.0.17, 7.1.0 to 7.1.7, 7.2.0 to 7.2.4, 8.0.0-M1 to 8.0.0 with useEncryptedJwt on | 7.0.18, 7.1.8, 7.2.5, 8.0.1 | [grails/CVE-2026-129701-encrypted-jwt-no-signature](grails/CVE-2026-129701-encrypted-jwt-no-signature) |
| CVE-2026-125615 | Critical (9.8) | Movable Type installation wizard mt-wizard.cgi, left reachable after setup, pasted visitor input into an OS command, so a stranger with no account could run server commands; attacks observed before the fix, CISA KEV since 23 December 2026 | Movable Type 9.3.1, 9.0.11, 8.8.7 and earlier in their lines, end of life releases from 3.3, PowerCMS | 9.3.3, 9.0.13, 8.8.9 recommended (wizard fix in 9.3.2, 9.0.12, 8.8.8), or delete mt-wizard.cgi | [movable-type/CVE-2026-125615-wizard-command-injection](movable-type/CVE-2026-125615-wizard-command-injection) |
| CVE-2026-158040 | Critical (9.8) | Amazon Deep Java Library loaded and initialized precompiled Java classes bundled inside a model package, so whoever supplied the model supplied code that ran in the loading process | ai.djl:api 0.7.0 to 0.38.0 | 0.39.0 (bundled classes opt-in only) | [djl/CVE-2026-158040-bundled-classes](djl/CVE-2026-158040-bundled-classes) |
| CVE-2026-155101 | Critical (9.8) | MongoDB Ops Manager looked usernames up lowercased but checked reset tokens case insensitively, so a twin account with a dotless i could reset the real admin password, Global Owner included | Ops Manager 8.0.0 to 8.0.28, 9.0.0 to 9.0.2 with self-registration on (default) | 8.0.29, 9.0.3 | [mongodb-ops-manager/CVE-2026-155101-unicode-password-reset](mongodb-ops-manager/CVE-2026-155101-unicode-password-reset) |
| CVE-2026-152654 | Critical (9.8) | SonicWall SMA 1000 management console REST API could be reached through an alternate path with no login, so a stranger could read the configuration, change security settings, and where SSH was reachable take over the operating system; exploited in the wild, CISA KEV since 28 December 2026 | SMA 1000 models 6210, 7210, 8200v on 12.4.3-03670 (platform-hotfix) and older 12.4.x | 12.4.3-04052 (platform-hotfix) or higher; 12.5.x not affected | [sonicwall/CVE-2026-152654-management-api-auth-bypass](sonicwall/CVE-2026-152654-management-api-auth-bypass) |
| CVE-2026-161211 | Critical (9.8) | Nu Html Checker web service fetched and compiled any schema named in the request, and a Schematron schema could call Java methods through the bundled Saxon, so a stranger could run commands and read local files; used against W3C on 19 December 2026, CISA KEV since 29 December 2026 | Nu Html Checker before 26.12.22 run as a web service (vnu.jar servlet, vnu.war, Docker image, vnu-jar); Maven artifact with Saxon-HE limited to file reads | 26.12.22 | [nu-validator/CVE-2026-161211-request-supplied-schema](nu-validator/CVE-2026-161211-request-supplied-schema) |
| CVE-2026-160777 | Critical (9.8) | Halo2Shell: HaloPSA treated an anonymous ticket request as a trusted Slack import when the request set the import flags, and a nested sqllookup field then ran SQL as the database login, so a stranger could create an Administrator API application; exploited in the wild, CISA KEV since 31 December 2026 | HaloPSA before 2.250.115, beta builds from 2.251.0 before 2.264.9 | 2.250.115 (stable), 2.264.9 (beta) | [halopsa/CVE-2026-160777-slack-import-bypass](halopsa/CVE-2026-160777-slack-import-bypass) |
| CVE-2026-143945 | Critical (9.8) | Node.js JSON.parse cleanup on malformed deeply nested input freed memory still in use, corrupting the process even though the error was caught | Node.js 26.0.0 to 26.15.0, 27 alphas | Node.js 26.15.1 | [node/CVE-2026-143945-json-parse-corruption](node/CVE-2026-143945-json-parse-corruption) |
| CVE-2026-46817 | Critical (9.8) | Oracle Payments File Transmission could be taken over by an unauthenticated attacker over HTTP; Oracle publishes almost no mechanism detail | Oracle E-Business Suite 12.2.3 to 12.2.15 | May 2026 Critical Security Patch Update | [oracle/CVE-2026-46817-payments-takeover](oracle/CVE-2026-46817-payments-takeover) |
| CVE-2026-88771 | Critical (9.5) | Citrix NetScaler improper input validation let an unauthenticated attacker run arbitrary commands on the gateway, default config included | NetScaler ADC and Gateway below fixed builds | CTX697096 fixed builds per train | [citrix/CVE-2026-88771-netscaler-rce](citrix/CVE-2026-88771-netscaler-rce) |
| CVE-2026-118383 | Critical (9.5) | MongoDB replica set catch-up cleanup ran twice after planted stale waiters, using freed memory and crashing the new primary | Replica set members on affected versions | 9.0.7, 8.3.16, 8.0.37, 7.0.48, 6.0.30, 5.0.35, 4.4.32 | [mongodb/CVE-2026-118383-replica-set-uaf](mongodb/CVE-2026-118383-replica-set-uaf) |
| CVE-2026-126187 | Critical (9.5) | React Server Components Flight writer detached a shared buffer, so a typed array row declared bytes it no longer had and the reader consumed attacker bytes instead | react-server-dom packages 19.0.0 to 19.0.8, 19.1.0 to 19.1.9, 19.2.0 to 19.2.8, 19.3.0 | 19.0.9, 19.1.10, 19.2.9, 19.3.1 | [react/CVE-2026-126187-rsc-typed-array](react/CVE-2026-126187-rsc-typed-array) |
| CVE-2026-111497 | Critical (9.2) | Brotli2Shell: the decoder treated an invalid block switch as a need for more input and kept appending bytes to an eight byte internal buffer, corrupting decoder state | Brotli 1.0.3 to 1.2.0, Node.js 24.22.0 | Brotli 1.2.1, Node.js 24.22.1 | [brotli/CVE-2026-111497-brotli2shell](brotli/CVE-2026-111497-brotli2shell) |
| CVE-2026-33557, residual CVE-2026-110985 | Critical (9.1) | The broker's default JWT validator accepted any invented token without checking its signature, so an attacker could authenticate as any user, including a superuser; the first fix left a silent fallback when no JWKS endpoint URL was configured | Kafka 4.1.0 to 4.1.1, residual 4.1.0 to 4.1.2, 4.2.0 to 4.2.1, 4.3.0 | 4.2.2, 4.3.1, 4.4.0 | [kafka/CVE-2026-33557-forged-jwt](kafka/CVE-2026-33557-forged-jwt) |
| CVE-2026-144233 | Critical (9.1) | RabbitMQ management OAuth2 proxy route needed no login and added the broker's own client secret, so a stranger could mint an admin token | RabbitMQ 4.2.9 to 4.2.12, 4.3.3 to 4.3.7, 4.4.0 with OAuth2 management sign-on | 4.4.1 and fixed builds per line (see module) | [rabbitmq/CVE-2026-144233-admin-token](rabbitmq/CVE-2026-144233-admin-token) |
| CVE-2026-156441 | Critical (9.1) | Quantum CatDV Server did not restrict account creation, so a stranger with no login could create an administrator account and sign in with it; exploited at a customer before the fix, CISA KEV since 23 December 2026 | CatDV Server all versions before 10.8.1 | 10.8.1, or take the server offline until installed | [catdv/CVE-2026-156441-admin-account-creation](catdv/CVE-2026-156441-admin-account-creation) |
| CVE-2026-59484 | Critical (9.1) | Spring LDAP reused the application certificate strategy for user login, so any password was accepted for a valid user name | Spring LDAP 4.2.0, 4.1.0 to 4.1.3, 4.0.0 to 4.0.7 and older | 4.2.1, 4.1.4, 4.0.8 | [spring-ldap/CVE-2026-59484-password-check-skipped](spring-ldap/CVE-2026-59484-password-check-skipped) |
| CVE-2026-59414 | Critical (9.1) | A configured path ending in a slash made the Spring Boot security pattern double slashed, so the rule matched nothing and the endpoint fell through unprotected | Spring Boot 4.1.0 to 4.1.2, 4.0.0 to 4.0.9, 3.5.0 to 3.5.17 and older | 4.1.3, 4.0.10 (older lines per module) | [spring-boot/CVE-2026-59414-trailing-slash-auth-bypass](spring-boot/CVE-2026-59414-trailing-slash-auth-bypass) |
| CVE-2026-149118 | Critical (no CVSS published) | ActiveMQ Classic turned an unrecognised WebSocket subprotocol into a transport URI, so a stranger with no login could pick the transport factory and make the broker load attacker controlled configuration | ActiveMQ Classic 5.14.0 to 5.19.12, 6.0.0 to 6.4.0 with a WS or WSS connector enabled and reachable | 5.19.13, 6.4.1 | [activemq/CVE-2026-149118-websocket-subprotocol](activemq/CVE-2026-149118-websocket-subprotocol) |
| No CVE assigned | Critical (no CVSS) | Five memory flaws in Cloudflare workerd native glue, two rated Critical by Cloudflare, broke the wall between tenants sharing one process | Self-hosted workerd before the fix; managed Workers fixed in production | workerd v1.20260619.1 | [cloudflare/workerd-2026-memory-corruption](cloudflare/workerd-2026-memory-corruption) |
| CVE-2026-34197 | High (8.8) | ActiveMQ Jolokia bridge let a low privilege console user load a remote Spring XML context, running attacker code inside the broker | ActiveMQ before 5.19.4, 6.0.0 before 6.2.3 | 5.19.4, 6.2.3 (later bypass fixed in 5.19.7, 6.2.6) | [activemq/CVE-2026-34197-jolokia-rce](activemq/CVE-2026-34197-jolokia-rce) |
| CVE-2026-124827 | High (8.8) | Django4Shell: a GeoDjango RasterField definition with user controlled name and driver could make GDAL write files where the attacker chose | Django 6.1 before 6.1.4, 6.0 before 6.0.11, 5.2 before 5.2.20 | 6.1.4, 6.0.11, 5.2.20 | [django/CVE-2026-124827-django4shell](django/CVE-2026-124827-django4shell) |
| CVE-2026-104935 | High (8.6) | Ivanti Connect Secure checked the URL for authentication but let a header pick the internal handler, so the check and the routing disagreed | Connect Secure 25.1.1.1 and prior, 25.1.2.2 and prior, 22.8R2.4 and prior | 25.1.1.2, 25.1.3.0, 25.1.3.1, 22.8R2.5, later chain fixes 25.1.1.3, 22.8R2.6 | [ivanti/CVE-2026-104935-connect-secure-bypass](ivanti/CVE-2026-104935-connect-secure-bypass) |
| CVE-2026-123007 | High (8.1) | NGINX2Root: HTTP/2 flow control credit was handed out twice, the window underflowed, and worker memory could be overflowed | NGINX Open Source 1.9.5 to 1.30.6, 1.31.0 to 1.31.8 with HTTP/2, Plus 37.x | Open Source 1.30.7, 1.31.9, Plus fixed builds | [nginx/CVE-2026-123007-nginx2root](nginx/CVE-2026-123007-nginx2root) |
| CVE-2026-123882 | High (8.1) | The JSON deserialization allowlist checked only the outer class, so an array or generic type id could smuggle in a blocked class and Jackson would create it anyway | Spring Integration 7.2.0, 7.1.0 to 7.1.3, 7.0.0 to 7.0.8 and older | 7.2.1, 7.1.4, 7.0.9 | [spring-integration/CVE-2026-123882-allowlist-bypass](spring-integration/CVE-2026-123882-allowlist-bypass) |
| CVE-2026-114938 | High (8.1) | Java4Shell: the AVX-512 Base64 routine miscomputed a short padded ending and wrote 64 bytes into a much smaller heap buffer | OpenJDK 17.0.6 and later on AVX-512 VBMI x86-64 | 17.0.21.1, 21.0.13.1, 25.0.5.1 | [openjdk/CVE-2026-114938-java4shell](openjdk/CVE-2026-114938-java4shell) |
| CVE-2026-25243 | High (7.7) | Redis RESTORE unpacked a serialized value without properly validating it, so a crafted payload could corrupt memory toward code execution | Redis OSS/CE below fixed releases, RESTORE permission required | 6.2.22, 7.2.14, 7.4.9, 8.2.6, 8.4.3, 8.6.3 | [redis/CVE-2026-25243-restore-rce](redis/CVE-2026-25243-restore-rce) |
| CVE-2026-49975, CVE-2026-47774 | High (7.5) | HTTP/2 Bomb: one byte header references expanded into full header entries in server memory, and stalled requests pinned them there, so small traffic consumed large memory | Apache httpd 2.4.17 to 2.4.67, Envoy, NGINX before 1.29.8 | httpd 2.4.68, NGINX 1.29.8 | [http2/CVE-2026-49975-http2-bomb](http2/CVE-2026-49975-http2-bomb) |
| CVE-2026-68497 | High (7.5) | Jackson parsed a huge digit year inside a Duration string with quadratic BigInteger work, so a small payload burned a request thread | jackson-databind 2.0.0 before 2.18.10 and other lines (see module) | 2.18.10, 2.21.6, 2.22.2, 3.1.6, 3.2.2 | [jackson/CVE-2026-68497-duration-dos](jackson/CVE-2026-68497-duration-dos) |
| CVE-2026-34486 | High (7.5) | Tomcat cluster EncryptInterceptor forwarded messages that failed decryption anyway, so the encryption seal became decoration | Tomcat exactly 11.0.20, 10.1.53, 9.0.116 | 11.0.21, 10.1.54, 9.0.117 | [tomcat/CVE-2026-34486-encrypt-interceptor](tomcat/CVE-2026-34486-encrypt-interceptor) |
| CVE-2026-145705 | High (7.5) | IIS2Bleed: HTTP.sys kept a stale byte range count and read past the cached file into neighbouring privileged heap memory | Windows and IIS builds below the fixed build per release | Microsoft fixed builds per release (see module) | [windows/CVE-2026-145705-iis2bleed](windows/CVE-2026-145705-iis2bleed) |
| CVE-2026-123897 | High (no numeric score in module) | The data binder's 256 entry auto-grow limit was not applied with direct field access, so one request parameter naming a huge list index could force a giant allocation and exhaust the heap | Spring Framework 7.0.0 to 7.0.10.1, 6.2.0 to 6.2.21 and older | 7.0.11 (older lines Enterprise Support only) | [spring-framework/CVE-2026-123897-binder-dos](spring-framework/CVE-2026-123897-binder-dos) |
| CVE-2026-59466 | Medium (6.5) | When deployed as a WAR file, the Spring Session cookie was missing its Secure flag, so the session id could travel over plain HTTP | Spring Boot 4.2.0 and earlier lines | 4.2.1 | [spring-boot/CVE-2026-59466-session-cookie-secure-flag](spring-boot/CVE-2026-59466-session-cookie-secure-flag) |
| CVE-2026-59463 | Medium (no numeric score in module) | Actuator endpoints in WebFlux apps showed secret values to anonymous visitors who should have seen them masked | Spring Boot 4.2.0 and earlier lines | 4.2.1 | [spring-boot/CVE-2026-59463-webflux-actuator-anonymous](spring-boot/CVE-2026-59463-webflux-actuator-anonymous) |
| CVE-2026-59464 | Medium (no numeric score in module) | The Cloud Foundry actuator support wrote attacker controlled text into the application log without cleaning it, so fake log lines could be injected | Spring Boot 4.2.0 and earlier lines | 4.2.1 | [spring-boot/CVE-2026-59464-cloudfoundry-log-injection](spring-boot/CVE-2026-59464-cloudfoundry-log-injection) |
| CVE-2026-59465 | Low (no numeric score in module) | A gRPC security matcher leaked state between application contexts, which could switch off CSRF protection for a normal endpoint | Spring Boot 4.2.0, 4.1.0 to 4.1.3 | 4.2.1, 4.1.4 | [spring-boot/CVE-2026-59465-grpc-csrf-matcher](spring-boot/CVE-2026-59465-grpc-csrf-matcher) |

Severity is the vendor or CNA CVSS score recorded in each module README,
where one exists. Where scorers disagree, the table uses the vendor or CNA
score and the module README gives the conflict in full. Notable conflicts:
Citrix 9.5 (Citrix, CVSS 4.0) vs 9.8 (NVD, CVSS 3.1); MongoDB 9.5 (MongoDB
CNA, CVSS 4.0) vs 10.0 (NVD primary, CVSS 3.1); Kafka 9.1 Critical
(CISA-ADP) vs 8.6 High (Red Hat); RabbitMQ 9.1 Critical (advisory, CVSS 4.0)
vs 7.4 High (secondary, CVSS 3.1); NGINX 8.1 High (F5, CVSS 3.1) vs 9.2
Critical (F5, CVSS 4.0); Java4Shell 8.1 High (Oracle) vs 9.2 Critical
(Calif, the finder) and a reported 9.8 (Red Hat); Redis 7.7 High (advisory)
vs 8.8 High (CVSS 3.1); IIS2Bleed 7.5 High (Microsoft) with 9.8 being the
researchers' chain score, not the CVE score; Brotli 9.2 Critical (Google as
CNA) while Node.js rates its own issue High. The Cloudflare workerd flaws
have no CVE and no CVSS; two were rated Critical by Cloudflare. Spring
publishes severity labels without numeric scores for some advisories, so
those rows say so instead of inventing a number.

## How to run an example

Each module README gives its own run instructions and requirements. The Java
examples (Spring Boot, Spring Framework, Spring Integration, Spring LDAP,
Kafka, Jackson) need JDK 21, and most need Maven. The Python simulations
need only Python 3. The Brotli and React examples need Node.js. The HTTP/2
example needs Python 3 and two NGINX builds. Some modules are labelled
simulations or write-ups only, where a faithful reproduction would be unsafe
or needs the real appliance; their READMEs say so plainly.

Pick a module and run its test on the vulnerable version first. For example,
the Spring Boot modules default to the vulnerable 4.2.0:

```bash
cd spring-boot/CVE-2026-59463-webflux-actuator-anonymous
mvn test
```

The test asserts the vulnerable behavior, so on 4.2.0 it passes: the bug is
really there. Then run the same test on the patched version:

```bash
mvn test -Dspring-boot.version=4.2.1
```

Now the test fails, because the vulnerable behavior is gone. That failure is
the fix, proven. Each module README explains exactly what to look for, and
gives curl commands if you want to poke the running app yourself.

## Why this repo exists

Security advisories are written for people who already understand the system.
These examples are written for everyone else. If a bug can be explained with a
small program and a few plain sentences, it should be.
