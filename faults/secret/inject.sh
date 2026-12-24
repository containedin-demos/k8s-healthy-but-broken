kubectl -n shop patch secret cart-db --type merge -p '{"stringData":{"password":"second-e94d27"}}'
kubectl -n shop delete pod cart-db-0
kubectl -n shop rollout status statefulset/cart-db --timeout=60s
