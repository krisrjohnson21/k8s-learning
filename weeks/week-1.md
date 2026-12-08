# Week 1: containers and basic networking

Sessions 1–5 and Gate 1, Nov 30 – Dec 8.

Kubernetes automates things Linux already does. This week you see each of them directly, so nothing in weeks 2–4 is magic.

Reworked on Nov 30 after Session 1. The week now builds processes and networking from first principles, in place of the build-it-by-hand network labs.

Keep two terminal tabs open all week: one on the Mac, and one inside the Colima VM (`colima ssh`). The VM is the Linux host your containers really run on.

## Session 1 · Mon Nov 30 · A container is a process (done)

- **Covered:** Program vs. process. PIDs and `ps`. A container's process shows up in the host's process list. Private views, called namespaces: PID, UTS (hostname), and mount (files). One shared kernel. `unshare` makes a namespace with no Docker involved.
- **Held over:** Limits. They open Session 2.

## Session 2 · Tue Dec 1 · Limits, then addresses and ports (done)

Part 1, about 45 minutes:

- **Learn:** Namespaces limit what a process can see. cgroups limit what it can use: memory and CPU.
- **Build:** Run a container with a 64 MB memory limit, push it over, and find out from `docker inspect` why it died.
- **ECS:** Task `memory` is this limit, and the kill is the "OutOfMemoryError: Container killed" stop reason.

Part 2, about 75 minutes:

- **Learn:** An IP address names a machine on a network. A port names one program on that machine. A server "listens" on a port. `localhost` means "this machine."
- **Build:** Start a small web server directly in the VM. List what is listening. Reach it with `curl` by `localhost` and by the VM's address. Start a second server on a different port.
- **Break it:** Start two servers on the same port and read the error. `curl` a port nothing is listening on and read that error too.
- **ECS:** `containerPort` in a task definition is the port the program listens on.
- **Done when:** You can say what an IP address, a port, and `localhost` each refer to, and what happens to a process that exceeds its memory limit.

## Session 3 · Wed Dec 2 · Images (done)

- **Held over:** Tag vs. digest, and a running container keeping the image it started from. They open Session 4.
- **Learn:** An image is a stack of read-only layers plus config. A container is an image plus one writable layer. A tag can move; a digest cannot.
- **Build:** Pick the app language (whichever you are fastest in). Write `api` v0: an HTTP server with `/healthz` and `/hits` (an in-memory counter), under 40 lines. Write its Dockerfile, build it, run it, and read `docker history`.
- **Break it:** Change one source line and see which layers rebuild. Then reorder the Dockerfile so the cache is wasted, and fix it.
- **ECS:** Same images, same registries. `image:tag` in a container definition becomes `image:tag` in a pod spec.
- **Done when:** You can say which layers a Dockerfile change will rebuild, and why the image runs on a host with a different Linux distribution.

## Session 4 · Thu Dec 3 · Container networking (done)

- **Changed on the day:** Session 3's `api` container was gone (it ran with `--rm`), so the held-over experiment was rebuilt with a temporary `/healthz` change and a rebuild to the same tag. Break it also covered `api` listening on `127.0.0.1` behind a correct `-p`. Nothing is held over.
- **First, held over from Session 3 (about 15 minutes):** `curl /hits` on the `api` container left running from the first build, and work out why it fails. Then tag vs. digest.
- **Learn:** Each container gets a network namespace: its own IP address, its own ports, and its own `localhost`. Containers on one host are joined by a virtual switch. `-p` forwards a port on the host to a port in a container.
- **Build:** Find a container's IP address. Run two containers that both listen on port 80, with no conflict. Show that `localhost` inside a container means that container. Reach a container from the VM by its address, and from the Mac through a published port.
- **Break it:** Publish the wrong port. `curl localhost` from one container expecting to reach another. Diagnose each.
- **ECS:** `awsvpc` mode gives each task its own network namespace with a real VPC address. `portMappings` in bridge mode are `-p`. A Kubernetes pod is one network namespace shared by its containers.
- **Done when:** For any `curl`, you can say what `localhost` refers to, and you can explain why two containers can both use port 80.

## Session 5 · Sat Dec 5 · DNS and names (done)

- **Changed on the day:** Moved from Fri Dec 4 and run in two sittings. Break it covered the wrong network and the wrong port. The misspelled name was described (it gives the same symptom as the wrong network) but not run, so it is held over to the review.
- **Learn:** DNS turns a name into an IP address. A program looks a name up by asking the server listed in `/etc/resolv.conf`. Docker runs a small DNS server for containers that share a user-defined network.
- **Build:** Look up a public name and read the answer. Create a network, run `api` and Redis on it, and move `/hits` into Redis, reached by name.
- **Break it:** Put a container on the wrong network. Misspell the name. Point at the wrong port. Tell "the name didn't resolve" apart from "it resolved, but nothing is listening."
- **ECS:** Service Connect and Cloud Map are this lookup. In Kubernetes it is CoreDNS, and every Service gets a name.
- **Done when:** Given a failed connection, you can say whether the name, the address, or the port is at fault.

## Review · Sun Dec 6 · 1 hour

Explain from memory what a container is and how you would prove it. Trace `curl api:8080` from the name to the process. Go through every open topic. Held over from Session 5: misspell a container's name in a lookup and read the symptom.

Run on Dec 6 in two sittings, and finished on Mon Dec 7 with the misspelled-name break, before the gate. (done)

## Gate 1 · Mon Dec 7 and Tue Dec 8 · then first cluster (done)

- **Changed on the day:** Run over two days. The second attempt used the gate rules revised on Dec 8 and ran in two rounds, three faults and then two. Passed on Dec 8. The first cluster followed on Dec 8, with a Break it added: end a system pod's process on the node and read the restart.
- **Gate (60 min):** Claude breaks a running `api` + Redis setup five ways, drawn from this week: wrong network, wrong published port, memory limit too low, bad image tag, misspelled name. You find, fix, and explain each.
- **First cluster (60 min):** `minikube start -p learn`, then `kubectl get nodes` and `kubectl get pods -A`. The node is itself a container, so get a shell in it and find a pod's process in its process list.
- **Done when:** The gate is passed, and you can point at a running pod and say which process on the node it is.

## Drill set

- What is a process? What is a PID? What do `ps` and `ps -e` show?
- Is a container a separate machine? How would you show it?
- Why can one process have two different PIDs?
- Name three namespaces and what each one hides.
- Does a container have its own kernel? What does the image bring, and what does the host bring?
- What happens when a container exceeds its memory limit?
- What do an IP address, a port, and `localhost` each refer to?
- Image vs. container. Tag vs. digest.
- Why can two containers both listen on port 80?
- What does `-p 8080:80` do?
- How does one container find another by name?
- "Name didn't resolve" vs. "connection refused": what does each tell you?
