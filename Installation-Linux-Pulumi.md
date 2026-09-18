# Linux — Pulumi

**Optional** infrastructure-as-code layer for [Kubernetes](Installation-Linux-Kubernetes). Use Pulumi when you want programmatic deploy, CI parity, and multi-world management from `develop.json` — you do not need Pulumi to run fb on Kubernetes if you maintain your own manifests.

Parent guide: [Linux Installation](Installation-Linux)

For single-host Docker without Kubernetes, see [Docker Compose](Installation-Linux-Compose).

---

## Overview

| Layer | How it runs |
|-------|-------------|
| **Build** | Docker images (`server/*/Dockerfile`) pushed to GHCR |
| **Deploy** | Pulumi (`infra/pulumi/`) creates resources in namespace `fb` |
| **Config** | `infra/pulumi/develop.json` + Pulumi secret `host` |
| **Data** | `fb/data` image (Excel → JSON); maps bundled in `game` image |

Typical workflows:

1. **CI (recommended)** — push to `release/**` triggers image build and Pulumi deploy (`.github/workflows/build.yml`).
2. **Manual full cycle** — run `tools/build.sh` on a build machine (build, push, set `host`, `pulumi up`).
3. **Deploy only** — images already in registry; run Pulumi with the correct `host` value.

## When to use Pulumi

| Use Pulumi | Use plain [Kubernetes](Installation-Linux-Kubernetes) instead |
|------------|--------------------------------------------------------------|
| CI deploy on `release/**` (repo default) | Custom cluster, hand-written YAML |
| Multi-world from `develop.json` | Single world (`dev`), minimal shards in `infra/k8s/` |
| Team already uses Pulumi | Prefer `kubectl` / GitOps only |

The checked-in dev overlay (`infra/k8s/overlays/dev`) uses the **same StatefulSet/Service naming** as Pulumi — only replica and shard counts are reduced.

Images are always built with **Docker** first — see [Kubernetes — Build images](Installation-Linux-Kubernetes#1-build-docker-images).

---

## Prerequisites

### Kubernetes cluster

Pulumi targets the cluster from your current **kubeconfig** (`kubectl config current-context`).

Stock manifests assume a **self-hosted** cluster with:

| Requirement | Used by | Notes |
|-------------|---------|-------|
| Node label `infra=true` | MySQL, Redis, RabbitMQ StatefulSets | **Required** |
| Node label `cpu=epyc` | Gateway, Login, Game, Internal, … | **Preferred** only |
| Host path `/mnt/fb/` | MySQL, Redis data volumes | `DirectoryOrCreate` on infra nodes |
| NodePort range | Client-facing services | Fixed ports in `develop.json` (e.g. gateway `30000`) |

If your cluster uses different labels or storage, update affinity / `hostPath` in `infra/pulumi/*.js` before deploying.

### Build machine (image build)

| Tool | Purpose |
|------|---------|
| **Docker** + **buildx** | Multi-stage builds (`tools/build.sh`, CI) |
| **Git** | Clone with submodules |
| **Registry login** | Push to `ghcr.io` (or retag to your registry) |

`tools/build.sh` uses `sudo docker` when the current user cannot access the Docker daemon.

### Deploy machine (Pulumi)

| Tool | Purpose |
|------|---------|
| **Node.js** (LTS) | `npm install` in `infra/pulumi/` |
| **Pulumi CLI** | `pulumi up` / `pulumi destroy` |
| **kubectl** | Cluster access |
| **Pulumi access token** | If using Pulumi Cloud (`pulumi login`) |

CI uses stack name **`dev`** (`.github/workflows/build.yml` deploy job).

---

## What you must customize

### 1. Pulumi secret `host` (required)

`host` is the **IP or hostname clients use** to reach Gateway, Login, and Game. It is injected at deploy time, not stored in `develop.json`:

```javascript
conf.host = new pulumi.Config().require('host')
```

Set before every deploy when the public address may change:

```bash
cd infra/pulumi
pulumi stack select dev
pulumi config set --secret host "<YOUR_EXTERNAL_IP_OR_HOSTNAME>"
```

`tools/build.sh` sets this from the machine's public IP (`curl -s https://ifconfig.me`).

| Situation | What to do |
|-----------|------------|
| Clients via public IP | Use that IP, or `build.sh` / `ifconfig.me` |
| LAN only | Node LAN IP (not `127.0.0.1`) |
| DNS name | FQDN clients resolve |
| NAT / wrong auto-detect | Set `host` manually |

CI passes the secret as `REMOTE_IP` in the deploy job via Pulumi Actions `config-map` (GitHub secrets are **not** readable by Pulumi itself).

### 1b. Admin-tool table / script publish secrets (optional)

Same injection model as `host`: **Pulumi cannot call the GitHub Secrets API**. CI maps GitHub secrets into process env for `pulumi up`; local deploys use `pulumi config set --secret`.

| Pulumi secret / env | Typical GitHub secret | Purpose |
|---------------------|----------------------|---------|
| `tablePublishUploadBaseUrl` / `TABLE_PUBLISH_UPLOAD_BASE_URL` | `TABLE_PUBLISH_UPLOAD_BASE_URL` | HTTP PUT base (e.g. `http://host:8080/upload/fb/json`) |
| `tablePublishDownloadBaseUrl` / `TABLE_PUBLISH_DOWNLOAD_BASE_URL` | `TABLE_PUBLISH_DOWNLOAD_BASE_URL` | Public GET base (e.g. `http://host:8080/fb/json`) |
| `tablePublishUsername` / `TABLE_PUBLISH_USERNAME` or `NAS_ID` | `NAS_ID` | Basic auth user |
| `tablePublishPassword` / `TABLE_PUBLISH_PASSWORD` or `NAS_PW` | `NAS_PW` | Basic auth password |
| `scriptPublishUploadBaseUrl` / `SCRIPT_PUBLISH_UPLOAD_BASE_URL` | `SCRIPT_PUBLISH_UPLOAD_BASE_URL` | Script PUT base (e.g. `.../upload/fb/scripts`) |
| `scriptPublishDownloadBaseUrl` / `SCRIPT_PUBLISH_DOWNLOAD_BASE_URL` | `SCRIPT_PUBLISH_DOWNLOAD_BASE_URL` | Script GET base (e.g. `.../fb/scripts`) |
| `scriptPublishUsername` / `SCRIPT_PUBLISH_USERNAME` or `NAS_ID` | `NAS_ID` | Script Basic auth user (may reuse NAS) |
| `scriptPublishPassword` / `SCRIPT_PUBLISH_PASSWORD` or `NAS_PW` | `NAS_PW` | Script Basic auth password |

Local example:

```bash
cd infra/pulumi
pulumi config set --secret tablePublishUploadBaseUrl "http://cshyeon.com:8080/upload/fb/json"
pulumi config set --secret tablePublishDownloadBaseUrl "http://cshyeon.com:8080/fb/json"
pulumi config set --secret tablePublishUsername "<NAS_ID>"
pulumi config set --secret tablePublishPassword "<NAS_PW>"
pulumi config set --secret scriptPublishUploadBaseUrl "http://cshyeon.com:8080/upload/fb/scripts"
pulumi config set --secret scriptPublishDownloadBaseUrl "http://cshyeon.com:8080/fb/scripts"
pulumi config set --secret scriptPublishUsername "<NAS_ID>"
pulumi config set --secret scriptPublishPassword "<NAS_PW>"
```

Values land in Kubernetes Secrets `admin-tool-table-publish` / `admin-tool-script-publish` and are mounted as `TablePublish__*` / `ScriptPublish__*` env vars. If any field is empty, the matching admin-tool **패치** page is disabled.

### 1c. Crash-watch Discord bot (optional)

| Pulumi secret / env | Typical GitHub secret | Purpose |
|---------------------|----------------------|---------|
| `discordBotToken` / `DISCORD_BOT_TOKEN` | `DISCORD_BOT_TOKEN` | Discord bot token; empty disables Discord |
| `discordChannelId` / `DISCORD_CHANNEL_ID` | `DISCORD_CHANNEL_ID` | Channel id to post crash alerts |

Local example:

```bash
cd infra/pulumi
pulumi config set --secret discordBotToken "<bot-token>"
pulumi config set --secret discordChannelId "<channel-id>"
```

CI injects `DISCORD_BOT_TOKEN` and `DISCORD_CHANNEL_ID` as environment variables for `pulumi up` (same pattern as table-publish secrets). Env wins over leftover Pulumi stack values so a rotated GitHub secret is picked up on the next deploy.

### 2. `infra/pulumi/develop.json`

Main static config: worlds, ports, replicas, client metadata.

| Section | What to change |
|---------|----------------|
| `worlds.<name>.deploy` | `true` to deploy, `false` to skip |
| `worlds.<name>.login.port` | Login NodePort |
| `worlds.<name>.game.containers` | Home Game shards and NodePorts |
| `cross.game.containers` | Shared cross Game hosts (ids 200–202, NodePorts `30320`–`30322`) |
| `worlds.<name>.mysql` / `redis` | Per-world DB/cache ports |
| `gateway.port` | Gateway NodePort (default `30000`) |
| `internal.port`, `marketplace.port`, `matchmaking.port`, `admin-tool.port` | HTTP NodePorts |
| `unified-infra` | Shared MySQL, Redis, RabbitMQ |
| `database.autoMigration` | EF migrations on startup |
| `admin-tool.security.elevationSecret` | Change for non-dev |

**Default:** only `world-1` and `world-2` have `"deploy": true`. Others are templates with `"deploy": false`.

**Port collisions:** `node` values must be unique within the NodePort range (typically `30000–32767`).

### 3. Container image registry

Pulumi references **`ghcr.io/boyism80/fb/<service>:latest`**. `tools/build.sh` pushes to the same paths.

For your own registry: retag images and update strings in `infra/pulumi/*.js`.

### 4. Node labels and storage

Without **`infra=true`** on at least one node, MySQL/Redis/RabbitMQ pods stay **Pending**.

Data paths on infra nodes:

```
/mnt/fb/mysql/<world>/...
/mnt/fb/redis/<world>/...
```

### 5. Credentials (optional hardening)

MySQL and RabbitMQ defaults are in Pulumi (`fb` / `admin`). Change in `mysql.js`, `rabbitmq.js`, and connection strings in service modules for production.

### 6. Pulumi stack and backend

- CI stack: **`dev`**
- Local: `pulumi stack init dev` or `pulumi stack select dev`

---

## Path A — CI deploy (release branch)

On push to `release/**`, `.github/workflows/build.yml`:

1. **build-linux** — builds and pushes images to `ghcr.io/<owner>/fb/*`
2. **Per-service jobs** — parallel image builds
3. **deploy** — `pulumi destroy` then `pulumi up` on stack `dev` with `host` from `REMOTE_IP`

Required GitHub secrets:

| Secret | Purpose |
|--------|---------|
| `PULUMI_ACCESS_TOKEN` | Pulumi Cloud API |
| `REMOTE_IP` | Client-facing `host` value |
| `NAS_ID` / `NAS_PW` | Admin-tool table/script publish Basic auth (also used for Windows artifact upload) |
| `TABLE_PUBLISH_UPLOAD_BASE_URL` | Admin-tool JSON upload base URL |
| `TABLE_PUBLISH_DOWNLOAD_BASE_URL` | Host download base URL for table reload |
| `SCRIPT_PUBLISH_UPLOAD_BASE_URL` | Admin-tool Lua upload base URL |
| `SCRIPT_PUBLISH_DOWNLOAD_BASE_URL` | Host download base URL for script reload |
| `DISCORD_BOT_TOKEN` | crash-watch Discord bot token (optional) |
| `DISCORD_CHANNEL_ID` | crash-watch Discord channel id (optional) |

The deploy job sets `TABLE_PUBLISH_*` / `SCRIPT_PUBLISH_*` / `NAS_*` / `DISCORD_BOT_TOKEN` / `DISCORD_CHANNEL_ID` as environment variables for `pulumi up` (same idea as mapping `REMOTE_IP` → `host`).

Self-hosted runners need Docker, kubeconfig, and GHCR access.

---

## Path B — Manual build and deploy (`tools/build.sh`)

From the repository root on a machine that can push images and run Pulumi:

```bash
bash tools/build.sh Release
```

What the script does:

1. `tools/prune-build-cache.sh` — prune old BuildKit cache
2. Build and **push** images: `data` → `build` → gateway, login, game, bot, internal, write-back, admin-tool, log, marketplace, matchmaking, crash-watch
3. `pulumi config set --secret host "$EXTERNAL_IP"`
4. `pulumi down -y && pulumi up -y` — **destroys then recreates** the stack

`tools/build.sh` does **not** hardcode Discord credentials. Export the same GitHub secrets used by CI, or Discord stays disabled:

```bash
export DISCORD_BOT_TOKEN="<bot-token>"
export DISCORD_CHANNEL_ID="<channel-id>"
bash tools/build.sh Release
```

> **Warning:** `pulumi down` deletes all stack-managed resources. For incremental updates, use `pulumi up` without `down`.

Override external IP:

```bash
cd infra/pulumi
npm install
pulumi config set --secret host "203.0.113.10"
pulumi up -y
```

---

## Path C — Deploy only (no image rebuild)

When images are already in the registry:

```bash
cd infra/pulumi
npm install
pulumi stack select dev
pulumi config set --secret host "<YOUR_EXTERNAL_IP_OR_HOSTNAME>"
pulumi up -y
```

Use `pulumi refresh` if state drifted. Use `pulumi destroy` to tear down namespace `fb` resources.

---

## Client connection ports (defaults)

With stock `develop.json` and `world-1` + `world-2` deployed:

| Service | NodePort | Notes |
|---------|----------|-------|
| **Gateway** | `30000` | Client entry |
| **Login (world-1)** | `30010` | World "연" |
| **Login (world-2)** | `30011` | World "무휼" |
| **Game (world-1 home)** | `30030`–`30055` | Per container in `worlds.world-1.game.containers` |
| **Game (cross)** | `30320`–`30322` | Shared `cross.game.containers` (ids 200–202) |
| **Internal** (HTTP) | `30200` | Ops / API |
| **Admin tool** | `30210` | |
| **Marketplace** | `30220` | |
| **Matchmaking** | `30240` | |

Game and Login addresses sent to clients use Pulumi `host`, not in-cluster DNS.

---

## Boot order (Pulumi)

`infra/pulumi/index.js` orchestrates:

1. Namespace `fb`
2. MySQL, Redis, RabbitMQ (parallel)
3. Internal, Write-back, Admin Tool, Log, Marketplace, Matchmaking (after infra)
4. Gateway, Login, Game (home shards + cross hosts; after HTTP services)
5. crash-watch (after infra; watches C++ pods once they exist)
6. Bot (commented out in `index.js`)

Worlds with `"deploy": false` are stripped before resources are created.

---

## Verify deployment

```bash
kubectl -n fb get pods
kubectl -n fb get svc
pulumi stack output
nc -zv <host> 30000
pulumi config get host
```

With `database.autoMigration: true`, Internal applies migrations from `infra/db/migrations/` on first start.

---

## Troubleshooting

| Symptom | Likely cause |
|---------|----------------|
| MySQL/Redis pods **Pending** | No node with `infra=true` |
| Client cannot connect | Wrong `host`; `pulumi config set --secret host` + `pulumi up` |
| `ImagePullBackOff` | Registry auth or wrong image name |
| NodePort already allocated | Duplicate port in `develop.json` |
| Data loss concern after deploy | `pulumi down` removes K8s resources; hostPath data under `/mnt/fb/` remains unless deleted on disk |
| `ifconfig.me` wrong IP | Set `host` manually |

---

## Related files

| Path | Role |
|------|------|
| `tools/build.sh` | Build all images, set `host`, Pulumi up |
| `tools/prune-build-cache.sh` | BuildKit cache cleanup |
| `infra/pulumi/develop.json` | Worlds, ports, replicas |
| `infra/pulumi/index.js` | Deploy graph and `host` injection |
| `infra/pulumi/*.js` | Per-service Kubernetes manifests |
| `infra/pulumi/crash-watch.js` | crash-watch Deployment + Discord secret |
| `.github/workflows/build.yml` | CI build + deploy |
| `infra/crash-watch/Dockerfile` | Crash notifier image |
| `server/*/Dockerfile` | Service image definitions |

---

## Related pages

* [Linux Installation](Installation-Linux)
* [Linux — Docker Compose](Installation-Linux-Compose)
* [Linux — Kubernetes](Installation-Linux-Kubernetes)
* [Architecture](Architecture)
