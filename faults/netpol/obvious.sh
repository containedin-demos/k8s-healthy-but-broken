# Correct the policy in front of the thing that was reported.
kubectl -n shop patch networkpolicy api-allow-frontend --type json -p '[{"op":"replace","path":"/spec/ingress/0/from/0/podSelector/matchLabels/app","value":"web"}]'
