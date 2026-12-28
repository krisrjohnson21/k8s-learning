# Kubernetes in 30 days

Nov 30, 2026 – Jan 3, 2027. The plan was written to end on Dec 30, and on Dec 28 the capstone moved to Sun Jan 3. Twenty-one sessions and four weekend reviews. Through Dec 14 a session was planned at 2 hours and a review at 1 hour. From Dec 15 a session is budgeted at 2.5 hours and a weekend review at about 2 hours, about 14 hours a week.

## Finish line

On Jan 3, starting from an empty cluster and working on your own with your notes and `kubectl explain` open, you can:

- deploy a small app (`web`, `api`, Redis) with a ConfigMap, a Secret, health probes, persistent storage, and an Ingress
- roll out a new version and roll it back
- diagnose these failures: Pending, ImagePullBackOff, CrashLoopBackOff, OOMKilled, Running but not Ready, a Service with no endpoints, and an Ingress returning 404, 502, or 503

## Rules

1. You type every manifest, Dockerfile, and command. Claude gives the goal and the fields to look up.
2. When Claude writes something, it is about 15 lines at most, and you walk through it together line by line before it is applied.
3. One new concept per session. Nothing is added that the finish line doesn't need.
4. Each week ends with a gate, and the next week doesn't start until it is passed. You can relax this at any time; open topics then carry forward in PROGRESS.md.
5. Everything runs on this laptop. No cloud accounts and no work systems.

## How a session runs

| Block | Minutes | What happens |
|---|---|---|
| Drill | 15 | Five from-memory questions on everything so far, weighted toward topics still open |
| Learn | 30 | One concept, mapped to its ECS equivalent. You explain it back. |
| Build | 75 | You type, and you review it together before applying. Break at the midpoint. |
| Break it | 20 | Break what you just built and read the symptoms |
| Log | 10 | Three lines in PROGRESS.md: what is solid, what to revisit, what comes next |

The block lengths add up to 2.5 hours. They were revised on Dec 14 from a 2-hour total. A session splits into two sittings of about 75 minutes at the Build midpoint.

A weekend review is a collaborative working session with notes open. The week's objects are written again together, and the open topics are talked through.

A topic that needs another pass goes on the "Topics to revisit" list in PROGRESS.md and stays there until you answer it correctly in two separate sessions.

## Gates

A gate is a break/fix lab: Claude injects five faults into something you built, and you find, fix, and explain each one. The rules below were revised on Dec 8: notes and nudges are allowed, and a retake is judged on growth.

- **Pass:** at least 4 of 5 faults fixed with the cause explained, and at least 8 of 10 on a from-memory drill.
- **Allowed:** `kubectl explain`, `--help`, and your own notes and files. Web search is not. You can ask Claude for a nudge, and a nudged fault still counts once you explain its cause.
- **If you don't pass:** the next session goes back over what was missed and you retake the gate. A retake is passed by showing growth and progress over the first attempt. The calendar slides. Sessions 18 and 19 are the slack. They sit outside the finish line and are dropped first.

## Calendar

### Week 1: containers and basic networking — [weeks/week-1.md](weeks/week-1.md)

| # | Date | Topic |
|---|---|---|
| 1 | Mon Nov 30 | A container is a process: namespaces (done) |
| 2 | Tue Dec 1 | Limits; IP addresses, ports, `localhost` (done) |
| 3 | Wed Dec 2 | Images and layers; write `api` v0 (done) |
| 4 | Thu Dec 3 | Container networking and published ports (done) |
| 5 | Sat Dec 5 | DNS and names; `api` + Redis (done) |
| – | Sun Dec 6 | Review (1 hour) |
| G1 | Mon Dec 7 and Tue Dec 8 | **Gate 1** (passed), then first cluster (done) |

Session 1 ran a day early, which made room for one extra session this week. The week was reworked on Nov 30 to start from processes and basic networking. Session 5 slid from Fri Dec 4 to Sat Dec 5, so the review moves to Sun Dec 6. Gate 1 ran on Mon Dec 7 and Tue Dec 8, so each later session moves back one working day, and Session 18 (Helm) moves to Sat Dec 26.

### Week 2: Pods, Deployments, Services — [weeks/week-2.md](weeks/week-2.md)

| # | Date | Topic |
|---|---|---|
| 6 | Wed Dec 9 | Cluster anatomy and `kubectl` (done) |
| 7 | Thu Dec 10 | Pods in depth (done) |
| 8 | Fri Dec 11 | Deployments (done) |
| – | Dec 12–13 | Review (1 hour) |
| 9 | Mon Dec 14 | Services and DNS (done) |
| 10 | Tue Dec 15 | **Gate 2** (passed), then write `web` (done) |

### Week 3: config, health, storage, ingress — [weeks/week-3.md](weeks/week-3.md)

| # | Date | Topic |
|---|---|---|
| 11 | Wed Dec 16 | ConfigMaps and Secrets (done) |
| 12 | Thu Dec 17 | Probes (done) |
| 13 | Fri Dec 18 | Storage (done on Dec 19) |
| – | Dec 19–20 | Review (2 hours) (done) |
| 14 | Mon Dec 21 | Ingress (done) |
| 15 | Tue Dec 22 | **Gate 3** (passed), then the app rebuilt from one command (done) |

### Week 4: operate it — [weeks/week-4.md](weeks/week-4.md)

| # | Date | Topic |
|---|---|---|
| 16 | Wed Dec 23 | A debugging method; the runbook (done) |
| – | Dec 24–25 | Off |
| 18 | Mon Dec 28 | Helm basics (slack) (done) |
| – | Mon Dec 28 | Review (2 hours) (done) |
| – | Tue Dec 29 | Off |
| 17 | Wed Dec 30 | Rollouts and scaling |
| 19 | Thu Dec 31 | EKS on paper (slack) |
| – | Fri Jan 1 | Off |
| 19 | Sat Jan 2 | Capstone rehearsal (1 hour) |
| 20 | Sun Jan 3 | **Capstone** |

Session 18 (Helm basics) runs ahead of Session 17. It builds only on Deployments and Services. Session 18 and the review were planned for Dec 26 and Dec 27 and both ran on Mon Dec 28. On that day Session 17 was moved to Wed Dec 30 and the capstone from Wed Dec 30 to Sun Jan 3. Session 19 was split: EKS on paper is on Thu Dec 31, and the capstone rehearsal is on Sat Jan 2, the day before the capstone.

## Setup

Checked on Nov 30:

- Already installed: `docker`, `colima` 0.10.3, `kubectl` 1.37, `minikube` 1.39, `helm` 4.3. Nothing else is needed.
- Colima's VM runs with 4 CPUs and 8 GiB (resized in Session 1).
- An older minikube profile named `minikube` exists from earlier one-off work. It is left alone; this plan uses its own profile named `learn`.

## Layout

```
README.md      a short introduction to the repository
PLAN.md        this page
weeks/         one file per week: sessions, drill set, gate
PROGRESS.md    topics to revisit, gate results, session log
CLAUDE.md      the working rules; Claude loads it when a session starts in this directory
labs/          week 1 scratch notes (from Session 1)
app/           api and web source (from Session 2)
manifests/     your manifests (from Session 6)
charts/        your Helm chart for api (Session 18)
RUNBOOK.md     your debugging runbook (Session 16)
```

## After day 30

Left out on purpose: RBAC and ServiceAccounts, NetworkPolicy, Jobs and CronJobs, DaemonSets, Gateway API, Kustomize, operators, service mesh, GitOps, and building a real EKS cluster.
