# Week 4: operate it

Sessions 16–20, Dec 23 – Jan 3. Dec 24–25 are off. Session 18 (Helm) runs ahead of Session 17. Session 18 and the review were planned for Dec 26 and Dec 27 and both ran on Mon Dec 28. Dec 29 is off, and Session 17 follows on Wed Dec 30. Session 19 is split, with EKS on paper on Thu Dec 31 and the capstone rehearsal on Sat Jan 2, and the capstone was moved to Sun Jan 3.

Nothing new gets added to the app this week. You learn to debug it, change it safely, and rebuild it from nothing.

## Session 16 · Wed Dec 23 · A debugging method (done)

- **Changed on the day:** The runbook was started by the learner and then rewritten by Claude at the learner's request, from the failures met in Sessions 6 to 15. It was tested in Break it, and three places where it fell short were fixed. `kubectl debug` was used on a `web` pod, whose image has no `curl`, with the nginx image. The three faults were a low memory limit, a liveness probe on the wrong port, and a Service selector that matched no pod.
- **Learn:** One fixed order: `get` → `describe` → events → `logs` (and `--previous`) → `exec` or `debug` → endpoints. Work outward from the symptom and never guess.
- **Build:** Write `RUNBOOK.md`, one page. For each of the seven finish-line failures: the symptom, the first command, the usual causes. You write it; Claude only pokes holes. Then use `kubectl debug` on a pod whose image has no shell.
- **Break it:** Claude injects three faults and you work from the runbook alone. Fix the runbook wherever it let you down.
- **ECS:** `describe` and events are service events plus a stopped task's `stoppedReason`. `kubectl exec` is ECS Exec. Logs come from the node, not from CloudWatch.
- **Done when:** The runbook got you through three faults without improvising.

## Session 18 · Mon Dec 28 · Helm basics (slack) (done)

- **Changed on the day:** Ran on Mon Dec 28, two days after its planned date. The chart for `api` took its Deployment and Service from `manifests/`, with the release name in the object names and in the `app` label, so that it installs beside the running app. A server-side dry run of the render was added as a check before the install, and it found a node port that was already in use. Break it grew to three values: one caught by `helm lint` and `helm template`, one by the API server, and one by the kubelet, followed by a `helm rollback`.
- **Changed on Dec 8:** Moved to Sat Dec 26, ahead of Session 17. It builds only on Deployments and Services.
- **Learn:** A chart is templated manifests plus values. A release is one installed copy. Helm adds no new kinds of object; it renders YAML you can already read.
- **Build:** Run `helm template` on a public Redis chart and find the objects you know in the output. Install it, change a value, `helm upgrade`, `helm rollback`. Then write a minimal chart for `api`: a Deployment and a Service, with image tag and replica count as values.
- **Break it:** Pass a value that renders invalid YAML, and catch it with `helm lint` and `helm template` before it reaches the cluster.
- **ECS:** No equivalent. The closest thing you know is a Terraform module: inputs go in, resources come out, with release history in place of state.
- **Done when:** You can read a rendered chart and say what each object is for.

## Review · Mon Dec 28 · 2 hours (done)

- **Changed on the day:** Ran on Mon Dec 28, after Session 18. The ten questions were worked as scenarios, most of them drawn from what the capstone asks for.

A working session, not a test. Reread `RUNBOOK.md`, then talk through ten questions from any week with Claude, with the runbook and your notes open.

## Session 17 · Wed Dec 30 · Rollouts and scaling

- **Learn:** `maxSurge` and `maxUnavailable`. How readiness gates a rollout. The HorizontalPodAutoscaler in one picture.
- **Build:** Tune the strategy on `api` and roll out under a `curl` loop; the target is zero failed requests. Roll out a version that fails readiness, watch it stall, and roll back. Enable metrics-server, read `kubectl top`, add a CPU-based HPA, and trigger it with load.
- **Break it:** Set `maxUnavailable: 100%` and count the dropped requests. Remove the CPU request and watch the HPA target go `<unknown>`.
- **ECS:** `minimumHealthyPercent` and `maximumPercent` are these two knobs. The HPA is target-tracking auto scaling. Where it breaks: a stalled rollout is like a tripped deployment circuit breaker, but Kubernetes does not roll back on its own.
- **Done when:** You can do a rollout with zero dropped requests, and a rollback, on your own with notes open.

## Session 19 · Thu Dec 31 and Sat Jan 2 · EKS on paper; capstone rehearsal (slack)

- **Changed on Dec 28:** Split in two. The Learn hour is on Thu Dec 31, and the rehearsal hour is on Sat Jan 2, the day before the capstone.
- **Learn (60 min, nothing to build):** What EKS runs for you and what stays yours. The VPC CNI gives a pod a VPC address, like `awsvpc`. The AWS Load Balancer Controller turns an Ingress into an ALB. Pod Identity is the task role. The EBS CSI driver turns a PVC into an EBS volume. Node choices: managed node groups, Fargate, Auto Mode. You fill in an ECS → Kubernetes → EKS table, with notes open.
- **Rehearsal (60 min, Sat Jan 2):** Delete the cluster and rebuild the app from an empty directory with notes open. Write down every place you had to look something up, and add anything missing to your notes so it is quick to find tomorrow.
- **Done when:** The table is filled in, and everything on the lookup list is in your notes.

## Session 20 · Sun Jan 3 · Capstone

- **Part 1 (75 min):** Empty cluster, empty directory, notes open. As in the gates, `kubectl explain`, `--help`, your notes, and this repository are allowed, web search is not, and you can ask Claude for a nudge. Deploy `web`, `api`, and Redis with a ConfigMap, a Secret, probes, a PVC, and an Ingress. Roll out a new `api` version and roll it back.
- **Part 2 (30 min):** Claude injects five faults. You find, fix, and explain each.
- **Part 3 (15 min):** Retro. Pick what comes next from the after-day-30 list.
- **Pass:** The app serves through the Ingress, and at least 4 of 5 faults are fixed with the cause explained.

## Drill set

- The debugging order, start to finish.
- For each of the seven failures: the first command you run.
- `maxSurge` vs. `maxUnavailable`.
- What stops a bad rollout from taking down the old pods?
- Why does an HPA show `<unknown>`?
- Helm: chart vs. release vs. values. How do you see what a chart will create before installing it?
- ECS → Kubernetes: task, task definition, service, target group, listener rule, task role.
