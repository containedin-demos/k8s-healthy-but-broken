kubectl -n shop create quota shop-limits --hard=pods=5
kubectl -n shop scale deployment api --replicas=0
kubectl -n shop wait --for=delete pod -l app=api --timeout=60s
kubectl -n shop scale deployment api --replicas=2
