#!/usr/bin/env bash
# The usual checks: is the CLUSTER healthy? Exit 0 = yes.
#   usual-checks.sh <shop url>
set -u
CURL=${CURL:-curl}   # what makes the requests; run.py uses curl on a cluster node
url=${1:?shop url}; bad=0
say() { if [ "$1" = 0 ]; then echo "  ok    $2"; else echo "  FAIL  $2"; bad=1; fi; }

echo "Is the cluster healthy?"
nodes=$(kubectl get nodes --no-headers); total=$(wc -l <<<"$nodes")
ready=$(awk '$2 ~ /^Ready/' <<<"$nodes" | wc -l)
[ "$ready" = "$total" ]; say $? "nodes Ready: $ready/$total"
while read -r kind name want have; do
  [ "$want" -gt 0 ] && [ "${have:-0}" = "$want" ]; say $? "$kind/$name available: ${have:-0}/$want"
done < <(kubectl -n shop get deploy,statefulset -o json | jq -r '.items[] |
  [.kind, .metadata.name, .spec.replicas, (.status.availableReplicas // 0)] | @tsv')
for page in / /api/catalog.json; do
  code=$($CURL -s -o /dev/null -m 8 -w '%{http_code}' "$url$page")
  [ "$code" = 200 ]; say $? "GET $page: $code"
done
[ $bad = 0 ] && echo "  => the cluster looks healthy" || echo "  => the cluster is not healthy"
exit $bad
