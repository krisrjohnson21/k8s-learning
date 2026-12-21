# Progress

## Topics to revisit

A topic is added when a drill or a gate shows it needs another pass. It comes off the list once it has been answered correctly in two separate sessions.

- **The storage chain, and what survives each delete.** A pod names a claim (PVC), the claim is bound to a volume (PV), and the volume was created by a StorageClass. The claim is an object of its own. Deleting a pod leaves the claim and its data, whatever kind of controller owns the pod. Deleting a Deployment or a StatefulSet leaves the claims too. Deleting the claim deletes its volume and the data on it, because the `standard` class has the reclaim policy `Delete`. A StatefulSet adds a stable, numbered pod name and one claim for each pod from `volumeClaimTemplates`, so a replaced pod gets its own claim back. From Session 13. Added Dec 19. Asked on Dec 20 and kept at 0 of 2. Correct on Dec 21. 1 of 2.
- **What a claim does compared with what a StatefulSet adds.** The claim holds the data: anything written to a mounted claim survives a replaced pod, under a Deployment as well as under a StatefulSet. A StatefulSet adds two things for workloads with more than one replica: a stable, numbered name for each pod, and a claim of its own for each pod, made from `volumeClaimTemplates` and given back to the pod of the same name when it is replaced. Added Dec 21. 0 of 2.
- **Reading `READY`, `STATUS`, and `RESTARTS` together before running anything.** `READY` counts the containers in one pod that are ready, so `1/2` is one pod with one of its two containers not ready. `Running` with no restarts and not Ready points at a readiness probe. Restarts climbing point at a program that exits or a liveness probe that fails, and `CrashLoopBackOff` shows in `STATUS` between restarts. `Pending`, `ImagePullBackOff`, and `CreateContainerConfigError` are pods whose container never started, so the `Events` list holds the cause and there are no logs. The names line up with the columns: readiness shows in `READY`, and a liveness failure shows in `RESTARTS`. Added Dec 20. Asked on Dec 21. 0 of 2.
- **The hops of a request through the Ingress, in order.** A request from the laptop reaches the ingress controller pod first. The controller finds the matching rule in the Ingress, where the longest matching path wins, and sends the request straight to one pod of the Service that the rule names, on that Service's `targetPort`. For `/` that is a `web` pod, which calls `api` by name; the `api` pod asks Redis through `hitcount`; and `redis-0` answers. The reply travels back the same way. For `/hits` and `/greeting` the controller sends the request to an `api` pod directly. Each hop logs the request, and the first address on a log line is the caller. Added Dec 21. 0 of 2.
- **Which hop answered: what a 404, a 502, and a 503 each mean.** A 404 page with the `nginx` footer comes from the ingress controller and means that no rule matched the path. A 404 in the program's own style means that a rule matched and the program has no such route. A 502 comes from the controller and means that it had a pod's address and could not connect to it, as with a wrong `targetPort`. A 503 comes from the controller and means that the Service has no ready pods. A 500 comes from a program that failed while handling the request, and its logs say why. Added Dec 21. 0 of 2.

Completed:

- Dec 2: two PIDs for one process; a container is not a separate machine; the UTS and mount namespaces.
- Dec 3: the PID namespace.
- Dec 5: finding why a container stopped (`docker inspect`, the `State` block, `OOMKilled`).
- Dec 6: a rebuilt image needs a new container; what the image, Docker, and the kernel each contribute.
- Dec 7: `0.0.0.0` compared with `127.0.0.1`.
- Dec 8: what `localhost` refers to; published ports compared with traffic between containers on one network.
- Dec 9: read before replacing; nodes, pods, and containers.
- Dec 10: who enforces a memory limit.
- Dec 11: the `api` pod compared with the API server.
- Dec 13: what the containers in a pod share.
- Dec 15: labels, the tag and the search; where a container learns which DNS server to ask, which continues inside "CoreDNS compared with kube-proxy".
- Dec 16: `CrashLoopBackOff` compared with `ImagePullBackOff`.
- Dec 17: a failed lookup compared with a failed connection.
- Dec 18: getting a pod's logs; CoreDNS compared with kube-proxy; which port a caller uses, `port` compared with `targetPort`, including the port a probe uses.
- Dec 19: a Service's `Endpoints` line, and whose selector fills it; environment variable compared with mounted file.
- Dec 20: where `kubectl describe pod` states a failure, the `Events` list; the six parts of a cluster and the order they act in.
- Dec 21: readiness compared with liveness; where a field sits in a manifest, using the server's error message to find the right level.

## Gates

| Gate | Planned | Taken | Faults | Drill | Result |
|---|---|---|---|---|---|
| 1 | Mon Dec 7 | Dec 7 and Dec 8 | 5 of 5 found, explained, and fixed on the second attempt | 8 of 10 | Passed |
| 2 | Tue Dec 15 | Dec 15 | 5 of 5 found, explained, and fixed, in two rounds | 9 of 10 | Passed |
| 3 | Tue Dec 22 | | | | |
| Capstone | Wed Dec 30 | | | | |

## Session log

Newest first. Three lines per session: what is solid, what to revisit, and what comes next.

### Session 14 · Mon Dec 21 · Ingress

- **Solid:** The ingress controller as the counterpart of an ECS load balancer, and the Ingress as the counterpart of its listener rules. An Ingress with three path rules was written, and one request was followed from the laptop through the controller, `web`, `api`, and Redis in the log of each hop. Opening drill: 4 of 5.
- **Revisit:** The hops of a request through the Ingress, in order. Which hop answered, and what a 404, a 502, and a 503 each mean. Reading `READY`, `STATUS`, and `RESTARTS` together. What a claim does compared with what a StatefulSet adds.
- **Next:** Gate 3 on Tue Dec 22, opening with a short walk through the hops.

Build notes: the `ingress` addon installed the nginx ingress controller in the namespace `ingress-nginx`, with the class `nginx` as the default. `manifests/ingress.yaml` is an Ingress named `app` with `ingressClassName: nginx` and one rule with no host: `/` goes to the Service `web` on port 80, and `/hits` and `/greeting` go to the Service `api` on port 8080, all with `pathType: Prefix`. The controller passes the path through unchanged, so the paths are ones the programs already serve. A backend names a Service and that Service's `port`. From the laptop the controller is reached with `kubectl port-forward -n ingress-nginx service/ingress-nginx-controller 8080:80`.

Seen along the way: a `rules` entry written without its dash was rejected with "cannot unmarshal object ... of type []v1.IngressRule", where `[]` means that a list is expected. A `host` on a rule limits it to requests for that host name. Three path entries written without dashes were read as one entry with repeated keys, of which YAML keeps the last, so the file was valid and held one rule; `kubectl describe ingress` shows the rules the cluster holds. The controller's log line for a request names the rule's Service and the pod it chose, such as `[default-web-80] 10.244.0.63:8000`, and the `web` and `api` log lines each begin with their caller's address. The controller sends requests straight to pods from its own copy of each Service's endpoints. A change to `targetPort` alone left that copy unchanged, so the page still loaded through the Ingress while a call through the Service failed with exit code 7; the copy was refreshed when a `web` pod was replaced. Three things carry the names `nginx` or `web`: the ingress controller, the Deployment `web`, and the nginx container named `web` inside each `api` pod, which is not in the path of these requests. `-n` names a namespace, and `kubectl logs -l app=web` reads the logs of every pod with that label.

Break it: with only a `/greeting` rule in place, `/` and `/hits` returned the controller's 404, with the `nginx` footer; `/nope` under a `/` rule returned the `web` program's own 404. With `targetPort` 8001 on the Service `web` and the controller's copy refreshed, the page was a 502 and the controller logged `connect() failed (111: Connection refused) while connecting to upstream`. With `web` scaled to 0 the page was a 503. All three came from the controller.

In the drill, readiness compared with liveness and field placement came off the revisit list, the storage chain reached 1 of 2, and "what a claim does compared with what a StatefulSet adds" was added. Two topics were added at the log.

### Weekend review · Dec 19–20

- **Solid:** Writing manifests and laying out YAML. The manifest set for `api` was written again in an empty directory: a ConfigMap, a Deployment with config from the ConfigMap and the Secret and with both probes, and a Service, each checked with a server-side dry run before it was applied.
- **Revisit:** Reading `READY`, `STATUS`, and `RESTARTS` together before running anything. The storage chain, and what survives each delete. Readiness compared with liveness. Where a field sits in a manifest.
- **Next:** Session 14 on Mon Dec 21: Ingress. Gate 3 follows on Tue Dec 22.

First sitting, Dec 19, with notes, `kubectl explain`, and the repository open: The manifest set for `api` was written again in an empty scratch directory under `review-` names: a ConfigMap, a Deployment with two `env` entries (one from the ConfigMap and one from the existing Secret), a readiness probe and a liveness probe, and a Service. Each file was checked with `kubectl apply --dry-run=server` before review, and two were corrected from its error message. Applied with `kubectl apply -f` on the directory, the Service listed two endpoints and `/hits` carried on from the main app's count, because both Deployments use the same Redis.

Second sitting, Dec 20: the open topics not reached on the first day, and then a round of gate practice in which a symptom was given and the first command and the place to read were named. The four symptoms were `CreateContainerConfigError`; three pods `Running`, not Ready, with no restarts; a `Pending` pod, followed through `kubectl get pvc` and `kubectl describe pvc`; and every pod Ready with a `curl` that exits with code 7, read from the `Endpoints` line of `kubectl describe service`. Over the two days four topics came off the revisit list, and one was added.

### Session 13 · Fri Dec 18 and Sat Dec 19 · Storage

- **Solid:** Keeping state outside the workload that uses it, an idea that carried over from ECS tasks backed by a managed database. Redis's data was moved onto a claim and then into a StatefulSet with a claim template, and the count was carried across a deleted pod and a deleted StatefulSet. Opening drill: 4 of 5.
- **Revisit:** The storage chain, and what survives deleting the pod, the StatefulSet, and the claim. Where a field sits in a manifest: using the server's error message to find the right level. Readiness compared with liveness.
- **Next:** The weekend review on Dec 19–20 (2 hours), a working session with notes open, begun on Dec 19. Then Session 14 on Mon Dec 21: Ingress.

Build notes: a claim named `redis-data` (1Gi, `ReadWriteOnce`, no class named) was bound at once to a volume that the default StorageClass, `standard`, created for it, and the Redis Deployment mounted it at `/data`, where Redis saves `dump.rdb`. With the count at 5 the Redis pod was deleted, and the next call returned 6. Redis then became `manifests/redis-statefulset.yaml`: a StatefulSet named `redis` with `serviceName: hitcount`, the same container, and a `volumeClaimTemplates` entry named `data`, which the container's `volumeMounts` entry refers to by name. The Deployment was deleted first and its file removed, along with the file for the first claim. The StatefulSet's pod is `redis-0` and its claim is `data-redis-0`.

Seen along the way: the new claim started empty, so the count began again at 1 while the earlier count stayed in `redis-data`. A deleted `redis-0` came back under the same name with the same claim, and the count went from 5 to 6. Deleting the StatefulSet left both claims `Bound`, and after it was applied again the count was 7. Deleting the claim `redis-data` removed its volume from `kubectl get pv`. In `kubectl get pvc` and `kubectl get pv`, the claim's `VOLUME` column and the volume's `CLAIM` column show which belongs to which, and the `STORAGECLASS` column names what created the volume. The lines `GET /healthz` and `GET /readyz` in the `api` logs are the kubelet's probes arriving every 10 seconds.

Break it: a scratch claim with `storageClassName: fast`, a class that does not exist, was accepted by the server and stayed `Pending`, with the event `storageclass.storage.k8s.io "fast" not found`. A scratch pod that mounted it stayed `Pending` too, with the scheduler's event `pod has unbound immediate PersistentVolumeClaims`: no node is chosen for a pod whose claim is not bound. Both were deleted afterwards.

The session ran in two sittings, on Dec 18 and Dec 19. In the drill, four topics came off the revisit list, and the six parts stayed for one more session. Two topics were added at the log.

### Session 12 · Thu Dec 17 · Probes

- **Solid:** Readiness and liveness probes as a concept: what each one checks and what a failure of each causes, tied to ECS health checks. Both were added to `api` and `web`, and each kind of failure was produced and read on running pods. Opening drill: 4 of 5.
- **Revisit:** Readiness compared with liveness: what a failure of each causes, and which one may check a dependency. Which port a probe uses: the container's, not the Service's. The six parts of a cluster, and the order they act in.
- **Next:** Session 13 on Fri Dec 18: Storage.

Build notes: `app/api/api.py` has a `/readyz` route that pings Redis and answers 503 when Redis cannot be reached, while `/healthz` answers without touching Redis. The image is `api:v5`. In `manifests/api-deployment.yaml` the `api` container has a `readinessProbe` on `/readyz` and a `livenessProbe` on `/healthz`, both `httpGet` on port 8080. In `manifests/web-deployment.yaml` the `web` container has both probes on `/healthz`, port 8000. The timing fields were left at their defaults: a check every 10 seconds, a 1-second timeout, 3 failures in a row to fail, and 1 success to pass, so a pod is marked not Ready after about 30 seconds.

Seen along the way: with Redis scaled to 0, the three `api` pods went to `1/2` after about half a minute, stayed `Running` with no restarts, and left the `api` Service's `Endpoints` line empty. The events read `Readiness probe failed ... context deadline exceeded`, because `/readyz` was still waiting on Redis when the 1-second timeout ran out. Re-applying `manifests/redis-deployment.yaml` printed `configured` and restored the replica count, and the same pods returned to `2/2` on their first passing check. A probe fails in three ways: `connection refused` when nothing listens on the port, `context deadline exceeded` when no answer arrives in time, and `statuscode` 404 or 503 when the program answers with a failing status. One `connection refused` at pod start is the first check arriving before the program is listening. `kubectl get pods -w` keeps running and prints a line each time a pod changes. The `z` in `/healthz` and `/readyz` is a naming convention that keeps health routes clear of application routes.

Break it: a readiness probe on a path that does not exist (`/nope`) gave a new `web` pod at `0/1`, `Running`, with no restarts and the event `HTTP probe failed with statuscode: 404`; the rollout waited and the old pods kept serving. A liveness probe on port 80, where nothing listens in the container, rolled out fully, because the new pods passed readiness, and then both `web` pods were restarted about once a minute, with the event `Liveness probe failed ... connection refused`. A rollout waits for readiness only.

In the drill, "a failed lookup compared with a failed connection" came off the revisit list and three topics reached 1 of 2. One topic was added at the log, along with a note on probe ports in the `port` and `targetPort` topic.

### Session 11 · Wed Dec 16 · ConfigMaps and Secrets

- **Solid:** Environment variables as the way a setting reaches a container, an idea that carried over from ECS's `environment` and `secrets`. The Redis address, a greeting, and a Redis password were moved out of the image into a ConfigMap and a Secret, and `api` reads them through `configMapKeyRef`, `secretKeyRef`, and a mounted directory. Opening drill: 5 of 5.
- **Revisit:** Environment variable compared with mounted file: which one a running pod sees change, and why. Where `kubectl describe pod` states a failure: the `Events` list. A Service's `Endpoints` line, and whose selector fills it.
- **Next:** Session 12 on Thu Dec 17: Probes.

Build notes: `manifests/api-configmap.yaml` is the ConfigMap `api-config` with the keys `REDIS_HOST` and `GREETING`. `manifests/redis-secret.yaml` is the Secret `redis-auth` with the key `REDIS_PASSWORD`, written under `stringData` with a practice value. In `manifests/api-deployment.yaml` the `api` container has three `env` entries, two with `configMapKeyRef` and one with `secretKeyRef`, and the ConfigMap is also mounted at `/config` through a `volumes` entry on the pod and a `volumeMounts` entry on the container. In `manifests/redis-deployment.yaml` Redis takes the password through `args: ["--requirepass", "$(REDIS_PASSWORD)"]` and an `env` entry of its own. `app/api/api.py` reads `REDIS_HOST` and `REDIS_PASSWORD` with `os.environ[...]`, which stops the program at start when a required setting is missing, and a new `/greeting` route reads `/config/GREETING` on each request. The image went from `api:v2` to `api:v3` and then `api:v4`.

Seen along the way: after the greeting was changed in the ConfigMap, a running container kept the old text in its variable until `kubectl rollout restart deployment/api`, while the file under `/config` changed within a minute with no restart. `/greeting` answered with the old and the new text in turn while the kubelet updated the three pods one after another. The kubelet rewrites a mounted file from outside the process, and a program sees the new content only when it reads the file again. A Secret read back with `kubectl get secret -o yaml` showed the value in base64 under `data`, decoded with `base64 -d`, and in plain text in the `last-applied-configuration` annotation that `kubectl apply` keeps; `kubectl describe secret` shows only its size. While Redis required a password that `api` did not yet send, `/hits` returned a 500 and the `api` logs named the cause, `redis.exceptions.AuthenticationError`. With no `-c`, `kubectl logs POD` picks the pod's first container. `$(REDIS_PASSWORD)` in `args` is left as literal text when the container has no variable of that name. The `web` image has no `curl`, so checks run from the nginx container of an `api` pod.

Break it: an `env` entry that named a key the ConfigMap does not have (`GREETNG`) gave a fourth `api` pod at `1/2` with the status `CreateContainerConfigError`. `kubectl logs` reported that the container was waiting to start, and the `Events` list of `describe pod` named the cause: "couldn't find key GREETNG in ConfigMap default/api-config". The rollout waited and the three old pods kept serving. Restoring the key made the pod template match the earlier ReplicaSet again, so its pods were kept and the stuck pod was removed.

The session ran in several sittings on one day. In the drill, `CrashLoopBackOff` compared with `ImagePullBackOff` came off the revisit list, three topics reached 1 of 2, and the selector topic was kept for two more passes. Two topics were added during the session.

### Session 10 · Tue Dec 15 · Gate 2, then `web`

- **Solid:** Working with `kubectl`: applying manifests, and reading `describe` output to find a cause. Gate 2 was passed, with 5 of 5 faults found, explained, and fixed, and 9 of 10 on the drill. A Deployment and a Service for `web` were written with notes open and accepted as first written.
- **Revisit:** Getting a pod's logs with `kubectl logs`. CoreDNS compared with kube-proxy. Which port a caller uses: `port` compared with `targetPort`.
- **Next:** Session 11 on Wed Dec 16: ConfigMaps and Secrets.

Gate notes: the faults were made in the cluster only, in two rounds, so the files in `manifests/` stayed as known-good copies and a fix was a `kubectl apply` of the unchanged file. The three checks were `kubectl get pods`, `/healthz`, and `/hits`, the last two called from the nginx container of an `api` pod. Round 1: the `web` container's image was `nginx:latst`, which showed as a fourth `api` pod at `1/2 ImagePullBackOff` with the image path named in the events of `describe pod`, while the three old pods kept serving; and the `hitcount` Service's selector was `app: reddis`, which showed as `ok` from `/healthz` and a 500 from `/hits`, because only `/hits` calls Redis, with an empty `Endpoints` line and a `Selector` line that differed from the pod's `app=redis` label. Round 2: the `api` container's memory limit was 16Mi (`OOMKilled`, exit code 137, and `Limits` in `describe pod`); a `command` on the `redis` container named a config file that is not in the image (`Error`, exit code 1, the line "Fatal error, can't open config file" in `kubectl logs`, and the `Command` lines in `describe pod`); and the `api` Service's `targetPort` was 8081 (curl exit code 7, and endpoints ending `:8081`).

Seen along the way: a container that starts and then exits does not stall a rollout the way a missing image does. With no probe, the new pod counts as ready for a moment each time its container starts, so old pods are removed; probes are Session 12. A pod's name carries its ReplicaSet's name, which shows which version of the template it came from. With `curl -s`, a failure shows only as `command terminated with exit code N`. An `Unauthorized` warning from the endpoint-slice controller appeared in a Service's events after the laptop had been idle, and was not part of the gate.

`web` notes: `app/web/web.py` is a Flask program that listens on 8000 and, for `/`, calls `http://api:8080/hits` and returns a sentence with the count. `app/web/Dockerfile` follows the one for `api`, and the image is `web:v0`, loaded into the node with `minikube image load`. `manifests/web-deployment.yaml` runs 2 replicas with the label `app: web`, and `manifests/web-service.yaml` is a `ClusterIP` Service on port 80 with `targetPort` 8000. `/hits` in `api.py` now returns the number alone. A rebuild under the existing tag `api:v1` would have left `kubectl apply` printing `unchanged` with no pod replaced, so the image was built as `api:v2`, loaded, set in `manifests/api-deployment.yaml`, and rolled out, with `kubectl rollout status` to wait for it. `kubectl port-forward service/web 8000:80` holds port 8000 on the Mac and passes each connection to one of the Service's pods; the page at `http://localhost:8000` showed the count rising on each refresh. The nginx container named `web` inside the `api` pods stays as the place to run `curl` from.

The session ran in two sittings and took about 100 of the budgeted 150 minutes: 66 for the gate and 27 for `web`. In the drill, "labels: the tag and the search" came off the revisit list, four topics reached 1 of 2, and three were added.

### Session 9 · Mon Dec 14 · Services and DNS

- **Solid:** A Service as one stable address in front of a changing set of pods: the pods can be replaced without callers noticing, and connections are spread across them. The path of `curl api:8080` from one pod to another: CoreDNS answers the name with the Service's address, the forwarding rule that kube-proxy wrote changes the destination to a pod address, and the program in that pod answers. Opening drill: 5 of 5, three of them after a follow-up.
- **Revisit:** Reading a Service's `Endpoints` line: empty compared with the wrong port. `CrashLoopBackOff` compared with `ImagePullBackOff`. A failed lookup compared with a failed connection. The order in which the six parts act when a Deployment is applied.
- **Next:** Session 10 on Tue Dec 15: Gate 2, then write `web`.

Lab notes: three new files. `manifests/api-service.yaml` is the Service `api`: selector `app: api`, `port` 8080 to `targetPort` 8080, and type `NodePort` with `nodePort` 30080. `manifests/redis-deployment.yaml` is the Deployment `redis`: one replica of `redis:8` with the label `app: redis`. `manifests/redis-service.yaml` is the Service `hitcount`: selector `app: redis`, port 6379. It is named `hitcount` because that is the name `api:v1` looks up, on line 5 of `app/api/api.py`; a Service's name is for its callers and its selector is for finding pods, and the two need not match. `manifests/api-deployment.yaml` now runs `api:v1`. A Service's selector is a plain label under `spec.selector`, with no `matchLabels`. A Pod and a Service are `v1`, and a Deployment is `apps/v1`.

Commands and what they showed: a deleted pod's replacement has a new name and a new address, which is the problem a Service solves. `kubectl get services` shows each Service's `CLUSTER-IP`, and `kubectl describe service NAME` shows `Selector`, `IP`, `Port`, `TargetPort`, and `Endpoints`, the address of each pod the selector finds paired with the `targetPort`. Pod addresses in this cluster start with `10.244.`, and Service addresses do not. From a pod, `getent hosts api` prints the Service's address and its full name, `api.default.svc.cluster.local`. `kubectl get services -n kube-system` shows that `10.96.0.10`, the `nameserver` in every pod, is the address of the Service `kube-dns`, with the CoreDNS pod behind it. `kubectl exec deploy/api -c web -- …` picks one of the Deployment's pods. With `api:v0`, repeated calls to `api:8080/hits` returned counts from three separate counters, one per pod, with the pod chosen at random for each connection; with `api:v1` and Redis the count ran 1 to 6. The node port answers at the node's address from the Colima VM (`colima ssh -- curl -s 192.168.58.2:30080/hits`); the Mac cannot reach that address directly, because the node is a container inside the VM.

Break it: with the selector changed to `app: apii`, `kubectl apply` accepted the file, the `Endpoints` line was empty, and `curl` printed `(7) Failed to connect … Could not connect to server`, which is how curl 8.14 words a refused connection; the name still resolved. With `targetPort: 8081` the endpoints read `…:8081` and `curl` printed the same message. The `Endpoints` line tells the two apart. `kubectl apply` prints `unchanged` when the cluster already matches the file and `configured` when something changed. The session ran in three sittings and took about three and a half hours. From Dec 15 a session is budgeted at 2.5 hours and a weekend review at about 2 hours. In the drill, "labels: the tag and the search" reached 1 of 2, and three topics were added to the revisit list.

### Review · Sun Dec 13

- **Solid:** Writing manifests. A two-container Pod and a three-replica Deployment were written in an empty scratch directory from `kubectl explain`, reviewed together, and applied. What the containers in a pod share: one IP address, one `localhost`, and one set of ports, with separate files from separate images.
- **Revisit:** Labels as a tag and a search: `template.metadata.labels` and `selector.matchLabels`. The six parts of a cluster, and where a pod's DNS server address leads (CoreDNS), stay on the list.
- **Next:** Session 9 on Mon Dec 14: Services and DNS.

Lab notes: the cluster had been stopped since Session 8. After `minikube start -p learn` the three pods had their Friday names and a 46-hour `AGE`, with one restart for each container, because the pod records stay in etcd and the kubelet starts their containers again. `RESTARTS` is the total across a pod's containers. `kubectl delete deployment api` removed the Deployment, its ReplicaSet, and its pods, and nothing was recreated, because no record asked for pods; `Terminating` is the kubelet stopping the containers. Review of `pod.yaml` added the label and the second container before it was applied, each found from what a command would show: `kubectl get pods -l app=api`, and the `READY` column. `kubectl get pods -o wide` shows one IP address for the two-container pod, and `kubectl get pods --show-labels` shows `app=api` on each pod next to a `pod-template-hash` label that the Deployment adds. In `web`, `/etc/resolv.conf` names `10.96.0.10`, which leads to CoreDNS and not to the node's own DNS server. A Deployment whose template label differs from its selector is refused by the API server with "`selector` does not match template `labels`", and the cluster is left unchanged. The Deployment left running is the same as `manifests/api-deployment.yaml`. "What the containers in a pod share" came off the revisit list.

### Session 8 · Fri Dec 11 · Deployments

- **Solid:** Rolling deployments. A Deployment keeps a set number of pods running and replaces a deleted one. It moves to a new image a few pods at a time through a new ReplicaSet, and keeps the previous ReplicaSet at 0 for rollback. A rollout of a tag that does not exist stalls with the old pods still serving. The idea carried over from ECS services. Opening drill: 5 of 5.
- **Revisit:** Labels and where they must match: a Deployment's `selector.matchLabels` and its `template.metadata.labels`.
- **Next:** The weekend review on Dec 12–13 (1 hour), a working session with notes open: write a Pod and a Deployment together in an empty directory, and go through the open topics. Then Session 9 on Mon Dec 14: Services and DNS.

Lab notes: `manifests/api-deployment.yaml` keeps 3 replicas of the two-container pod. A Deployment's `apiVersion` is `apps/v1`, the group and version that `kubectl explain deployment` prints, and it needs its own `metadata.name`. Names show the ownership chain: Deployment `api`, ReplicaSet `api-7ffc95c6fc`, pods `api-7ffc95c6fc-…`. `kubectl scale` and `kubectl rollout undo` change the cluster and not the file, so the next `kubectl apply` of the file wins; a change meant to last goes in the file, the same model as a Terraform configuration. Commands used: `kubectl get deployments`, `kubectl get replicasets`, `kubectl scale deployment api --replicas=5`, `kubectl rollout status deployment api`, and `kubectl rollout undo deployment api`. The rollout used the existing `api:v1` image, loaded into the node; its `/hits` needs Redis, which arrives in Session 9. The session ran in three sittings. In the drill, "the `api` pod compared with the API server" came off the revisit list.

### Session 7 · Thu Dec 10 · Pods in depth

- **Solid:** Manifests: a second container, a label, and `resources` with requests and limits, each added to `manifests/api-pod.yaml` and looked up with `kubectl explain`. Diagnosing a failing pod with the same few commands: `kubectl get pods` for the status, `kubectl describe pod` for the events and `Last State`, and `kubectl logs` for the program's own output. Opening drill: 5 of 5.
- **Revisit:** What the containers in a pod share: one IP address, one set of ports, and one `localhost`, with separate files.
- **Next:** Session 8 on Fri Dec 11: Deployments.

Lab notes: the pod runs two containers, `api` (`api:v0`) and `web` (`nginx`). `kubectl exec api -c web -- curl -s localhost:8080/healthz` prints `ok`, and from the node one pod address answers on 8080 and on 80. `kubectl get pods -l app=api` selects by label, and a selector that matches nothing prints "No resources found" without an error. Adding a container or changing `resources` needs `kubectl delete pod` and then `apply`; a label is applied in place. Break it covered three failures, each read from `get pods` and then `describe`: a tag that does not exist (`ErrImagePull`, then `ImagePullBackOff`, with the event naming the full image path that was tried), a command that exits (`Error`, then `CrashLoopBackOff`, `Exit Code: 1`), and a 16Mi memory limit on a program that needs about 32Mi (`OOMKilled`, `Exit Code: 137`). Exit code 1 means the program ended itself, and 137 means the kernel ended it. `READY 1/2` shows how many of the pod's containers are affected. For a container that exits at once, plain `kubectl logs` shows the last run; `--previous` is for a container that has restarted and is running again. In the drill, "who enforces a memory limit" came off the revisit list, and the DNS topic was kept on for another pass.

### Session 6 · Wed Dec 9 · Cluster anatomy and `kubectl`

- **Solid:** Writing a manifest: the four top-level fields (`apiVersion`, `kind`, `metadata`, `spec`) and a container's name, image, and ports, looked up with `kubectl explain` and written as `manifests/api-pod.yaml`. The YAML carried over from CI pipeline files. The chain behind a new pod, read from its events: the API server stores the description in etcd, the scheduler assigns a node, and the kubelet starts the container. Opening drill: 5 of 5.
- **Revisit:** The `api` pod compared with the API server (`kube-apiserver`). The six parts of a cluster and the job of each.
- **Next:** Session 7 on Thu Dec 10: Pods in depth.

Lab notes: the first pod runs `api:v0`, which keeps its count in memory, because Redis is not in the cluster until Session 9. The node has its own image store: `minikube image load api:v0 -p learn` copies an image into it and `minikube image ls -p learn` lists it. A short image name such as `api:v0` is the same name as `docker.io/library/api:v0`. Verbs used: `get`, `describe`, `logs`, `exec`, `explain`, `apply`, `delete`. A pod has its own address (`10.244.0.x`, new each time the pod is created), reachable from a shell on the node with `curl`. A pod's `/etc/resolv.conf` names `10.96.0.10`, the cluster's DNS server, and the kubelet writes the file. Break it: `kubectl delete pod api` removed the pod's record and nothing recreated it, because no record asked for one to exist; a bare Pod is the counterpart of `run-task`. The session opened with `colima start` and `minikube start -p learn`; the system pods kept their records across the stop and each shows one more restart. Two topics came off the revisit list in the drill: read before replacing, and nodes, pods, and containers.

### First cluster · Tue Dec 8

- **Solid:** The PID namespace, applied to a cluster: one `kube-apiserver` process has three PIDs, one on the VM, one on the node, and 1 inside its pod, read from the `NSpid` line of `/proc/PID/status`. The node as a container: `minikube start -p learn` creates it, it is the `learn` row in `docker ps`, and `docker exec -it learn bash` opens a shell in it.
- **Revisit:** Nodes, pods, and containers in Kubernetes terms: what each one is and how they nest.
- **Next:** Session 6 on Wed Dec 9: cluster anatomy and `kubectl`.

Lab notes: the cluster runs Kubernetes v1.37.0 on containerd, and `kubectl get pods -A` lists eight system pods in `kube-system`. `kubectl` on the Mac reaches the API server through a published port on the node container, `127.0.0.1:32771` to 8443 (`kubectl config view --minify | grep server` shows it; Docker picks the host port, so it can differ after a restart). `ps -e | grep kube-apiserver` finds the same process from the node and from the VM. Break it: ending the `coredns` process on the node with `kill` produced a new process within seconds and `RESTARTS 1` on the same pod, because the kubelet restarts a pod's container. Every `minikube` command takes `-p learn`, and `kubectl config current-context` should print `learn` before cluster work. A closing five-question drill went through the open topics, and two came off the list: `localhost`, and published ports. Two commands from the drill are worth keeping: `sudo dmesg | grep "Killed process"` in the VM shows the kernel's own log line for a process ended over its memory limit, and `docker exec web cat /etc/resolv.conf` shows the `nameserver` line and a first line saying Docker generated the file. Session 18 (Helm) was moved to Sat Dec 26.

### Gate 1 · Mon Dec 7 and Tue Dec 8

- **Solid:** Diagnosing a broken three-container system from its symptoms. The five faults were a container on the wrong network, a wrong published port, a memory limit set too low (`Exited (137)`, `OOMKilled: true`), a misspelled container name, and a container run from the wrong image. On the second attempt each cause was identified from `docker ps -a`, the network's member list, and `docker inspect` before any container was changed. Drill: 8 of 10.
- **Revisit:** Who enforces a memory limit, and where a container learns which DNS server to ask.
- **Next:** Week 2: the first cluster, then cluster anatomy and `kubectl`.

Lab notes: the gate's four checks are `/healthz` and `/hits` on the VM's port 8080, the nginx page on the VM's port 9000, and `curl api:8080/healthz` from inside `web`. `Connection reset by peer` is what a published port prints when it leads to a container port with no listener. Redis is ended at start under `--memory 6m` and runs under 8m. `docker inspect NAME | grep '"Memory"'` shows a container's limit in bytes, and `docker port NAME` shows its published ports. The gate rules were revised on Dec 8: notes are open, nudges are allowed, and each container carries one fault at a time. The second attempt ran in two rounds, three faults and then two.

### Review · Sun Dec 6 and Mon Dec 7

- **Solid:** What `localhost` refers to in the Mac tab, the VM tab, and a container. A rebuilt image needs a new container. What the image, Docker, and the kernel each contribute. "Name or service not known" as a failed lookup and "Connection refused" as a failed connection, each with a likely cause. The trace of `curl api:8080/hits` from `web` to Redis as two hops, each a lookup followed by a connection.
- **Revisit:** Published ports compared with traffic between containers on one network. `0.0.0.0` as the container's own addresses. `ps` compared with `docker ps`.
- **Next:** Gate 1.

Lab notes: an experiment with a second nginx, `web2`, run as `-p 9000:80`. From another container, `web2:80` works and `web2:9000` is refused. From the VM, `localhost:9000` works and `localhost:80` is refused. A misspelled name in a lookup prints nothing from `getent hosts` and `Could not resolve host` from `curl`. A Redis container replaced with a fresh one starts its count again at 1.

### Session 5 · Sat Dec 5 · DNS and names

- **Solid:** The Docker workflow of stop, build, and run, with `--network`, and a new container after every rebuild. A lookup and a connection are two separate conversations: the DNS server sends back an address, and the program then connects to that address. Each machine has its own setting for which server to ask (`/etc/resolv.conf`). Docker's DNS server answers container names on a network you create, not on `bridge`. "Name or service not known" points at the name, and "Connection refused" points at the port. Which Dockerfile steps a change rebuilds. A count kept in Redis survives a new `api` container.
- **Revisit:** Published ports compared with traffic between containers. Reading similar addresses one number at a time. An image exists; a container runs.
- **Next:** The review on Sun Dec 6: explain what a container is and how to show it, trace `curl api:8080` from the name to the process, and go through the open topics. Run the misspelled-name break. Gate 1 follows.

Lab notes: the network is `appnet`. Redis runs as `hitcount` (`redis:8`). Images: `api:v0` (in-memory counter), `api:v1` (Redis at `hitcount:6379`), and `api:badport` (points at 8081, from Break it). Containers run with `--rm` are gone if Colima stops. The VM has no `nslookup` or `dig`: use `getent hosts NAME` there and in containers (for a public name it prints IPv6 addresses, so use it on container names), and `curl -4 -v` to watch the lookup and then the connection. A failed Redis call shows as a 500 on `/hits` while `/healthz` stays `ok`, and the cause is on the `redis.exceptions.ConnectionError` line in `docker logs api`. `docker network inspect appnet | grep Name` lists the containers on a network. Docker here uses the older builder, which marks a cached step `---> Using cache`. The session ran in two sittings.

### Session 4 · Thu Dec 3 · Container networking

- **Solid:** Publishing a port: `-p HOST:CONTAINER` has Docker hold a port on the VM and forward it to a port in the container. Each container has its own network namespace, with its own address, ports, and `localhost`, so two containers can both listen on the same port number. A tag is a label that can move, and a digest can't. Reading `docker logs`. "Empty reply" means the connection was accepted and then nothing came back.
- **Revisit:** What `localhost` refers to in each place. After a rebuild, a new container is needed, not a new tag. What Docker contributes compared with the image.
- **Next:** Go through the open topics as application questions. Add refused compared with empty reply. Session 5 is DNS and names.

Lab notes: the `api` image has Python but no `curl`; the nginx image has `curl` and `bash`, so `web` is the container to `curl` from. Container addresses (`172.17.0.x`) are reachable from the VM only, and Colima forwards published ports from the Mac's `localhost` to the VM. The held-over experiment was rebuilt on the day with a temporary `/healthz` change, because Session 3's `api` container had run with `--rm` and was gone.

### Session 3 · Wed Dec 2 · Images

- **Solid:** An image is read-only layers of files plus a start-up note; a container is an image plus its own thin writable layer, which is deleted with the container. Each Dockerfile instruction makes one layer. A changed step rebuilds itself and every step after it, so dependencies go before source code. An image brings a distribution's files and uses the host's kernel (Debian files on an Ubuntu VM, same `uname -r`).
- **Revisit:** A container's program comes from its image. What `0.0.0.0` means. `docker history` lists the newest layer first. When the build cache is reused.
- **Next:** Go through the open topics, asking about images as application questions. Held over to open Session 4: tag compared with digest, and why a running container keeps the image it started from.

App notes: `api` is Python with Flask, in `app/api/`. Claude supplies app code in small pieces with a line-by-line walkthrough, and the learner types it. Dockerfiles are learner-written from hints.

### Session 2 · Tue Dec 1 · Limits, then addresses and ports

- **Solid:** Namespaces limit what a process sees; cgroups limit what it uses. Past the memory cap the kernel ends the process (`Exited (137)`, `OOMKilled: true`); past the CPU cap it is throttled. An IP address names a machine, a port names one process on it, and `localhost` is 127.0.0.1, "myself." Two programs can't hold one port, and a port nobody holds gives "connection refused."
- **Revisit:** The UTS and mount namespaces. What the image, Docker, and the host each contribute. The VM's address compared with the Mac's, and where a machine's address comes from.
- **Next:** Go through the open topics, plus "which machine am I on, and whose address is this?" Session 3 is images.

### Session 1 · Mon Nov 30 · A container is a process

- **Solid:** A container is a process on the host; ending that process ends the container. Containers share the host's kernel and bring only their own files. `unshare` shows the kernel does the isolating, and Docker adds the image.
- **Revisit:** Why one process has two PIDs, and why a container is not a separate machine. The `sleep` experiment settled both.
- **Next:** Go through the open topics. Limits were held over and open Session 2.

Starting point: comfortable in the terminal (navigation, `grep`, pipes, `sudo`, environment variables) and experienced with ECS. The plan builds processes and networking from first principles, and Session 1 was restructured on the day to start from what a process is.
