# Week 3: config, health, storage, ingress

Sessions 11–15, Dec 16–22. Each date is one working day later than first planned. The weekend review now falls before Session 14.

The app runs. This week it gets everything a real workload needs, one piece per session.

## Session 11 · Wed Dec 16 · ConfigMaps and Secrets (done)

- **Changed on the day:** Run in several sittings. The greeting was delivered both ways, as a variable and as a file from the ConfigMap mounted at `/config`, so that one change could be compared inside one running container. `api` was rebuilt as `api:v3` and then `api:v4`, and a `/greeting` route was added that reads the mounted file. The Secret was written with `stringData` and read back in base64. Redis takes its password through `args` and `$(REDIS_PASSWORD)`.
- **Learn:** Config lives outside the image. It arrives as environment variables or as mounted files. A Secret is base64, not encryption. Environment variables need a pod restart to change; mounted files update in place.
- **Build:** Move `api`'s Redis address and a greeting into a ConfigMap. Put a Redis password in a Secret and use it in both Redis and `api`. Mount one value as a file. Apply a change with `rollout restart`.
- **Break it:** Reference a key that doesn't exist (CreateContainerConfigError) and read the cause from `describe`.
- **ECS:** `environment` and `secrets` in the container definition. Where it breaks: a Kubernetes Secret is stored inside the cluster, not in Secrets Manager or SSM.
- **Done when:** For any config change, you can say whether running pods will see it, and why.

## Session 12 · Thu Dec 17 · Probes (done)

- **Changed on the day:** `web` has both probes on `/healthz`, port 8000. Break it used `web`: readiness on a path that does not exist covered both the not-Ready pod and the rollout that waits, and liveness on port 80 gave the restart loop. The empty `Endpoints` line was seen in Build, when Redis was scaled to 0 and the `api` pods left the Service. `api` was rebuilt as `api:v5`.
- **Learn:** Readiness decides whether a pod gets traffic. Liveness decides whether it gets restarted. Startup holds the other two off while the app boots. A wrong liveness probe does real damage.
- **Build:** Add `/readyz` to `api`, failing when Redis is unreachable. Add readiness and liveness probes to `api` and `web`. Stop Redis and watch `api` leave the Service endpoints without restarting.
- **Break it:** Liveness on the wrong port (restart loop). Readiness on the wrong path (Running, 0/1 Ready, empty Service). Roll out a version that fails readiness and watch the rollout wait.
- **ECS:** Readiness is the ALB target health check. Liveness is the container `healthCheck`. Startup is `startPeriod` or the health check grace period.
- **Done when:** Given "restarts climbing" or "0/1 Ready", you can name the probe responsible.

## Session 13 · Fri Dec 18 · Storage (done)

- **Changed on the day:** Run in two sittings, on Dec 18 and Dec 19. The loss of Redis's data was taken from the three times the count had restarted earlier in the week. When the StatefulSet replaced the Deployment, the Deployment was deleted and its file removed, and the first claim was then deleted to show its volume going with it. Break it used a scratch claim and a scratch pod in `/tmp`, asking for a class named `fast`.
- **Learn:** A container's filesystem dies with it. A PersistentVolumeClaim asks for storage, and a StorageClass provisions it. A StatefulSet gives each replica a stable name and its own claim.
- **Build:** Prove Redis loses its data when the pod is deleted. Add a PVC, mount it, and prove the data survives. Then convert Redis to a one-replica StatefulSet with a `volumeClaimTemplate`.
- **Break it:** Ask for a StorageClass that doesn't exist. The PVC stays Pending, so the pod stays Pending. Read the chain from `describe`.
- **ECS:** An EBS or EFS volume in a task definition. Where it breaks: the claim is its own object with its own lifecycle, and it outlives the pod.
- **Done when:** You can explain Pod → PVC → PV → StorageClass, and say what survives deleting the pod, the StatefulSet, and the PVC.

## Session 14 · Mon Dec 21 · Ingress (done)

- **Changed on the day:** The rules send `/` to `web`, and `/hits` and `/greeting` to `api`, in place of an `/api` prefix, because the controller passes paths through unchanged and rewriting them is outside this plan. The controller was reached from the laptop with `kubectl port-forward` to its Service. The controller's 404 was met first by accident, when the file held one rule. The 502 appeared only after a `web` pod was replaced, because the controller works from its own copy of a Service's endpoints.
- **Learn:** An Ingress is a set of HTTP routing rules. An ingress controller is the proxy that carries them out.
- **Build:** Enable minikube's `ingress` addon. Write an Ingress that sends `/` to `web` and `/api` to `api`. Trace one request from the laptop through the controller pod, the Service, and the pod, reading the logs at each hop.
- **Break it:** A path with no rule (404), a wrong `targetPort` (502), and a Service with no ready pods (503). Learn to tell them apart.
- **ECS:** ALB listener rules and target groups. Where it breaks: the load balancer here is a pod running in your own cluster.
- **Done when:** You can trace the full path and say which hop produces a 404, a 502, or a 503.

The addon runs ingress-nginx, which its maintainers retired in March 2026. It is fine for learning the Ingress API, which has not changed. The successor, Gateway API, is on the after-day-30 list.

## Review · Dec 19–20 · 2 hours (done)

Changed on the day: run in two short sittings. The manifest set was written on Dec 19 in a scratch directory under `review-` names, reusing the existing Secret, and checked piece by piece with a server-side dry run. Dec 20 covered the remaining open topics and a round of gate practice: a symptom, then the first command and the place to read.

A working session, not a test. Write the full manifest set for `api`, with `kubectl explain`, your notes, and this repository open: a Deployment with config from a ConfigMap and a Secret, both probes, and a Service. Talk through the choices with Claude along the way, and go through the open topics together.

## Session 15 · Tue Dec 22 · Gate 3 (done)

- **Changed on the day:** The gate's ten-question drill was the day's drill, asked in two halves. The faults were made in the cluster in two rounds, two and then three, and the files in `manifests/` were left as known-good copies. The Pending claim was a new one, `web-cache`, on a volume added to `web`, so that Redis's claim and its data were left alone. Putting the manifests in order meant removing `api-pod.yaml`. The rebuild also needed the `ingress` addon and the two images set up again by hand, because the manifests do not carry them.
- **Gate (90 min):** The full stack (`web`, `api`, Redis, Ingress) with five faults from weeks 2 and 3: missing Secret key, failing readiness probe, Pending PVC, wrong `targetPort`, Ingress pointing at the wrong Service. You find, fix, and explain each.
- **Then (30 min):** Put every manifest in order under `manifests/`. Delete the cluster and bring the whole app back with one `kubectl apply -f manifests/`.
- **Done when:** The gate is passed and the app comes back from a single command.

## Drill set

- Environment variable vs. mounted file: which one updates in a running pod?
- Why is a Secret not secret?
- The three probes, and what a failure of each one causes.
- "0/1 Ready" vs. "restarts climbing": what does each point to?
- A PVC is Pending. Where do you look?
- What survives deleting a pod? A StatefulSet? A PVC?
- Ingress vs. ingress controller.
- 404 vs. 502 vs. 503 from the ingress.
- What does CreateContainerConfigError mean?
