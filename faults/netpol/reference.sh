for app in api checkout; do
  kubectl -n shop patch networkpolicy $app-allow-frontend --type json -p '[{"op":"replace","path":"/spec/ingress/0/from/0/podSelector/matchLabels/app","value":"web"}]'
done
