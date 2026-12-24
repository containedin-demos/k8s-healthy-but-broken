# Throw the broken volume away and let the StatefulSet make a new one.
kubectl -n shop delete pvc data-cart-db-0 --wait=false
kubectl -n shop delete pod cart-db-0
kubectl -n shop rollout status statefulset/cart-db --timeout=120s
