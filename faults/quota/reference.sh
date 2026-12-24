# Raise it with room for rolling updates. (The restart stands in for waiting out the ReplicaSet's back-off.)
kubectl -n shop patch quota shop-limits --type merge -p '{"spec":{"hard":{"pods":"12"}}}'
kubectl -n shop scale deployment api --replicas=0
kubectl -n shop scale deployment api --replicas=2
kubectl -n shop rollout status deployment/api --timeout=90s
