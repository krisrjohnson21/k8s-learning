# Progress

## Open weak spots

Anything missed in a drill or a gate. An item stays here until it is answered correctly in two separate sessions.

- What does the image bring, what does Docker do, and what does the host bring? Image: files. Docker: the tool that asks the kernel for namespaces and handles names, start, and stop. Host: the kernel, which does the isolating. (Dec 1: shared kernel was right; gave the image Docker's job. Dec 1 afternoon: recited all three correctly, but didn't connect `alpine` in a `docker run` command to "the image," and named only the image as missing from the `unshare` experiment. Not counted. Dec 2: asked where `web`'s nginx program came from, answered "Docker"; the Docker and kernel parts were right. Dec 3: tied `nginx` in the command to the image, and the kernel part was right; gave Docker's part as "provides the image" and needed a nudge to reach "Docker asks the kernel." Not counted. Ask it as an application question.)
- Which command shows why a container died, and where in its output? `docker inspect <name>`, the `State` block, `OOMKilled`. (Dec 2: knew 137, OOM, and the State block, but not the command. Dec 3: correct, 1 of 2.)
- What does it mean for a server to listen on `0.0.0.0`, compared with `127.0.0.1`? If it listens only on `127.0.0.1`, what does a caller using the machine's other address get? All of this machine's addresses vs. localhost only; "connection refused." (Dec 2: read `0.0.0.0` as "reachable from anywhere on the internet," as in a security group's `0.0.0.0/0`. Got which `curl` would fail, not the error. Added at the learner's request. Dec 3: got "connection refused" but wasn't sure of it; said `0.0.0.0` allows access "from" any address, then corrected it to "which of the machine's own addresses the server answers on" when asked. Not counted, at the learner's request.)
- You type `curl localhost:8080` in the Mac tab, in the VM tab, and inside a container. What does `localhost` refer to each time, and whose `127.0.0.1` does a server inside a container listen on? The place you are typing: the Mac, the VM, or that container. Every network namespace has its own `127.0.0.1`. (Dec 3: said `localhost` in the VM tab meant `api`, and that `127.0.0.1` "is on my Mac, not the VM." Added because the learner called "the machine" still shaky.)
- You rebuild an image and the running container still serves the old code. Why, and what do you do? A container keeps the image it started from, so stop it and run a new one; no new tag is needed. (Dec 3: guessed a new tag such as `api:v1` was needed, and had to be told `docker stop` then `docker run`. Later said a container showing an image ID "pins a digest, not a tag"; every container holds its image by ID, and Docker shows the ID once the tag has moved on.)

Cleared on Dec 2 (correct in two separate sessions): two PIDs for one process; a container is not a separate machine; the UTS and mount namespaces.

Cleared on Dec 3: the PID namespace, named without prompting.

## Gates

| Gate | Planned | Taken | Faults fixed | Drill | Result |
|---|---|---|---|---|---|
| 1 | Mon Dec 7 | | | | |
| 2 | Mon Dec 14 | | | | |
| 3 | Mon Dec 21 | | | | |
| Capstone | Wed Dec 30 | | | | |

## Session log

Newest first. Three lines per session: what stuck, what didn't, what to drill next.

### Session 4 · Thu Dec 3 · Container networking

- **Stuck:** Publishing a port, which the learner named as what stuck best, along with reading `docker logs`: `-p HOST:CONTAINER` has Docker hold a port on the VM and forward it to a port in the container (wrote `-p8081:80` unaided). Each container has its own network namespace, with its own address, ports, and `localhost`, so two containers can both listen on the same port number. A tag is a label that can move, and a digest can't. Read "empty reply" correctly as accepted, then nothing.
- **Didn't, at first:** "The machine" is still shaky, by the learner's own account: said `localhost` in the VM tab meant `api`, said `127.0.0.1` lives on the Mac, and read `127.0.0.1` in a log line as `172.17.0.1`. After a rebuild, guessed that new code needed a new tag rather than a new container. In the drill, gave Docker's job as "provides the image."
- **Next:** Drill the five open weak spots as application questions, starting with the two added today (what `localhost` means where you are typing; rebuild, then new container). Add refused vs. timed out vs. empty reply. Session 5 is DNS and names.

Lab notes: the `api` image has Python but no `curl`; the nginx image has `curl` and `bash`, so `web` is the container to `curl` from. Container addresses (`172.17.0.x`) are reachable from the VM only, and Colima forwards published ports from the Mac's `localhost` to the VM. The held-over experiment was rebuilt on the day with a temporary `/healthz` change, because Session 3's `api` container had run with `--rm` and was gone.

### Session 3 · Wed Dec 2 · Images

- **Stuck:** An image is read-only layers of files plus a start-up note; a container is an image plus its own thin writable layer, which is deleted with the container. Each Dockerfile instruction makes one layer. A changed step rebuilds itself and every step after it, so dependencies go before source code. An image brings a distribution's files and uses the host's kernel (Debian files on an Ubuntu VM, same `uname -r`).
- **Didn't, at first:** In the drill, said the nginx program "came from Docker" and called the namespace feature "isolation." Read `0.0.0.0` as "reachable from the internet." Took the top row of `docker history` for `FROM` (the list is newest first). Put the rerun of an unchanged `pip install` down to the cache being 11 hours old. Images still feel "a tiny bit shaky" by the learner's own account.
- **Next:** Drill the four open weak spots, asking about images as application questions. Held over to open Session 4: tag vs. digest, and why the still-running `api` container has no `/hits` (a container keeps the image it started from).

App notes: `api` is Python with Flask, in `app/api/`. At the learner's request, Claude supplies app code in small pieces with a line-by-line walkthrough and the learner types it. Dockerfiles stay learner-written from hints.

### Session 2 · Tue Dec 1 · Limits, then addresses and ports

- **Stuck:** Namespaces limit what a process sees; cgroups limit what it uses. Past the memory cap the kernel kills the process (`Exited (137)`, `OOMKilled: true`); past the CPU cap it is throttled. An IP address names a machine, a port names one process on it, and `localhost` is 127.0.0.1, "myself." Two programs can't hold one port, and a port nobody holds gives "connection refused."
- **Didn't, at first:** Took the OOM kill for the session dropping when the laptop slept. Said the VM killed "the container" before getting to: the kernel killed the shell, and the shell was the container's main process. Drill misses: the UTS and mount namespaces, and image vs. Docker vs. host. Still shaky by the learner's own account: the VM's address vs. the Mac's, and where a machine's address comes from.
- **Next:** Drill the five open weak spots, plus "which machine am I on, and whose address is this?" Session 3 is images.

### Session 1 · Mon Nov 30 · A container is a process

- **Stuck:** A container is a process on the host; killing that process ends the container. Containers share the host's kernel and bring only their own files. `unshare` shows the kernel does the isolating, and Docker adds the image.
- **Didn't, at first:** Why one process has two PIDs, and the "fresh separate machine" picture. Both cleared up with the `sleep` experiment. The session opened too advanced and was reset to "what is a process."
- **Next:** Drill the three open weak spots. Limits were held over and open Session 2.

Starting level, checked this session: terminal navigation, `grep`, pipes, `sudo`, and environment variables are solid. Processes were new. IP addresses, ports, and DNS are fuzzy.
