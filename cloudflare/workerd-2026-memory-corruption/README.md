# Cloudflare workerd memory corruption flaws (2026, no CVE assigned)

**Labelled write-up and simulation only.** This folder contains a plain-words explanation, a harmless Python simulation of the tenant-boundary idea, and a version checker for self-hosted deployments. There is no workerd code, no payload, and nothing to run against Cloudflare. Never test against managed Workers.

## The bugs in plain words

workerd is the open-source runtime behind Cloudflare Workers and Code Mode. Many tenants run as V8 isolates inside one shared process, so the isolate is the wall between neighbours. Check Point Research found five flaws in workerd's native C++ glue layer, the code that hands native APIs to untrusted JavaScript, and disclosed them at Black Hat USA on 5 to 6 August 2026 in [When Agentic Glue Melts](https://research.checkpoint.com/2026/when-agentic-glue-melts/).

The five, per that research:

1. URLPattern out-of-bounds read, original implementation. Group counting misses a nested group, so the result loop reads one entry past the name list.
2. URLPattern out-of-bounds read, standard Ada-backed implementation. Same counting mistake, and this one reaches production.
3. `node:zlib` use-after-free. A stale output pointer survives after the buffer is freed, and a later parameter change flushes through it. Rated Critical by Cloudflare.
4. HTMLRewriter attributes iterator use-after-free. The iterator holds a raw pointer into an attribute array that reallocates when attributes are added. Rated Critical by Cloudflare.
5. KV SQL authorizer bypass leading to arbitrary deserialization. A table rename into the reserved KV table name was not checked, so crafted bytes reach internal deserializers.

Two end-to-end attacks were demonstrated on self-hosted workerd: a cross-tenant heap read that swipes another tenant's secrets, and a Code Mode sandbox escape from prompt injection to native code on the host. The researchers state plainly that they did not run the exploit on Cloudflare production. Cloudflare confirmed the bugs reproduce on production with one exception (the original URLPattern path), confirmed the native tcmalloc heap sits outside the V8 cage and memory protection keys, fixed managed Workers in production, and assigned no CVEs. There is no CVSS score to quote, so this folder does not invent one.

## Affected and fixed

| Deployment | Status | Action |
| --- | --- | --- |
| Cloudflare managed Workers | Fixed in production by Cloudflare | No action |
| Self-hosted workerd / Code Mode | Vulnerable before the fix | Update to v1.20260619.1 or later |

Disclosure timeline per Check Point: four flaws reported 1 February 2026, two rated Critical 11 March 2026, fifth reported 12 March 2026, public reveal 5 to 6 August 2026.

## What must be true for this to be exploitable

- The attacker can run code inside the runtime: deploy a Worker into a shared pool, or steer Code Mode into writing attacker-shaped code through prompt injection.
- The deployment is unpatched: self-hosted workerd before v1.20260619.1, or managed Workers before Cloudflare's production fix.
- The relevant native API is reachable from that code, for example URLPattern, `node:zlib` with Node compatibility, HTMLRewriter, or Durable Object storage with the SQL API.
- For cross-tenant theft, another tenant's secrets must be resident in the same process heap. That is the normal multi-tenant model, not a misconfiguration.
- No CVE or CVSS exists to filter on. If your scanner only speaks CVE, this class of flaw is invisible to it.

## Run the simulation

```bash
python3 simulation.py
```

Real captured output:

```text
Labelled simulation only. No workerd code, no payload.

Tenant A reads its own entries (both models agree):
  index 0: vulnerable='tenant-a:nameList[0]=id' fixed='tenant-a:nameList[0]=id'
  index 1: vulnerable='tenant-a:nameList[1]=slug' fixed='tenant-a:nameList[1]=slug'

Tenant A reads one entry too far (the nested-group mismatch):
  vulnerable model returned: 'tenant-b:MARKER-SECRET-DO-NOT-READ'
  fixed model returned:      'REJECTED: index past end of name list'

RESULT: vulnerable model crossed the tenant boundary and read
the neighbour marker. Fixed model refused. That gap, in real
native code on a shared heap, is the whole vulnerability class.
```

The marker is harmless and invented. What it models is the shape: a count from one place trusted against a list from another, on a heap shared with neighbours.

## Check a self-hosted version

```bash
python3 check_version.py v1.20260601.0
python3 check_version.py v1.20260619.1
```

Real captured output:

```text
workerd version given: v1.20260601.0
fixed release:         v1.20260619.1
status: BEFORE the fixed release, update self-hosted workerd
workerd version given: v1.20260619.1
fixed release:         v1.20260619.1
status: at or past the fixed release
```

## Sources

- [Check Point Research, When Agentic Glue Melts](https://research.checkpoint.com/2026/when-agentic-glue-melts/)
- [Cloudflare blog, workerd open source Workers runtime](https://blog.cloudflare.com/workerd-open-source-workers-runtime/)
- [Cloudflare blog, Code Mode](https://blog.cloudflare.com/code-mode/)
- [workerd security advisories on GitHub](https://github.com/cloudflare/workerd/security/advisories)
