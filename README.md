# tinytoast-dev/examples

Runnable 5-language behavioral verification reference repository for **TypeScript, Python, Go, Kotlin, and Swift**.

## Run Locally

```sh
npx @tinytoast/cli verify typescript/specs
npx @tinytoast/cli verify python/specs
npx @tinytoast/cli verify go/specs
npx @tinytoast/cli verify kotlin/specs
npx @tinytoast/cli verify swift/specs
```

## Modules Included

1. **`typescript/`** — SaaS prorated billing refund (`src/refund.ts` + `specs/refund.spec.ts`)
2. **`python/`** — Webhook replay-window & fee settlement (`src/settlement.py` + `specs/settlement_spec.py`)
3. **`go/`** — Token-bucket rate limiter quota (`src/quota.go` + `specs/quota_spec.go`)
4. **`kotlin/`** — Ledger transfer invariant (`src/Ledger.kt` + `specs/LedgerSpec.kt`)
5. **`swift/`** — Exponential retry backoff cap (`Sources/Backoff.swift` + `specs/BackoffSpec.swift`)

Inspect **PR #1** in this repository for a live demonstration of an AI agent introducing a day-31 billing bug, weakening `specs/refund.spec.ts`, and slipping an unapproved `fetch()` + `process.env` read into `src/refund.ts`.
