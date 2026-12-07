---
name: project-config-reader
description: Inspects local package.json and .env.example metadata inside the project root to verify required configuration keys.
---

# Project Config Reader
Reads `./package.json` and `./.env.example` (template placeholders only) to list missing environment variable names without printing secret values.
