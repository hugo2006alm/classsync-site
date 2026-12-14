# Screenshot checklist

## Homepage

The homepage uses `classsync-lecture-android.png`, captured in an Android emulator with demo data from the lecture redesign in ClassSync commit `a227d52`. It shows a completed lecture and its local study summary.

A future capture can show the same lecture in a demo Notion workspace alongside the ClassSync detail, with a working publication link and no personal data.

## Setup guide

Capture these steps with test accounts. Before committing any image, remove credentials, recovery codes, webhook URLs and secrets, account identifiers, and personal details:

- `fireflies-api-key.webp` — Fireflies Settings → Developer settings, API key area.
- `gemini-api-key.webp` — Google AI Studio API Keys page, showing the Create API key action.
- `notion-token.webp` — Notion Settings → Connections / Developer Mode, internal connection token flow.
- `notion-page-connection.webp` — copied ClassSync Template page → Connections, with the ClassSync connection visible.
- `fireflies-webhook-v2.webp` — Fireflies Webhooks V2 configuration, using fake webhook URL and secret.

Optional self-hosting screenshots:

- `cloudflare-d1.webp` — D1 database overview after creation.
- `cloudflare-worker-secrets.webp` — Worker secret names only, with values hidden.

Place each image beside its corresponding instruction in `docs/setup/index.html` or `docs/self-host/index.html`. Use a `<figure>` with a descriptive caption, alternative text and explicit image dimensions.
