# Linux Installation

This guide covers running and deploying the [fb](https://github.com/boyism80/fb) server stack on Linux.

**Linux uses Docker for all server binaries.** There is no native host build path and no Linux port of [Runner](Installation-Windows-Runner). C++ and .NET services are built inside Docker (`server/*/Dockerfile`) and run as containers.

For architecture overview, see [Architecture](Architecture) and [Technology Stack](Technology-Stack).

## Overview

| Layer | Components |
|-------|------------|
| **Infrastructure** | MySQL 8.0+, Redis, RabbitMQ |
| **C++ services** | Gateway, Login, Game (home + cross), Bot |
| **.NET services** | Internal, Write-back, Log, Marketplace, Matchmaking, Admin Tool |
| **Ops** | crash-watch (Compose / Kubernetes; Discord optional) |
| **Runtime assets** | Maps, Lua scripts, generated JSON (bundled in images) |

## Choose a workflow

| Goal | Guide |
|------|-------|
| **Single host** — local dev, staging, small deployments | [Linux — Docker Compose](Installation-Linux-Compose) |
| **Cluster** — production, multi-world, NodePort exposure | [Linux — Kubernetes](Installation-Linux-Kubernetes) |
| **Cluster + IaC** — optional programmatic deploy on top of Kubernetes | [Linux — Pulumi](Installation-Linux-Pulumi) |

### Quick comparison

| | Docker Compose | Kubernetes | Kubernetes + Pulumi *(optional)* |
|--|----------------|------------|----------------------------------|
| **Orchestrator** | Docker Compose | Kubernetes (`kubectl`) | Kubernetes via Pulumi |
| **Docker required** | Yes (build + run) | Yes (build; cluster pulls images) | Yes |
| **Best for** | One machine, fast iteration | Production clusters | Repeatable CI/CD, multi-world as code |
| **Multi-world** | Profiles / multiple compose files | Manual manifests or Pulumi | Built-in via `develop.json` |
| **Config** | `.env` + generated compose configs | Manifests / Helm / Pulumi | `develop.json` + Pulumi `host` / table-publish secrets |
| **Status in repo** | Supported (`infra/compose/`) | Supported (`infra/k8s/`) | Supported (`infra/pulumi/`) |

For interactive development on Windows (Runner or native build), see [Windows Installation](Installation-Windows).

---

## Shared requirements

### Docker

All Linux workflows require **Docker** with **buildx** for multi-stage image builds (`server/fb/Dockerfile`, `server/*/Dockerfile`).

| Tool | Purpose |
|------|---------|
| **Docker** + **buildx** | Build service images locally or in CI |
| **Git** | Clone with submodules (`tools/data-converter`, `tools/flatbuffer-ex`) |
| **Registry** *(K8s)* | Push images so the cluster can pull them (e.g. GHCR) |

Image build order (same as CI and `tools/build.sh`):

1. `server/fb/data/Dockerfile` → game JSON from Excel tables
2. `server/fb/Dockerfile` → C++ toolchain base (`fb/build`)
3. C++ services: gateway, login, game, bot
4. .NET services: internal, write-back, log, marketplace, matchmaking, admin-tool
5. `infra/crash-watch/Dockerfile` → crash-watch (K8s/Compose crash notifier)

### Clone the repository

```bash
git clone --recurse-submodules https://github.com/boyism80/fb.git
cd fb
```

If already cloned without submodules:

```bash
git submodule update --init --recursive
```

### Infrastructure services

Every stack needs **MySQL**, **Redis**, and **RabbitMQ** reachable by application containers.

Example database layout (see `server/internal/appsettings.Development.json`):

- Unified MySQL: `fb-unified`
- World 1: `fb-1-global`, `fb-1-data-0` … `fb-1-data-2`
- Log shards: created by migrations under `infra/db/migrations/`

With `database.autoMigration` enabled, **Internal** applies SQL migrations on first start when the MySQL user can create databases and tables.

### Client-facing address

Gateway, Login, and Game (home and cross) must advertise an IP or hostname that **game clients can reach** — not in-cluster DNS names.

| Workflow | How it is set |
|----------|---------------|
| Docker Compose | `FB_HOST` in `.env` via `tools/compose-config.sh` — clients use gateway port **3001** |
| Kubernetes (dev overlay) | `FB_HOST` in `infra/k8s/config/fb-host.env` via `tools/k8s-config.sh` — clients use NodePort **30000** |
| Pulumi | Pulumi secret `host` — ports from `develop.json` (gateway **30000**) |

Compose and Kubernetes dev overlay use **different client port numbers** by design (Compose mirrors Runner defaults; K8s aligns with Pulumi NodePorts).

---

## Related pages

* [Linux — Docker Compose](Installation-Linux-Compose)
* [Linux — Kubernetes](Installation-Linux-Kubernetes)
* [Linux — Pulumi](Installation-Linux-Pulumi) *(optional, on Kubernetes)*
* [Windows Installation](Installation-Windows)
* [Architecture](Architecture)
* [Technology Stack](Technology-Stack)
