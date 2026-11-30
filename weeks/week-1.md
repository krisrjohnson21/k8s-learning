# Week 1: containers and Linux networking

Sessions 1–5, Dec 1–7.

Kubernetes automates things Linux already does. This week you do them by hand, so nothing in weeks 2–4 is magic.

Labs run inside the Colima VM (`colima ssh`). That VM is the Linux host your containers really run on, and it is disposable: `colima delete` rebuilds it.

## Session 1 · Tue Dec 1 · What a container is

No drill today. The first 10 minutes are setup: resize and start Colima, then `colima ssh`.

- **Learn:** A container is an ordinary Linux process. Namespaces limit what it can see, and cgroups limit what it can use.
- **Build:** Make a "container" by hand with `unshare` (PID, mount, and UTS namespaces). Start a real one with `docker run`. Find its process from the VM with `ps`, and compare `/proc/<pid>/ns` for both.
- **Break it:** Run a container with a 64 MB memory limit and push it over. Find the OOM kill in `docker inspect` and the limit in the cgroup files.
- **ECS:** A container in a task is the same thing. Task `memory` is this cgroup limit, and this kill is the "OutOfMemoryError: Container killed" stop reason.
- **Done when:** You can say, without notes, which namespaces a container gets and what each one hides.

## Session 2 · Wed Dec 2 · Images

- **Learn:** An image is a stack of read-only layers plus config. A container is an image plus one writable layer. A tag can move; a digest cannot.
- **Build:** Pick the app language (whichever you are fastest in). Write `api` v0: an HTTP server with `/healthz` and `/hits` (an in-memory counter), under 40 lines. Write its Dockerfile. Build it, read `docker history`, and find the overlay mount in the VM.
- **Break it:** Change one source line and predict which layers rebuild. Then reorder the Dockerfile so the cache is wasted, and fix it.
- **ECS:** Same images, same registries. `image:tag` in a container definition becomes `image:tag` in a pod spec.
- **Done when:** You can predict the cache result of a Dockerfile change before you build.

## Session 3 · Thu Dec 3 · Network namespaces, veth pairs, bridges

- **Learn:** A network namespace has its own interfaces, routes, and ports. A veth pair is a virtual cable. A bridge is a virtual switch.
- **Build:** Join two network namespaces with a veth pair, give them addresses, and ping. Then put three namespaces on one bridge. Then find the same structure Docker built for your containers.
- **Break it:** Take an interface down, remove a route, and put one namespace on the wrong subnet. Diagnose each with `ip addr`, `ip route`, and `ping`.
- **ECS:** `awsvpc` mode gives each task a network namespace with a real VPC interface in place of a veth. A Kubernetes pod network is today's lab, automated.
- **Done when:** You can draw host → bridge → veth → namespace from memory and rebuild the two-namespace lab without notes.

## Session 4 · Fri Dec 4 · NAT, published ports, DNS

- **Learn:** How a packet leaves a namespace (routing and masquerade), how a published port gets in (DNAT), and how a name resolves (`resolv.conf` and Docker's built-in DNS).
- **Build:** Give Session 3's namespaces outbound access with a NAT rule. Run a container with `-p` and find the DNAT rule Docker wrote. Create a user-defined network, run `api` and Redis on it, and move `/hits` into Redis, reached by name.
- **Break it:** Put a container on the wrong network, publish the wrong port, and break the name lookup. Diagnose each.
- **ECS:** Bridge-mode port mappings are this DNAT. Service Connect and Cloud Map are the name lookup. In Kubernetes the DNAT is done by kube-proxy and the names by CoreDNS.
- **Done when:** You can trace a request from `curl` on the laptop to the process in the container and name every hop.

## Review · Dec 5–6 · 1 hour

Rebuild the two-namespace lab from memory. Redraw the network diagram. Go through every open topic.

## Session 5 · Mon Dec 7 · Gate 1, then first cluster

- **Gate (60 min):** Claude breaks a running `api` + Redis setup five ways, drawn from this week: wrong network, wrong port, memory limit too low, bad image tag, broken name lookup. You find, fix, and explain each.
- **First cluster (60 min):** `minikube start -p learn`, then `kubectl get nodes` and `kubectl get pods -A`. The node is itself a container, so get a shell in it and find a pod's process, its namespaces, and its veth.
- **Done when:** The gate is passed, and you can point at a running pod and say which process, which namespaces, and which veth it is.

## Drill set

- Which namespaces does a container get, and what does each isolate?
- What happens when a container exceeds its memory limit? Its CPU limit?
- Image vs. container. Tag vs. digest.
- Which Dockerfile changes invalidate which layers?
- Commands: list namespaces, show addresses, show routes, run a command inside a network namespace.
- What is a veth pair? What does a bridge do?
- How does `-p 8080:80` get a packet to the container?
- How does one container resolve another's name?
