---
name: accelerator-process-safety
description: Audit accelerator device, port, and process ownership before launching, reusing, or stopping workloads. Use when a task may occupy GPUs/NPUs, start a service, clean up a failed run, inspect a busy device group, or decide whether a process belongs to the current experiment.
---

# Accelerator Process Safety

## Overview

Use this skill to avoid corrupting shared accelerator environments. The core
rule is simple: prove ownership before acting, and prefer stopping early over
touching an unrelated workload.

## Source

Source basis: public-safe workflow distillation from shared accelerator
experiment practice. Do not encode internal daemon names, private user paths, or
cluster-specific policies in this skill. Put site-specific protected processes
in the consuming repository's own `AGENTS.md`.

## Launch Gate

Before starting a workload:

1. Record the intended device group by role, its host physical cards, the
   container device node mapping, the runtime visibility value and the selector
   that accepts it, the framework index after masking, ports, output directory,
   and service name.
2. Confirm device access authorization before any probe. Check which device
   nodes the container presents and the policy that governs opening them: a
   devices cgroup allow/deny list, file permissions, or the platform's
   equivalent. Confirm that the run can open only the device nodes it was
   granted. If the effective access scope cannot be confirmed, the launch
   pre-check fails: do not probe, and do not treat a successful allocation or a
   matching visible count as authorization.
3. Confirm the numbering end to end as separate layers: the index the installed
   runtime's visibility selector accepts, the framework index after masking, and
   the host physical card each maps to. Do not assume the host index is the
   selector index, or that a container node number is either one. A correct
   visible count does not prove physical ownership.
4. Check device occupancy with the platform's supported tools.
5. Check listening ports and identify existing owners.
6. Confirm that any reusable service has the expected model/workload identity.
7. If ownership is unclear, choose another verified-free resource or stop.

Do not launch a baseline and candidate on the same physical device group at the
same time unless the experiment explicitly requires and records that layout.

## Approved Device Sharing

Low utilization and available device memory describe capacity. Check that the
installed runtime permits the intended context and container concurrency.

- Use exclusive devices for latency claims. When the owner permits a
  low-load device for functional, correctness or process-local memory
  checks, observe occupancy over a short window and prove concurrent
  execution with a synchronized native operation before loading a model.
- Treat a busy initialization result as a failed preflight for that host,
  device, occupancy and configuration. Retry when that state changes.
- If a sharing setting change is authorized, use an idle device in its
  effective scope. Record the initial value, demonstrate overlapping work
  from two isolated test processes, restore the prior value, and verify
  both the setting and resource release. If the setting affects other devices
  or workloads, account for them before changing it.

## Ownership Evidence

Use multiple signals before stopping or reusing a process:

- PID, parent PID, process group, and session.
- Command line and working directory.
- Start time, output/log directory, lock file, or state file.
- The physical card each visible/logical device maps to, and the host-side
  process holding it.
- The access policy that governs the device nodes the process opened: a devices
  cgroup allow/deny list, file permissions, or the platform's equivalent.
- Open accelerator device files.
- Listening port and bound address.
- Service metadata endpoint, when available.

One signal is rarely enough. A stale PID file, zombie process, or reused port
can mislead cleanup logic.

## Cleanup Rules

- Stop only process groups created by the current run or proven to belong to the
  current workspace/task.
- Exclude protected services described by the local repository policy.
- Treat zombie processes as already exited; do not report them as live work.
- Do not delete locks, state, traces, or cache directories unless they are tied
  to the current run and no writer remains.
- After cleanup, verify that ports, devices, and child processes were released,
  and recheck every intended card's occupancy and idle baseline with the same
  tool used before launch.

- For each device group actually used, retain timestamped evidence of first
  confirmed task ownership and verified release. Record unfinished blocks and
  their stop reasons. If either endpoint is missing, report only a lower bound
  from evidence of continuous ownership or mark duration unknown. Retain
  per-process OS wait status alongside the release evidence.

## Shutdown Audit

A successful request and an exit-0 launcher do not prove that the workers shut
down cleanly. After stopping any multi-process service:

- Record the exit code of the launcher, each stage manager, and each rank.
- Persist each parent's OS wait record in the process that actually reaps the
  child, after that OS wait completes and before that reaper exits. A host
  supervisor that re-adopts an orphan after the launcher exits still owns the
  wait, so the deadline is the reaper's exit, not the launcher's or the
  container's; a record not persisted by then is `not retained`, not an inferred
  clean exit.
- Read a negative code as a signal termination, and a grace-period timeout plus
  force-kill log as the same ungraceful condition seen in another layer.
- Keep `atexit` or equivalent end-of-run markers for ranks whose numeric code was
  not captured, and state that the numeric code is missing instead of implying a
  clean exit.
- Report the configuration the clean exit covers. A single-stage smoke does not
  certify a staged service.
- If the control shows the same shutdown behavior, report it as shared and still
  leave the unresolved shutdown gap in the acceptance result.
- Verify resource release after the stop: no listener on the task ports, no
  remaining task child processes, and the devices at their idle baseline.

## References

- Use [ownership-checklist.md](references/ownership-checklist.md) before any
  launch or probe, and before any cleanup or reuse decision.
- Use [shutdown-audit.md](references/shutdown-audit.md) to collect exit and
  resource-release evidence after a stop.
