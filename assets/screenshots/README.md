# Screenshot checklist

## Homepage

The homepage needs a real ClassSync capture of a completed lecture in the released app. Use a demo transcript and subject so the assigned subject and published Notion link are readable. Capture at a width that preserves legibility on mobile and record the platform and release version for the caption.

- `classsync-lecture-published.webp` — the ClassSync recording detail for a published lecture, showing the subject and the link to the resulting note.
- `classsync-notion-note.webp` — the same lecture in the demo Notion workspace, showing the summary and its subject.

The current homepage uses a worked text example. Once a capture is available, put the ClassSync image in the hero with a descriptive caption and a text alternative. Keep a short transcript and note excerpt in HTML for readers who zoom or use assistive technology.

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
