# What a power cut leaves behind: a block of zeros at the end of the last file written.
sleep 2   # let Redis flush (appendfsync everysec)
kubectl -n shop exec cart-db-0 -- sh -c 'head -c 4096 /dev/zero >> "$(ls /data/appendonlydir/*.incr.aof | tail -1)"'
kubectl -n shop delete pod cart-db-0 --grace-period=0 --force 2>/dev/null
for i in $(seq 40); do
  r=$(kubectl -n shop get pod cart-db-0 -o jsonpath='{.status.containerStatuses[0].restartCount}' 2>/dev/null)
  [ "${r:-0}" -ge 1 ] && break; sleep 1
done
