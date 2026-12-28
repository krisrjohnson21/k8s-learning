# k8s-learning

A 30-day plan for learning Kubernetes from the ground up, begun on Nov 30, 2026. The calendar runs to Jan 3, 2027.

It starts with what a container is on a Linux machine and ends with deploying, updating, and debugging a small app on a local cluster. The app is an `api` service (Python and Flask) that counts hits in Redis, with a `web` front end added along the way.

## How it works

- Every manifest, Dockerfile, and command is typed by hand.
- Each session has the same shape: a short drill from memory, one new concept, a build, a deliberate break to read the symptoms, and a three-line log.
- Each week ends with a gate, a break/fix lab with five injected faults to find, fix, and explain.
- Everything runs on one laptop with Colima, Docker, minikube, and `kubectl`.
- Sessions are run with Claude Code as a tutor. It explains, asks questions, and reviews, and [CLAUDE.md](CLAUDE.md) holds its working rules.

## The plan

| Week | Topic |
|---|---|
| 1 | Containers and basic networking: processes, namespaces, limits, images, ports, DNS |
| 2 | Pods, Deployments, Services |
| 3 | Configuration, health probes, storage, ingress |
| 4 | Operating it: a debugging method, rollouts and scaling, Helm, and a capstone |

The finish line is to deploy the app to an empty cluster independently, with notes and the built-in documentation open, roll out a new version and roll it back, and diagnose the common failures.

## What's here

| Path | Contents |
|---|---|
| [PLAN.md](PLAN.md) | The schedule, the rules, and the finish line |
| [weeks/](weeks/) | One file per week: sessions, drill set, and gate |
| [PROGRESS.md](PROGRESS.md) | The session log, gate results, and topics to revisit |
| [CLAUDE.md](CLAUDE.md) | The working rules for the tutor |
| [app/](app/) | Source and Dockerfile for the `api` service |
| [manifests/](manifests/) | Kubernetes manifests |
| [charts/](charts/) | A Helm chart for the `api` service |
