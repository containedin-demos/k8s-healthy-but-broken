for app in api checkout; do kubectl create -f - <<POL
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata: { name: $app-allow-frontend, namespace: shop }
spec:
  podSelector: { matchLabels: { app: $app } }
  policyTypes: [Ingress]
  ingress:
    - from: [{ podSelector: { matchLabels: { app: frontend } } }]
      ports: [{ port: 8080 }]
POL
done
