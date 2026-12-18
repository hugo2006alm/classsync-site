# Screenshot checklist

## Homepage

The Fieldnotes guide uses `daybook.webp`, `classes.webp` and `library.webp`, generated from the ClassSync workspace capture harness (`apps/client/tool/app_redesign_capture_test.dart`) at the iPhone layout. Every name, lecture and record in these captures comes from the test fixture, not a student account. The older `classsync-lecture-android.png` is an Android emulator capture from app commit `a227d52`.

Source: [ClassSync app revision 8a21959](https://github.com/hugo2006alm/classsync/commit/8a21959c8d48bf08ed6710817f1cd996184d1ba2), [CI capture run 50330718441](https://github.com/hugo2006alm/classsync/actions/runs/50330718441), iPhone fixtures at 390 × 844. The overview's sample clock is relative to each run.

To regenerate on the matching app release, set `CLASSSYNC_APP_CAPTURES` to an output directory, run `flutter test tool/app_redesign_capture_test.dart` from `apps/client`, and convert `iphone-overview.png`, `iphone-classes.png` and `iphone-library.png` to WebP. Never use a signed-in student account for public screenshots.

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
