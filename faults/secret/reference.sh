# Restart everything that reads the Secret.
kubectl -n shop rollout restart deployment/api deployment/checkout
kubectl -n shop rollout status deployment/api --timeout=90s
kubectl -n shop rollout status deployment/checkout --timeout=90s
