# Week 2: Pods, Deployments, Services

Sessions 6–10, Dec 9–15. Each date is one working day later than first planned, because Gate 1 ran over two days. The weekend review now falls before Session 9.

Three objects carry most of Kubernetes. This week you write each one by hand until you can do it on your own, with notes open.

## Session 6 · Wed Dec 9 · Cluster anatomy and kubectl (done)

- **Changed on the day:** The first pod runs `api:v0`, which keeps its count in memory, because Redis is not in the cluster until Session 9. `describe` was practiced on a `kube-system` pod, and `logs` and `exec` on the `api` pod. Controllers and kube-proxy were introduced by name and job; their sessions are 8 and 9.
- **Learn:** The parts: API server, etcd, scheduler, controllers, kubelet, kube-proxy. The one idea: you declare the state you want, and controllers keep working toward it.
- **Build:** Tour the control-plane pods in `kube-system`. Practice the core verbs: `get`, `describe`, `logs`, `exec`, `explain`, `apply`, `delete`. Load your `api` image into the cluster and write your first Pod manifest using `kubectl explain pod.spec`.
- **Break it:** Delete the pod. Nothing brings it back. Work out why.
- **ECS:** The control plane is the part of ECS you never see. A node is a container instance, the kubelet is the ECS agent, and a Pod is a task. A bare Pod is `run-task`, not a service.
- **Done when:** You can name each component and its job, and write a minimal Pod manifest on your own, with notes open.

## Session 7 · Thu Dec 10 · Pods in depth (done)

- **Changed on the day:** The second container is `nginx`, named `web`. Restart policy was seen through the restarts in Break it and was not set as a field. For a command that exits at once, `logs --previous` had nothing to return and plain `logs` showed the run.
- **Learn:** A pod is one network namespace shared by its containers. Labels and selectors. Restart policy. Requests and limits.
- **Build:** Add a second container to the pod and prove with week 1's tools that both share one IP and `localhost`. Add labels and query with `-l`. Set requests and limits and read them back with `describe`.
- **Break it:** A bad image tag (ImagePullBackOff), a command that exits (CrashLoopBackOff), and a limit that is too low (OOMKilled). Read each from `describe` and `logs --previous`.
- **ECS:** A multi-container task sharing one ENI. `memoryReservation` and `memory` are request and limit. Where it breaks: Kubernetes restarts the container in place, while ECS replaces the whole task.
- **Done when:** You can identify those three failures from `kubectl get pods` alone and say where to look next.

## Session 8 · Fri Dec 11 · Deployments (done)

- **Changed on the day:** Run in three sittings. The rollout used the existing `api:v1` image with no new build, so `/hits` on `v1` waits for Redis in Session 9. The Deployment keeps both containers and the resource settings from Session 7.
- **Learn:** A Deployment owns ReplicaSets, and a ReplicaSet owns Pods. Self-healing, rolling updates, rollback.
- **Build:** Write a Deployment for `api` with 3 replicas. Delete a pod and watch the replacement. Scale it. Build `api` v1, roll it out, watch `rollout status`, look at the ReplicaSets, and `rollout undo`.
- **Break it:** Roll out an image tag that doesn't exist. Watch the rollout stall while the old pods keep serving. Recover.
- **ECS:** A Deployment is an ECS service: desired count plus rolling deploys. The pod template is the task definition, but its versions live inside the Deployment's ReplicaSets, not as separate revisions.
- **Done when:** You can write a Deployment on your own, with notes open, and explain how the selector and the template labels must match.

## Session 9 · Mon Dec 14 · Services and DNS (done)

- **Changed on the day:** Run in three sittings. The `api` Service came first and Redis second. The Redis Service is named `hitcount`, the name `api:v1` already looks up, so no image was rebuilt. Calls were made from the `web` container of an `api` pod in place of a throwaway pod. The NodePort was reached from the Colima VM at the node's address; reaching it from the Mac is left for `web` in Session 10. A look at the `kube-dns` Service in front of CoreDNS was added.
- **Learn:** A Service is a stable virtual IP and DNS name in front of a changing set of pods, chosen by label. ClusterIP vs. NodePort. It works by port forwarding on every node, the same idea as `-p` in Session 4.
- **Build:** Deploy Redis (no storage yet) with a Service, and point `api` at it by name. Add a ClusterIP Service for `api` and curl it from a throwaway pod. Add a NodePort and reach it from the laptop.
- **Break it:** Change one character in the Service selector (no endpoints). Set the wrong `targetPort` (connection refused).
- **ECS:** Close to a Service Connect name plus a target group. Where it breaks: there is no load balancer anywhere, only forwarding rules on every node.
- **Done when:** You can explain everything between `curl api` in one pod and the response: DNS, virtual IP, forwarding, pod IP.

## Review · Dec 12–13 · 1 hour

A working session, not a test. In an empty directory, write a Pod and a Deployment and apply them, with `kubectl explain`, your notes, and this repository open, and talk through the choices with Claude along the way. Go through the open topics together. The Service joins this exercise after Session 9, which now follows this review.

Run on Sun Dec 13 in one sitting, in a scratch directory that was not kept. (done)

## Session 10 · Tue Dec 15 · Gate 2, then write web (done)

- **Changed on the day:** Run in two sittings. The gate's ten-question drill was the day's drill, asked in two halves. The faults were made in the cluster in two rounds, two and then three, and the files in `manifests/` were left as known-good copies. `web` is a Flask program on port 8000 behind a `ClusterIP` Service on port 80, viewed from the Mac with `kubectl port-forward`. `api` was rebuilt as `api:v2` so that `/hits` returns the number alone.
- **Gate (90 min):** Five faults in `api` + Redis: bad image tag, crash on start, selector mismatch, wrong `targetPort`, limit too low. You find, fix, and explain each.
- **Then (60 min):** Write `web`, a tiny page that calls `api` and shows the hit count, under 40 lines. Deploy it with a Deployment and a Service written on your own, with notes open.
- **Done when:** The gate is passed and `web` shows a count that goes up.

## Drill set

- The four top-level fields of every manifest.
- What does each control-plane component do?
- Pod vs. ReplicaSet vs. Deployment.
- Commands: logs from the previous container, describe, exec, scale, rollout status, rollout undo, get as YAML, explain a field.
- ImagePullBackOff, CrashLoopBackOff, OOMKilled: what each means and where to look first.
- How does a Service find its pods? What does "no endpoints" tell you?
- The full DNS name of Service `api` in namespace `default`.
- `port` vs. `targetPort` vs. `nodePort`.
