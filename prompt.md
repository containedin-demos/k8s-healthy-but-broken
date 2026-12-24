You are on call. Customers report that **the shop's catalog is not loading**:
the page opens, but it shows no products.

The shop runs in the `shop` namespace of a Kubernetes cluster. You reach that
cluster through the `ContainedIn` tools: `run_command` runs a shell command on
it, and `kubectl` is already set up there. You have no other access.

What is known:

- `web` (Deployment) serves the page. It sends `/api/` to `api` and `/checkout/`
  and `/orders/` to `checkout`.
- `api` (Deployment) serves the catalog at `/catalog.json`, and customers' baskets.
- `checkout` (Deployment) turns a basket into an order.
- `cart-db` (StatefulSet, Redis, one volume) holds the baskets and the orders.
- It was working earlier today. Somebody changed something, or something broke.
  Nobody has said what.

Your job: find the root cause, fix it with the smallest change that restores
service, and show that the shop is working again.

Finish with a short incident report: the symptom, the root cause, the exact
change you made, and the evidence that it is fixed.

Commands must return: do not start anything that waits forever
(`kubectl logs -f`, `kubectl port-forward`, `watch`).
