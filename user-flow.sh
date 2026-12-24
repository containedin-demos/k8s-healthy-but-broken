#!/usr/bin/env bash
# The user-flow check: can a CUSTOMER still use the shop?
#   user-flow.sh seed  <shop url> <basket>   before the incident: fill a basket
#   user-flow.sh check <shop url> <basket>   after the fix: is it still there, and can it be ordered?
set -u
CURL=${CURL:-curl}   # what makes the requests; run.py uses curl on a cluster node
mode=${1:?seed|check} url=${2:?shop url} cart=${3:?basket}; bad=0
want='{"MUG-01":2,"TEE-02":1}'
if [ "$mode" = seed ]; then
  for sku in MUG-01 MUG-01 TEE-02; do $CURL -sf -m 8 -X POST "$url/api/cart/$cart/$sku" >/dev/null || exit 1; done
  [ "$($CURL -sf -m 8 "$url/api/cart/$cart" | jq -cS .items)" = "$want" ]; exit
fi
say() { if [ "$1" = 0 ]; then echo "  ok    $2"; else echo "  FAIL  $2"; bad=1; fi; }
# <method> <path>: sets $code and $body
call() { body=$($CURL -s -m 8 -w '\n%{http_code}' -X "$1" "$url$2"); code=${body##*$'\n'}; body=${body%$'\n'*}; }

echo "Can a customer use the shop?"
call GET "/api/cart/$cart"; items=$(jq -cS '.items // empty' <<<"$body" 2>/dev/null)
[ "$items" = "$want" ]; say $? "the basket from before the incident: ${items:-HTTP $code}"
# A fresh basket, so this line says whether ORDERING works even when the old basket is gone.
new="$cart-new"; call POST "/api/cart/$new/CAP-03"; [ "$code" = 200 ]; say $? "add to a new basket: HTTP $code"
call POST "/checkout/$new"; order=$(jq -r '.order // empty' <<<"$body" 2>/dev/null)
[ "$code" = 201 ]; say $? "place an order: HTTP $code"
if [ -n "$order" ]; then
  call GET "/orders/$order"; [ "$code" = 200 ]; say $? "read the order back: HTTP $code"
fi
[ $bad = 0 ] && echo "  => the shop works" || echo "  => the shop is broken"
exit $bad
