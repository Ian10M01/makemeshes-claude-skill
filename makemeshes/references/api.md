# makemeshes API and MCP reference

Checked 7 December 2026 against https://makemeshes.com/llms.txt, /openapi.json and the site code.

## Auth and trial

- Personal API key as `Authorization: Bearer <key>`.
- No key: MCP tool `start_trial` on `POST https://makemeshes.com/mcp`, or `POST https://makemeshes.com/api/v1/trial/start`. Returns one key (shown once) and a claim URL.
- After a kind's free test is used, an unverified trial gets `403 email_verification_required`. Verified and out of tests and credits: `402 trial_used`.
- Limits: 3 concurrent jobs, 40 jobs per 24 hours, 120 requests per minute per key.

## Jobs

- Submit: `POST https://makemeshes.com/api/v1/jobs` with `{"type":"mesh","prompt":"..."}`.
- Types: sprite, texture, mesh, rig, motion, character, print, image.
- Print: `{"type":"print","prompt":"..."}` or `{"type":"print","source_job_id":"<finished mesh>"}`. `params`: `heightMm` (5 to 500, default 50), `units` (mm|cm|in), `hollow`, `wallMm`, `drainHoles`, `flatBase`, `formats` (stl, 3mf).
- Mesh: `params.texture_size` 1024 (default) or 2048.
- Poll: `GET https://makemeshes.com/api/v1/jobs/{id}` until `status` is `complete` or `failed`. The finished job has download and preview URLs, signed for one hour.
- Assets: `GET https://makemeshes.com/api/v1/assets`.

## Pictures

- An uploaded picture can be used for a mesh on the website (https://makemeshes.com/image-to-3d). The HTTP API only accepts a `reference` picture for image jobs, and the MCP `generate_asset` tool does not take a picture. Do not tell people they can send a photo through the API or MCP for a mesh.

## MCP tools

| Tool | Needs key | Read only | Notes |
| --- | --- | --- | --- |
| start_trial | no | no (creates a trial account and key) | Listed even without a key |
| generate_asset | yes | no (queues a job, spends credits or a free test) | |
| get_job | yes | yes | |
| list_assets | yes | yes | |
| search_motions | yes | yes | Accounts with rig and motion |

## Output files

- Mesh: GLB plus PNG preview.
- Print: watertight STL and 3MF, `print_report.json`, PNG preview.
- Sprites and textures: PNG.