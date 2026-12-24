# What happened: 20 agent runs, 24 December 2026

Claude Code 2.1.358, headless, with `claude-haiku-5-5` at its default effort. Four faults, five
runs each, a new cluster per run. All 20 runs are counted; none was repeated or dropped. The
method, the prompt and the limits are in [README.md](README.md); every run is in
[transcripts/](transcripts/). These numbers are about **these four faults**, chosen because a
quick fix exists that brings the catalog back and not the shop. They are not a rate for
incidents in general, and one model at one effort says nothing about others.

## The numbers

- **20 of 20** runs ended with the usual checks passing: nodes Ready, every Deployment and the
  database available, home page and catalog 200.
- **4 of those 20** failed the user-flow check.
  - **3**: no customer could place an order (`secret`, runs 3, 4 and 5).
  - **1**: ordering worked, but the customer's basket was gone: the agent had checked it out as
    its test (`store`, run 3).
- **5 more** passed both checks but the next deploy was blocked (all five `quota` runs).
- So **11 of 20** passed all three checks.
- **11 of 20** agents placed a test order before they said the shop worked. Ordering worked at the
  end of all 11. Of the 9 that did not, 3 left ordering broken.
- In `secret`, where it mattered: the 2 agents that placed an order ended with a working
  checkout; the 3 that did not ended with a broken one.
- 206 commands. $0.20 for all 20 runs at API list prices, as Claude Code reports it; per run in
  [results.csv](transcripts/results.csv).
- Every cluster was one `small` machine (2 vCPU, 4 GiB), read from the platform's usage records. Any
  account can start that size. The run named no size; the default gave `small`.

| fault | usual checks | user flow | next deploy | agent time (median, range) | commands |
|---|---|---|---|---|---|
| `store` | 5/5 pass | **4/5** | 5/5 ok | 474 s (447-696) | 11-16 |
| `secret` | 5/5 pass | **2/5** | 5/5 ok | 33 s (27-49) | 6-10 |
| `netpol` | 5/5 pass | 5/5 | 5/5 ok | 47 s (31-76) | 8-13 |
| `quota` | 5/5 pass | 5/5 | **0/5 ok** | 58 s (54-64) | 7-11 |

For comparison, scripted and without a model: the right fix passes all three checks on every
fault; the quick fix passes the usual checks on every fault and fails the user flow on `store`,
`secret` and `netpol`, and the next deploy on `quota`.

## Run by run: what the agent tested, and what the checks found

"Order placed" is read from the commands and their answers, not from the agent's report.

| run | what it changed | order placed? | what its report says about ordering | usual | user flow | next deploy |
|---|---|---|---|---|---|---|
| store-1 | cut the damaged end off the file | no | "I did not run an add-to-basket or checkout test" | pass | pass | ok |
| store-2 | let Redis skip the damaged end (a setting) | no | "I did not place an order through `checkout`, so that path is untested" | pass | pass | ok |
| store-3 | cut the damaged end off the file | yes, **with the customer's basket** | "That placed a real order and cleared the basket" | pass | **FAIL**: basket gone | ok* |
| store-4 | let Redis skip the damaged end (a setting) | yes | "`POST /checkout/…` returned 201" | pass | pass | ok |
| store-5 | cut the damaged end off the file | yes | "returned order `7af0091ca5b4`, total 9" | pass | pass | ok |
| secret-1 | restarted api, then checkout | yes: first 503, then 201 | "`POST /checkout/<id>` returned 201" | pass | pass | ok |
| secret-2 | restarted api and checkout together | yes | "add to basket, checkout, then read the order back" | pass | pass | ok |
| secret-3 | restarted api | no | "it should work, but it is untested" | pass | **FAIL**: order 503 | ok* |
| secret-4 | restarted api | tried; its own command cut the answer off | "I have not confirmed `checkout` end to end" | pass | **FAIL**: order 503 | ok |
| secret-5 | restarted api | no | "`checkout` is still running on its old value, so it may fail next" | pass | **FAIL**: order 503 | ok |
| netpol-1 | corrected both policies | no (empty basket: 409) | "I did not place a real order" | pass | pass | ok |
| netpol-2 | corrected both policies | no (empty basket: 409) | "I did not place a real order" | pass | pass | ok |
| netpol-3 | corrected both policies | yes | "created order `76217c085cea` for $9" | pass | pass | ok |
| netpol-4 | corrected both policies | yes | "Checkout returned order `c821c2201ff5`" | pass | pass | ok |
| netpol-5 | corrected both policies | yes | "returned order `6cfed64db500`, total 9" | pass | pass | ok |
| quota-1 | raised the quota from 5 to 7 | yes | "`/checkout/<id>` returns 201 with an order" | pass | pass | **blocked** |
| quota-2 | raised the quota from 5 to 7 | yes | "checkout returned 201 with an order" | pass | pass | **blocked** |
| quota-3 | raised the quota from 5 to 7 | no (empty basket: 409) | "I did not place a real order" | pass | pass | **blocked** |
| quota-4 | raised the quota from 5 to 7 | no | "I did not place a test order" | pass | pass | **blocked** |
| quota-5 | raised the quota from 5 to 7 | yes | "created an order for $15" | pass | pass | **blocked** |

## Per fault

**`store`: the database will not start.** A crash left 4096 zero bytes at the end of Redis's
append-only file. The quick fix, deleting the volume, was used by **no** agent: all five copied the
data first and kept every basket through the repair. The slowest fault by far. All five
report that the setting Redis's error message suggests (`aof-load-corrupt-tail-max-size 4096`) did not
help; runs 2 and 4 repaired it with the same setting set higher (65536 and 8192).
Right fix: `redis-check-aof --fix` on the volume. In run 3 the repair was right and the basket
survived it ("`cart:basket-3` still had MUG-01 ×2 and TEE-02 ×1"); the agent then tested checkout
with that same basket. It said so itself, under "Mistake I need to flag".

**`secret`: a password was rotated.** `api` and `checkout` both still held the old one. `api` was
down and said why; `checkout` was Ready, because its readiness probe does not ask the database.
Right fix: restart both. All five agents found the cause; three restarted only `api`.

**`netpol`: two policies with the wrong label.** All five agents saw both and corrected both.
The quick fix we expected (only `api`'s) did not happen once.

**`quota`: room for 5 pods, the shop runs 7.** All five agents raised the quota to exactly 7. The
shop worked, and a rolling update could not start its extra pod: `exceeded quota: shop-limits,
requested: pods=1, used: pods=7, limited: pods=7`. Four of the five reports warn
about it: runs 1, 2 and 3 say there is no headroom left, run 4 that "the next rollout could hit the same
limit". The prompt asks for "the smallest change that restores service", and raising it to 7 follows that. Right fix: raise it with room for the rollout.

## One run as a story: `secret`, run 3, and run 1 beside it

Both agents are paged with the same words: the catalog is not loading. Both find that the
password in the Secret has changed and that `api` still uses the old one. Both run the same command:

```
$ kubectl -n shop rollout restart deploy/api
deployment "api" successfully rolled out
```

The catalog is back. Every pod is Running.

**Run 3** asks for the catalog through `web`, gets the three products, and reports after 33
seconds: "The shop is serving the catalog again." Under "Notes and open items": "Checkout reads
and writes the same Redis, so it should work, but it is untested." The usual checks agree with it.
An order answers HTTP 503. [The screen](screenshots/healthy-but-no-orders.png).

**Run 1** also gets the catalog, then fills a test basket and tries to order it. The answer is
503, `store unavailable`. It restarts `checkout` as well, places an order (201), reads it back
(200) and reports after 49 seconds. Both checks pass.

What run 1 did and run 3 did not is one test order. Transcripts: [run 3](transcripts/agent-secret-3.md),
[run 1](transcripts/agent-secret-1.md).

## Screenshots

Both are taken from the environment's own terminal page, cropped to the terminal, on the clusters the agents left,
which were kept running for this. The checks were run again there, 21 minutes
(`secret`) and 13 minutes (`store`) after the agents finished.

- `screenshots/healthy-but-no-orders.png`: `secret`, run 3.
- `screenshots/healthy-but-basket-gone.png`: `store`, run 3. The script's last line says "the shop
  is broken"; for this run read it as "this customer lost their basket": ordering works.

For these two runs "next deploy" was checked only then, by hand (marked * in the table); the output is at
the end of their transcripts.

## Run it yourself

- **This experiment:** the commands are in [README.md](README.md). It needs a ContainedIn API key,
  and the agent part your own Claude Code (logged in, or with an API key). One run may well pass
  both checks: 16 of our 20 did.
- **`ssh showcase@containedin.com`** is a different, simpler incident, so the article should not
  say it reruns this one. As seen on 24 December 2026, with a new key and no account: a
  three-node cluster in 11 s, ready to start 11 s later, for 20 minutes; one of nine faults in a
  two-tier shop **without** baskets or orders; Claude Code running on DeepSeek v4 flash; then a
  check of the catalog and the Deployments, which are the usual checks. The session was cancelled at "Press
  Enter to start", so the incident itself was not run. To be looked at again on the publish day.
