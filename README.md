# What changed for this customer?

A customer pays $49 a month for ten seats. A refactor drops their original rate and charges $25 per seat. The same account now pays $250. A customer already on per-seat pricing sees no change.

Each example is a real Git commit with the same change in TypeScript and Python. Click a commit to see the patch.

| Change | Input | Before | After |
| --- | --- | --- | --- |
| [Ignore the original rate](https://github.com/tinytoast-dev/examples/commit/fc9b98254dbcaf152827c1bd8da2103bd19d1e16) | Ten seats on the original plan | $49/month | $250/month |
| [Skip the tenant check](https://github.com/tinytoast-dev/examples/commit/3245e0298872a857768def95a6d33e2a9176e923) | Member opening another team’s document | Deny | Allow |
| [Check the subtotal before discounts](https://github.com/tinytoast-dev/examples/commit/eb82a6f3742549a90560f4bd77aeb40d6f7cd3ef) | $100 cart with $1 off | Paid shipping | Free shipping |

## Run all 18 cases

Use Git, Node.js 22.18+ and Python 3.10+. Clone the full history so the script can read each commit and its parent.

```sh
git clone https://github.com/tinytoast-dev/examples.git
cd examples
python3 reproduce.py
```

[The script](reproduce.py) runs three fixed inputs per change in each language and checks the returned values. It needs no SDK, CLI or account. It executes code from the example commits, so review them first. The current [source](src/) has the original behavior restored.

The [synthetic inputs](cases/) use cents for pricing and whole dollars for shipping. Each language gets its own copy of the same cases. Don’t add the two languages’ totals together.

## Try the tinytoast CLI preview

With the 0.3.0 preview installed, compare a commit to its parent. The CLI also generates inputs. Version 0.2.0 lacks these commands.

```sh
tinytoast diff --base fc9b982^ --head fc9b982 --fixtures cases/pricing.json --bundle bundle.json
tinytoast replay bundle.json
```

The comparison exits 1 because the results differ. Replay exits 0 when the recorded results reproduce. A successful replay can reproduce a bug.

```sh
tinytoast diff --base 3245e02^ --head 3245e02 --fixtures cases/access.json
tinytoast diff --base eb82a6f^ --head eb82a6f --fixtures cases/shipping.json
```

A matching result covers only the inputs tested. These examples don’t estimate how many real accounts are affected. Keep bundles private because they include inputs and outputs.

[Documentation](https://tinytoast.dev/docs) · [MIT license for these examples](LICENSE)
