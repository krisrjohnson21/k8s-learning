# Troubleshooting runbook

Use this page when the app is unhealthy or a request fails. Work in the order below, from the symptom outward, and confirm a cause in the cluster before changing anything.

Before any command: `kubectl config current-context` should print `learn`.

## The order

| Step | Command | Question answered |
| --- | --- | --- |
| 1 | `kubectl get pods` | Which pod is off, and how? Check `READY`, `STATUS`, and `RESTARTS`. |
| 2 | `kubectl describe pod NAME` | What state is each container in, and what was its `Last State`? |
| 3 | The `Events` list at the bottom of `kubectl describe pod NAME` | What did the scheduler and the kubelet say about this pod? |
| 4 | `kubectl logs NAME -c CONTAINER` | What did the program itself say? Add `--previous` for the run before the last restart. |
| 5 | `kubectl exec NAME -c CONTAINER -- COMMAND` | From inside the pod, can it reach what it depends on? |
| 6 | `kubectl describe service NAME` | Is the Service sending traffic to ready pods on the right port? Check `Endpoints`. |

Reading step 1:

- `READY` counts the containers in one pod. `1/2` is one pod with one of its two containers not ready.
- `STATUS` and `RESTARTS` say whether the container ever started, and that decides where the cause is.

Which section to use:

| `STATUS` and `RESTARTS` | Section |
| --- | --- |
| `Pending`, `ImagePullBackOff`, or `CreateContainerConfigError` | The container never started |
| `RESTARTS` above 0, or `Error`, `OOMKilled`, or `CrashLoopBackOff` | The container started, then stopped |
| `Running` with `RESTARTS` at 0, and `READY` short of full | Running, but not Ready |
| Every pod Ready | Pods are Ready, but a request fails |

## The container never started

The cause is in `Events`. There are no logs, because the program never ran.

| Status | Event text | Cause | Next step |
| --- | --- | --- | --- |
| `Pending` | `pod has unbound immediate PersistentVolumeClaims` | The pod mounts a claim that is not bound. | `kubectl get pvc`, then `kubectl describe pvc NAME`. Seen: `storageclass.storage.k8s.io "fast" not found`, a claim asking for a StorageClass that does not exist. |
| `ErrImagePull`, then `ImagePullBackOff` | `Failed to pull image`, with the full image path that was tried | The node cannot get the image. | Compare the image name and tag with the manifest. Seen: a misspelled tag. A locally built image must also be in the node: `minikube image ls -p learn`, then `minikube image load IMAGE -p learn`. |
| `CreateContainerConfigError` | `couldn't find key KEY in Secret default/NAME`, or the same for a ConfigMap | An `env` entry names a key that the Secret or ConfigMap does not have. | Compare the key in the manifest with `kubectl describe secret NAME` or `kubectl describe configmap NAME`. |

## The container started, then stopped

`RESTARTS` climbs, and `STATUS` shows `Error`, `OOMKilled`, or `CrashLoopBackOff` between restarts. The kubelet restarts the container inside the same pod. Read `Last State` in `kubectl describe pod NAME`, in the `Containers` section above `Events`, then the logs.

Two things that can mislead here:

- A container in this state also produces `Readiness probe failed ... connection refused` events, because nothing is listening while it is down. Those are a side effect, so go by `RESTARTS`.
- Exit code 137 means the program was killed from outside. It does not say by what: `Reason` and `Events` do.

| What `describe pod` shows | Cause | Next step |
| --- | --- | --- |
| `Last State: Terminated`, `Reason: Error`, `Exit Code: 1` | The program ended itself. | `kubectl logs NAME -c CONTAINER`, with `--previous` if the container is running again. Seen: a `command` naming a file that is not in the image (`Fatal error, can't open config file`). |
| `Reason: OOMKilled`, `Exit Code: 137` | The kernel ended the program for passing its memory limit. | Compare `Limits` in `describe pod` with what the program needs, and raise `resources.limits.memory` in the manifest. Seen: a 16Mi limit on a program that needs about 32Mi. |
| `Reason: Error`, `Exit Code: 137`, and `Liveness probe failed` in `Events` | The kubelet restarted the container because its liveness probe failed. | Compare the probe's path and port with what the program serves. Seen: a probe on a port where nothing listens (`connection refused`). |

## Running, but not Ready

`0/1 Running` or `1/2 Running` with `RESTARTS` at 0 is a failing readiness probe. The pod gets no traffic and is not restarted. During a rollout the old pods keep serving, because a rollout waits for readiness.

`Events` shows `Readiness probe failed`, in one of three forms:

| Event text | Meaning | Seen |
| --- | --- | --- |
| `HTTP probe failed with statuscode: 404` | The program answered, and the path does not exist. | A probe path that the program does not serve. |
| `HTTP probe failed with statuscode: 503`, or `context deadline exceeded` | The program reports that it is not ready, or did not answer in time. | `/readyz` in `api` pings Redis, so check `redis-0` and the Service `hitcount`. |
| `connection refused` | Nothing listens on the probe's port. | A wrong probe port. One such line at pod start is normal. |

## Pods are Ready, but a request fails

Follow the request one hop at a time: laptop, ingress controller, `web`, `api`, `redis-0`. For `/hits` and `/greeting` the controller sends straight to an `api` pod.

A call from one pod to a Service is two steps, and `curl` says which one failed:

| `curl` says | Step that failed | Check |
| --- | --- | --- |
| `(6) Could not resolve host` | The lookup: CoreDNS knows no Service of that name. | The Service's name, with `kubectl get services`. |
| `(7) Failed to connect` | The connection: nothing listens where the Service sends. | `kubectl describe service NAME`. |

With `curl -s` only the exit code shows, as `command terminated with exit code 7`.

### A Service with no endpoints

In `kubectl describe service NAME`:

- `Endpoints` is empty: the `Selector` matches no Ready pod. Compare it with `kubectl get pods --show-labels`. Only Ready pods are listed, so check readiness as well.
- `Endpoints` has addresses with the wrong port: `TargetPort` differs from the port the container listens on.

### A page from the Ingress

First decide who wrote the page. An `nginx` footer means the ingress controller. A page in the program's own style means `web` or `api`.

| Page | Written by | Meaning | Check |
| --- | --- | --- | --- |
| 404 with the `nginx` footer | Ingress controller | No rule matched the path. | `kubectl describe ingress app` |
| 404 in the program's style | `web` or `api` | A rule matched, and the program has no such route. | The path, and which Service the rule names. |
| 502 | Ingress controller | It had a pod's address and could not connect to it. | The controller's log, for the `upstream` address and port. Then the Service's `TargetPort`. |
| 503 | Ingress controller | It has no pod to send to: the Service has no ready pods, or the rule names a Service that does not exist. | `kubectl describe ingress app`, then the Service's `Endpoints`. |
| 500 in the program's style | `web` or `api` | The program failed while handling the request. | `kubectl logs -l app=web --tail=200 \| grep -v healthz`, or the same with `app=api`. The last lines of the traceback name the call that failed. |

## Commands for this app

```bash
# Reach the app from the laptop. Run in a second tab, then curl localhost:8080/ , /hits , /greeting
kubectl port-forward -n ingress-nginx service/ingress-nginx-controller 8080:80

# The ingress controller's log
kubectl logs -n ingress-nginx deploy/ingress-nginx-controller --tail=20

# A program's log without the probe lines. With -l, only the last 10 lines of each pod are printed unless --tail is given.
kubectl logs -l app=web --tail=200 | grep -v healthz

# curl from inside the cluster. The web image has no curl, so use the nginx container in an api pod.
kubectl exec deploy/api -c web -- curl -s http://api:8080/healthz
kubectl exec deploy/api -c web -- getent hosts api

# A shell with curl inside any pod. Adds a temporary container that shares the pod's network.
kubectl debug -it POD --image=nginx -- bash
```

## Fixing

The files in `manifests/` are the source of truth. Correct the file if it is wrong, then run `kubectl apply -f manifests/FILE`. `configured` means the cluster differed from the file, and `unchanged` means it already matched.

## Rebuilding from nothing

```bash
minikube start -p learn
minikube addons enable ingress -p learn
minikube image load api:v5 -p learn
minikube image load web:v0 -p learn
kubectl apply -f manifests/
```
