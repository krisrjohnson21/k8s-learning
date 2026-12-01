# Progress

## Open weak spots

Anything missed in a drill or a gate. An item stays here until it is answered correctly in two separate sessions.

- Why can one process have two different PIDs? (Nov 30: first guess was CPU threads. Dec 1: correct, 1 of 2.)
- Is a container a separate machine? How would you show it isn't? (Nov 30: first guess was "a fresh machine," before the `sleep` and `kill` experiment. Dec 1: correct, 1 of 2.)
- What is a PID namespace, in one sentence? (Nov 30: first compared to an ECS service. Dec 1: correct, 1 of 2.)
- Besides PID, name the other two namespaces from Session 1 and what each hides: UTS (hostname) and mount (files). (Dec 1: answered "systemd and nginx," which are processes.)
- What does the image bring, what does Docker do, and what does the host bring? Image: files. Docker: the tool that asks the kernel for namespaces and handles names, start, and stop. Host: the kernel, which does the isolating. (Dec 1: shared kernel was right; gave the image Docker's job.)

## Gates

| Gate | Planned | Taken | Faults fixed | Drill | Result |
|---|---|---|---|---|---|
| 1 | Mon Dec 7 | | | | |
| 2 | Mon Dec 14 | | | | |
| 3 | Mon Dec 21 | | | | |
| Capstone | Wed Dec 30 | | | | |

## Session log

Newest first. Three lines per session: what stuck, what didn't, what to drill next.

### Session 2 · Tue Dec 1 · Limits, then addresses and ports

- **Stuck:** Namespaces limit what a process sees; cgroups limit what it uses. Past the memory cap the kernel kills the process (`Exited (137)`, `OOMKilled: true`); past the CPU cap it is throttled. An IP address names a machine, a port names one process on it, and `localhost` is 127.0.0.1, "myself." Two programs can't hold one port, and a port nobody holds gives "connection refused."
- **Didn't, at first:** Took the OOM kill for the session dropping when the laptop slept. Said the VM killed "the container" before getting to: the kernel killed the shell, and the shell was the container's main process. Drill misses: the UTS and mount namespaces, and image vs. Docker vs. host. Still shaky by the learner's own account: the VM's address vs. the Mac's, and where a machine's address comes from.
- **Next:** Drill the five open weak spots, plus "which machine am I on, and whose address is this?" Session 3 is images.

### Session 1 · Mon Nov 30 · A container is a process

- **Stuck:** A container is a process on the host; killing that process ends the container. Containers share the host's kernel and bring only their own files. `unshare` shows the kernel does the isolating, and Docker adds the image.
- **Didn't, at first:** Why one process has two PIDs, and the "fresh separate machine" picture. Both cleared up with the `sleep` experiment. The session opened too advanced and was reset to "what is a process."
- **Next:** Drill the three open weak spots. Limits were held over and open Session 2.

Starting level, checked this session: terminal navigation, `grep`, pipes, `sudo`, and environment variables are solid. Processes were new. IP addresses, ports, and DNS are fuzzy.
