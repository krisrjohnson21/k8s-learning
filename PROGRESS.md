# Progress

## Open weak spots

Anything missed in a drill or a gate. An item stays here until it is answered correctly in two separate sessions.

- Why can one process have two different PIDs? (Nov 30: first guess was CPU threads.)
- Is a container a separate machine? How would you show it isn't? (Nov 30: first guess was "a fresh machine," before the `sleep` and `kill` experiment.)
- What is a PID namespace, in one sentence? (Nov 30: first compared to an ECS service.)

## Gates

| Gate | Planned | Taken | Faults fixed | Drill | Result |
|---|---|---|---|---|---|
| 1 | Mon Dec 7 | | | | |
| 2 | Mon Dec 14 | | | | |
| 3 | Mon Dec 21 | | | | |
| Capstone | Wed Dec 30 | | | | |

## Session log

Newest first. Three lines per session: what stuck, what didn't, what to drill next.

### Session 1 · Mon Nov 30 · A container is a process

- **Stuck:** A container is a process on the host; killing that process ends the container. Containers share the host's kernel and bring only their own files. `unshare` shows the kernel does the isolating, and Docker adds the image.
- **Didn't, at first:** Why one process has two PIDs, and the "fresh separate machine" picture. Both cleared up with the `sleep` experiment. The session opened too advanced and was reset to "what is a process."
- **Next:** Drill the three open weak spots. Limits were held over and open Session 2.

Starting level, checked this session: terminal navigation, `grep`, pipes, `sudo`, and environment variables are solid. Processes were new. IP addresses, ports, and DNS are fuzzy.
