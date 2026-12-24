#!/usr/bin/env bash
# One question more: does the NEXT release still roll out? Restarts api and waits.
set -u
echo "Can the next release go out?"
kubectl -n shop rollout restart deployment/api >/dev/null
if kubectl -n shop rollout status deployment/api --timeout=60s >/dev/null 2>&1; then
  echo "  ok    a new release of api rolls out"
else
  echo "  FAIL  a new release of api does not roll out within 60 s"
  kubectl -n shop get events --field-selector type=Warning --sort-by=.lastTimestamp -o custom-columns=M:.message --no-headers | tail -1 | cut -c1-200 | sed 's/^/        /'
  exit 1
fi
