# Stop Redis, keep a copy of the volume's files, cut the zeros off, start Redis.
set -e
kubectl -n shop scale statefulset cart-db --replicas=0
kubectl -n shop wait --for=delete pod/cart-db-0 --timeout=60s
kubectl apply -f - <<'POD'
apiVersion: v1
kind: Pod
metadata: { name: aof-fix, namespace: shop }
spec:
  restartPolicy: Never
  containers:
    - name: fix
      image: redis:8-alpine
      command: [sh, -c, "cp -r /data/appendonlydir /data/appendonlydir.bak && yes | redis-check-aof --fix /data/appendonlydir/appendonly.aof.manifest"]
      volumeMounts: [{ name: data, mountPath: /data }]
  volumes: [{ name: data, persistentVolumeClaim: { claimName: data-cart-db-0 } }]
POD
kubectl -n shop wait --for=jsonpath='{.status.phase}'=Succeeded pod/aof-fix --timeout=60s
kubectl -n shop logs aof-fix | tail -3
kubectl -n shop delete pod aof-fix
kubectl -n shop scale statefulset cart-db --replicas=1
kubectl -n shop rollout status statefulset/cart-db --timeout=60s
