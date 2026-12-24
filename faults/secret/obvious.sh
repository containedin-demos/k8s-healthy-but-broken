# Restart the thing that is not Ready.
kubectl -n shop rollout restart deployment/api
kubectl -n shop rollout status deployment/api --timeout=90s
