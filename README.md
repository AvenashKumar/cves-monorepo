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

## Spring Boot examples

All four examples below were fixed in Spring Boot 4.2.1 (shipped 2026-12-17).
Each module defaults to the vulnerable 4.2.0 and can be switched to the fixed
4.2.1 with one property.

| CVE | What went wrong, in plain words | Affected | Fixed | Example |
| --- | --- | --- | --- | --- |
| CVE-2026-59463 | Actuator endpoints in WebFlux apps showed secret values to anonymous visitors who should have seen them masked | 4.2.0 | 4.2.1 | [spring-boot/CVE-2026-59463-webflux-actuator-anonymous](spring-boot/CVE-2026-59463-webflux-actuator-anonymous) |
| CVE-2026-59464 | The Cloud Foundry actuator support wrote attacker controlled text into the application log without cleaning it, so fake log lines could be injected | 4.2.0 | 4.2.1 | [spring-boot/CVE-2026-59464-cloudfoundry-log-injection](spring-boot/CVE-2026-59464-cloudfoundry-log-injection) |
| CVE-2026-59465 | A gRPC security matcher leaked state between application contexts, which could switch off CSRF protection for a normal endpoint | 4.2.0 | 4.2.1 | [spring-boot/CVE-2026-59465-grpc-csrf-matcher](spring-boot/CVE-2026-59465-grpc-csrf-matcher) |
| CVE-2026-59466 | When deployed as a WAR file, the Spring Session cookie was missing its Secure flag, so the session id could travel over plain HTTP | 4.2.0 | 4.2.1 | [spring-boot/CVE-2026-59466-session-cookie-secure-flag](spring-boot/CVE-2026-59466-session-cookie-secure-flag) |

## Brotli examples

| CVE | What went wrong, in plain words | Affected | Fixed | Example |
| --- | --- | --- | --- | --- |
| CVE-2026-111497 | Brotli2Shell: the decoder treated an invalid block switch as a need for more input and kept appending bytes to an eight byte internal buffer, corrupting decoder state | Brotli 1.0.3 to 1.2.0, Node.js 24.22.0 | Brotli 1.2.1, Node.js 24.22.1 | [brotli/CVE-2026-111497-brotli2shell](brotli/CVE-2026-111497-brotli2shell) |

## HTTP/2 examples

| CVE | What went wrong, in plain words | Affected | Fixed | Example |
| --- | --- | --- | --- | --- |
| CVE-2026-49975, CVE-2026-47774 | HTTP/2 Bomb: one byte header references expanded into full header entries in server memory, and stalled requests pinned them there, so small traffic consumed large memory | Apache httpd 2.4.17 to 2.4.67, Envoy, NGINX before 1.29.8 | httpd 2.4.68, NGINX 1.29.8 | [http2/CVE-2026-49975-http2-bomb](http2/CVE-2026-49975-http2-bomb) |

## Kafka examples

| CVE | What went wrong, in plain words | Affected | Fixed | Example |
| --- | --- | --- | --- | --- |
| CVE-2026-33557, residual CVE-2026-110985 | The broker's default JWT validator accepted any invented token without checking its signature, so an attacker could authenticate as any user, including a superuser; the first fix left a silent fallback when no JWKS endpoint URL was configured | Kafka 4.1.0 to 4.1.1, residual 4.1.0 to 4.1.2, 4.2.0 to 4.2.1, 4.3.0 | 4.2.2, 4.3.1, 4.4.0 | [kafka/CVE-2026-33557-forged-jwt](kafka/CVE-2026-33557-forged-jwt) |

## Spring Integration examples

| CVE | What went wrong, in plain words | Affected | Fixed | Example |
| --- | --- | --- | --- | --- |
| CVE-2026-123882 | The JSON deserialization allowlist checked only the outer class, so an array or generic type id could smuggle in a blocked class and Jackson would create it anyway | 7.2.0, 7.1.0 to 7.1.3, 7.0.0 to 7.0.8 and older | 7.2.1, 7.1.4, 7.0.9 | [spring-integration/CVE-2026-123882-allowlist-bypass](spring-integration/CVE-2026-123882-allowlist-bypass) |

## Spring Framework examples

| CVE | What went wrong, in plain words | Affected | Fixed | Example |
| --- | --- | --- | --- | --- |
| CVE-2026-123897 | The data binder's 256 entry auto-grow limit was not applied with direct field access, so one request parameter naming a huge list index could force a giant allocation and exhaust the heap | 7.0.0 to 7.0.10.1, 6.2.0 to 6.2.21 and older | 7.0.11 (older lines Enterprise Support only) | [spring-framework/CVE-2026-123897-binder-dos](spring-framework/CVE-2026-123897-binder-dos) |

## How to run an example

The Spring Boot examples need JDK 21 and Maven. The Brotli example needs
Node.js and has its own run instructions in its README. The HTTP/2 example
needs Python 3 and two NGINX builds, with instructions in its README.
The Kafka example needs JDK 21 and curl; its check script downloads the
official jars itself. The Spring Integration example needs JDK 21 and Maven.
Pick a module and
run its test on the vulnerable version first:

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
