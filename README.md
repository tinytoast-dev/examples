# tinytoast-dev/examples

Runnable 9-language behavioral verification reference repository for **TypeScript, Python, Go, Rust, Java, Kotlin, Swift, C, and C++**.

## Pick a contract

| Level | Example | Try breaking it |
| --- | --- | --- |
| Starter | [Refund cap](typescript/src/refund.ts) · [spec](typescript/specs/refund.spec.ts) | Divide by 30 and remove the cap. Check day 31. |
| Boundary | [Wire approval](typescript/src/wire.ts) · [spec](typescript/specs/wire.spec.ts) | Change the strict comparison to include $10 million. One person can now release the wire. |
| Domain model | [Patient export](python/src/records.py) · [spec](python/specs/records_spec.py) | Change `and` to `or`. An assigned staff member can export records after consent is revoked. |
| State transitions | [Payout retry](typescript/src/payout.ts) · [spec](typescript/specs/payout.spec.ts) | Remove the settled-state guard. A retry can pay the same batch twice. |

These are fictional policies. Each example runs locally without sending money or accessing patient data.

The payout example models up to 100,000 payments of $10,000 each. Retrying a settled batch at that size would duplicate $1 billion in payouts. The contract checks the amount to send on this attempt, including the zero-dollar decision while a previous attempt is unresolved.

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

## More examples by language

1. **`typescript/`** — SaaS prorated billing refund (`src/refund.ts` + `specs/refund.spec.ts`)
2. **`python/`** — Fee settlement (`src/settlement.py` + `specs/settlement_spec.py`)
3. **`go/`** — Token-bucket rate limiter quota (`src/quota.go` + `specs/quota_spec.go`)
4. **`rust/`** — Platform fee cap (`src/fee.rs` + `specs/fee_spec.rs`)
5. **`java/`** — Retry backoff ceiling (`src/RetryBackoff.java` + `specs/BackoffSpec.java`)
6. **`kotlin/`** — Ledger transfer invariant (`src/Ledger.kt` + `specs/LedgerSpec.kt`)
7. **`swift/`** — Exponential retry backoff cap (`Sources/Backoff.swift` + `specs/BackoffSpec.swift`)
8. **`c/`** — Ring buffer index wrap (`src/ring.c` + `specs/ring_spec.c`)
9. **`cpp/`** — Packet payload bounds (`src/packet.cpp` + `specs/packet_spec.cpp`)

Inspect **PR #1** in this repository for a live demonstration of an AI agent introducing a day-31 billing bug, weakening `specs/refund.spec.ts`, and slipping an unapproved `fetch()` + `process.env` read into `src/refund.ts`.
