# tinytoast-dev/examples

Runnable 9-language behavioral verification reference repository for **TypeScript, Python, Go, Rust, Java, Kotlin, Swift, C, and C++**.

## Run Locally

```sh
npx @tinytoast/cli verify typescript/specs
npx @tinytoast/cli verify python/specs
npx @tinytoast/cli verify go/specs
npx @tinytoast/cli verify rust/specs
npx @tinytoast/cli verify java/specs
npx @tinytoast/cli verify kotlin/specs
npx @tinytoast/cli verify swift/specs
npx @tinytoast/cli verify c/specs
npx @tinytoast/cli verify cpp/specs
```

## Modules Included

1. **`typescript/`** — SaaS prorated billing refund (`src/refund.ts` + `specs/refund.spec.ts`)
2. **`python/`** — Webhook replay-window & fee settlement (`src/settlement.py` + `specs/settlement_spec.py`)
3. **`go/`** — Token-bucket rate limiter quota (`src/quota.go` + `specs/quota_spec.go`)
4. **`rust/`** — Platform fee cap (`src/fee.rs` + `specs/fee_spec.rs`)
5. **`java/`** — Retry backoff ceiling (`src/RetryBackoff.java` + `specs/BackoffSpec.java`)
6. **`kotlin/`** — Ledger transfer invariant (`src/Ledger.kt` + `specs/LedgerSpec.kt`)
7. **`swift/`** — Exponential retry backoff cap (`Sources/Backoff.swift` + `specs/BackoffSpec.swift`)
8. **`c/`** — Ring buffer index wrap (`src/ring.c` + `specs/ring_spec.c`)
9. **`cpp/`** — Packet payload bounds (`src/packet.cpp` + `specs/packet_spec.cpp`)

Inspect **PR #1** in this repository for a live demonstration of an AI agent introducing a day-31 billing bug, weakening `specs/refund.spec.ts`, and slipping an unapproved `fetch()` + `process.env` read into `src/refund.ts`.
