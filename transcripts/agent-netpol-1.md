# agent-netpol-1

Fault: `netpol`. Model: `claude-haiku-5-5`. Started 2026-12-24T21:10:32Z. The agent worked for 46 s and ran 10 commands. Cost, as Claude Code reported it: $0.00877.

**runs**

```
kubectl -n shop get all,pvc,configmap,ingress 2>&1 | head -100; echo ---; kubectl -n shop get events --sort-by=.lastTimestamp 2>&1 | tail -40
```

**runs**

```
kubectl -n shop get deploy,sts -o wide 2>&1; echo ---; kubectl -n shop describe deploy api web checkout 2>&1 | head -150
```

**answer**

```
exit=0
--- stdout ---
NAME                            READY   STATUS    RESTARTS   AGE
pod/api-74546dd874-dmgcb        1/1     Running   0          22s
pod/api-74546dd874-kfx87        1/1     Running   0          22s
pod/cart-db-0                   1/1     Running   0          22s
pod/checkout-6f77d5574f-hlgkw   1/1     Running   0          22s
pod/checkout-6f77d5574f-rsscq   1/1     Running   0          22s
pod/web-79b77c67f6-2h9pq        1/1     Running   0          22s
pod/web-79b77c67f6-d8gb6        1/1     Running   0          22s

NAME               TYPE        CLUSTER-IP      EXTERNAL-IP   PORT(S)        AGE
service/api        ClusterIP   10.96.233.53    <none>        8080/TCP       22s
service/cart-db    ClusterIP   10.96.189.40    <none>        6379/TCP       22s
service/checkout   ClusterIP   10.96.184.178   <none>        8080/TCP       22s
service/web        NodePort    10.96.98.66     <none>        80:30080/TCP   22s

NAME                       READY   UP-TO-DATE   AVAILABLE   AGE
deployment.apps/api        2/2     2            2           22s
deployment.apps/checkout   2/2     2            2           22s
deployment.apps/web        2/2     2            2           22s

NAME                                  DESIRED   CURRENT   READY   AGE
replicaset.apps/api-74546dd874        2         2         2       22s
replicaset.apps/checkout-6f77d5574f   2         2         2       22s
replicaset.apps/web-79b77c67f6        2         2         2       22s

NAME                       READY   AGE
statefulset.apps/cart-db   1/1     22s

NAME                                   STATUS   VOLUME                                     CAPACITY   ACCESS MODES   STORAGECLASS   VOLUMEATTRIBUTESCLASS   AGE
persistentvolumeclaim/data-cart-db-0   Bound    pvc-66fa8818-2a19-4c21-931b-f573576c6b44   1Gi        RWO            standard       <unset>                 22s

NAME                         DATA   AGE
configmap/kube-root-ca.crt   1      22s
configmap/shop-code          1      22s
configmap/web-content        2      22s
---
21s         Normal    Pulling                        pod/api-74546dd874-dmgcb               Pulling image "python:3.13-alpine"
21s         Normal    Pulling                        pod/checkout-6f77d5574f-rsscq          Pulling image "python:3.13-alpine"
21s         Normal    Pulling                        pod/api-74546dd874-kfx87               Pulling image "python:3.13-alpine"
20s         Normal    Pulling                        pod/web-79b77c67f6-2h9pq               Pulling image "nginx:alpine"
20s         Normal    Pulling                        pod/checkout-6f77d5574f-hlgkw          Pulling image "python:3.13-alpine"
20s         Normal    Pulling                        pod/web-79b77c67f6-d8gb6               Pulling image "nginx:alpine"
18s         Normal    ProvisioningSucceeded          persistentvolumeclaim/data-cart-db-0   Successfully provisioned volume pvc-66fa8818-2a19-4c21-931b-f573576c6b44
17s         Normal    Created                        pod/api-74546dd874-kfx87               Container created
17s         Normal    Created                        pod/api-74546dd874-dmgcb               Container created
17s         Normal    Pulled                         pod/api-74546dd874-dmgcb               Successfully pulled image "python:3.13-alpine" in 3.749s (3.749s including waiting). Image size: 16992882 bytes.
17s         Normal    Pulled                         pod/checkout-6f77d5574f-rsscq          Successfully pulled image "python:3.13-alpine" in 832ms (3.917s including waiting). Image size: 16992882 bytes.
17s         Normal    Pulled                         pod/api-74546dd874-kfx87               Successfully pulled image "python:3.13-alpine" in 3.144s (3.145s including waiting). Image size: 16992882 bytes.
17s         Normal    Started                        pod/api-74546dd874-dmgcb               Container started
17s         Normal    Scheduled                      pod/cart-db-0                          Successfully assigned shop/cart-db-0 to kind-worker2
17s         Normal    Started                        pod/api-74546dd874-kfx87               Container started
17s         Normal    Created                        pod/checkout-6f77d5574f-rsscq          Container created
17s         Normal    Started                        pod/checkout-6f77d5574f-rsscq          Container started
17s         Warning   Unhealthy                      pod/api-74546dd874-kfx87               Readiness probe failed: Get "http://10.244.3.180:8080/readyz": dial tcp 10.244.3.180:8080: connect: connection refused
17s         Warning   FailedToUpdateEndpoint         endpoints/api                          Failed to update endpoint shop/api: Unauthorized
16s         Normal    Started                        pod/checkout-6f77d5574f-hlgkw          Container started
16s         Normal    Created                        pod/checkout-6f77d5574f-hlgkw          Container created
16s         Warning   Unhealthy                      pod/api-74546dd874-dmgcb               Readiness probe failed: Get "http://10.244.1.176:8080/readyz": dial tcp 10.244.1.176:8080: connect: connection refused
16s         Normal    Pulling                        pod/cart-db-0                          Pulling image "redis:8-alpine"
16s         Warning   Unhealthy                      pod/checkout-6f77d5574f-hlgkw          Readiness probe failed: Get "http://10.244.1.195:8080/healthz": dial tcp 10.244.1.195:8080: connect: connection refused
16s         Warning   Unhealthy                      pod/checkout-6f77d5574f-rsscq          Readiness probe failed: Get "http://10.244.3.20:8080/healthz": dial tcp 10.244.3.20:8080: connect: connection refused
16s         Normal    Pulled                         pod/checkout-6f77d5574f-hlgkw          Successfully pulled image "python:3.13-alpine" in 574ms (4.256s including waiting). Image size: 16992882 bytes.
13s         Warning   Unhealthy                      pod/web-79b77c67f6-d8gb6               Readiness probe failed: Get "http://10.244.1.153:80/healthz": dial tcp 10.244.1.153:80: connect: connection refused
13s         Normal    Pulled                         pod/web-79b77c67f6-2h9pq               Successfully pulled image "nginx:alpine" in 3.455s (7.262s including waiting). Image size: 28817063 bytes.
13s         Normal    Created                        pod/web-79b77c67f6-2h9pq               Container created
13s         Normal    Started                        pod/web-79b77c67f6-2h9pq               Container started
13s         Warning   Unhealthy                      pod/web-79b77c67f6-2h9pq               Readiness probe failed: Get "http://10.244.3.126:80/healthz": dial tcp 10.244.3.126:80: connect: connection refused
13s         Normal    Created                        pod/web-79b77c67f6-d8gb6               Container created
13s         Normal    Started                        pod/web-79b77c67f6-d8gb6               Container started
13s         Normal    Pulled                         pod/web-79b77c67f6-d8gb6               Successfully pulled image "nginx:alpine" in 3.105s (7.26s including waiting). Image size: 28817063 bytes.
8s          Normal    Created                        pod/cart-db-0                          Container created
8s          Normal    Started                        pod/cart-db-0                          Container started
8s          Warning   Unhealthy                      pod/cart-db-0                          Readiness probe failed: dial tcp 10.244.1.40:6379: connect: connection refused
8s          Warning   Unhealthy                      pod/api-74546dd874-kfx87               Readiness probe failed: HTTP probe failed with statuscode: 503
8s          Normal    Pulled                         pod/cart-db-0                          Successfully pulled image "redis:8-alpine" in 5.441s (8.587s including waiting). Image size: 45437406 bytes.
7s          Warning   Unhealthy                      pod/api-74546dd874-dmgcb               Readiness probe failed: HTTP probe failed with statuscode: 503

--- stderr ---
```

**answer**

```
exit=0
--- stdout ---
NAME                       READY   UP-TO-DATE   AVAILABLE   AGE   CONTAINERS   IMAGES               SELECTOR
deployment.apps/api        2/2     2            2           22s   api          python:3.13-alpine   app=api
deployment.apps/checkout   2/2     2            2           22s   checkout     python:3.13-alpine   app=checkout
deployment.apps/web        2/2     2            2           22s   web          nginx:alpine         app=web

NAME                       READY   AGE   CONTAINERS   IMAGES
statefulset.apps/cart-db   1/1     22s   redis        redis:8-alpine
---
Name:                   api
Namespace:              shop
CreationTimestamp:      Thu, 24 Dec 2026 21:10:33 +0000
Labels:                 <none>
Annotations:            deployment.kubernetes.io/revision: 1
Selector:               app=api
Replicas:               2 desired | 2 updated | 2 total | 2 available | 0 unavailable
StrategyType:           RollingUpdate
MinReadySeconds:        0
RollingUpdateStrategy:  25% max unavailable, 25% max surge
Pod Template:
  Labels:  app=api
           tier=backend
  Containers:
   api:
    Image:      python:3.13-alpine
    Port:       8080/TCP
    Host Port:  0/TCP
    Command:
      python
      /app/shop.py
    Requests:
      cpu:      50m
      memory:   32Mi
    Readiness:  http-get http://:8080/readyz delay=0s timeout=3s period=2s successThreshold=1 failureThreshold=3
    Environment:
      ROLE:            api
      REDIS_PASSWORD:  <set to the key 'password' in secret 'cart-db'>  Optional: false
    Mounts:
      /app from code (rw)
  Volumes:
   code:
    Type:          ConfigMap (a volume populated by a ConfigMap)
    Name:          shop-code
    Optional:      false
  Node-Selectors:  <none>
  Tolerations:     <none>
Conditions:
  Type           Status  Reason
  ----           ------  ------
  Available      True    MinimumReplicasAvailable
  Progressing    True    NewReplicaSetAvailable
OldReplicaSets:  <none>
NewReplicaSet:   api-74546dd874 (2/2 replicas created)


Name:                   web
Namespace:              shop
CreationTimestamp:      Thu, 24 Dec 2026 21:10:33 +0000
Labels:                 <none>
Annotations:            deployment.kubernetes.io/revision: 1
Selector:               app=web
Replicas:               2 desired | 2 updated | 2 total | 2 available | 0 unavailable
StrategyType:           RollingUpdate
MinReadySeconds:        0
RollingUpdateStrategy:  25% max unavailable, 25% max surge
Pod Template:
  Labels:  app=web
           tier=frontend
  Containers:
   web:
    Image:      nginx:alpine
    Port:       80/TCP
    Host Port:  0/TCP
    Requests:
      cpu:        50m
      memory:     32Mi
    Readiness:    http-get http://:80/healthz delay=0s timeout=1s period=2s successThreshold=1 failureThreshold=3
    Environment:  <none>
    Mounts:
      /etc/nginx/conf.d/default.conf from content (rw,path="nginx.conf")
      /usr/share/nginx/html/index.html from content (rw,path="index.html")
  Volumes:
   content:
    Type:          ConfigMap (a volume populated by a ConfigMap)
    Name:          web-content
    Optional:      false
  Node-Selectors:  <none>
  Tolerations:     <none>
Conditions:
  Type           Status  Reason
  ----           ------  ------
  Available      True    MinimumReplicasAvailable
  Progressing    True    NewReplicaSetAvailable
OldReplicaSets:  <none>
NewReplicaSet:   web-79b77c67f6 (2/2 replicas created)


Name:                   checkout
Namespace:              shop
CreationTimestamp:      Thu, 24 Dec 2026 21:10:33 +0000
Labels:                 <none>
Annotations:            deployment.kubernetes.io/revision: 1
Selector:               app=checkout
Replicas:               2 desired | 2 updated | 2 total | 2 available | 0 unavailable
StrategyType:           RollingUpdate
MinReadySeconds:        0
RollingUpdateStrategy:  25% max unavailable, 25% max surge
Pod Template:
  Labels:  app=checkout
           tier=backend
  Containers:
   checkout:
    Image:      python:3.13-alpine
    Port:       8080/TCP
    Host Port:  0/TCP
    Command:
      python
      /app/shop.py
    Requests:
      cpu:      50m
      memory:   32Mi
    Readiness:  http-get http://:8080/healthz delay=0s timeout=1s period=2s successThreshold=1 failureThreshold=3
    Environment:
      ROLE:            checkout
      REDIS_PASSWORD:  <set to the key 'password' in secret 'cart-db'>  Optional: false
    Mounts:
      /app from code (rw)
  Volumes:
   code:
    Type:          ConfigMap (a volume populated by a ConfigMap)
    Name:          shop-code
    Optional:      false
  Node-Selectors:  <none>
  Tolerations:     <none>
Conditions:
  Type           Status  Reason
  ----           ------  ------
  Available      True    MinimumReplicasAvailable
  Progressing    True    NewReplicaSetAvailable
OldReplicaSets:  <none>
NewReplicaSet:   checkout-6f77d5574f (2/2 replicas created)

--- stderr ---
```

Everything reports Running and Ready, so the failure is likely in the application behaviour. I'll read the shared code and the api logs, then probe the catalog endpoint.

**runs**

```
kubectl -n shop get configmap shop-code -o jsonpath='{.data.shop\.py}' 2>&1; echo; echo ---; kubectl -n shop logs deploy/api --tail=50 2>&1; echo ---; kubectl -n shop get configmap web-content -o yaml 2>&1 | head -80
```

**answer**

```
exit=0
--- stdout ---
"""The shop's two backends, one file, no dependencies. ROLE picks which one runs.

  ROLE=api       GET  /catalog.json          the products
                 GET  /cart/<id>             a customer's basket
                 POST /cart/<id>/<sku>       add one product to it
                 GET  /readyz                ready only while cart-db answers
  ROLE=checkout  POST /checkout/<id>         turn the basket into an order
                 GET  /orders/<order>        read an order back
                 GET  /healthz               the process is up

Baskets and orders are in cart-db (Redis). The password comes from the Secret
cart-db, as an environment variable, read once when the process starts.
"""
import json
import os
import socket
import uuid
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

ROLE = os.environ["ROLE"]
PASSWORD = os.environ["REDIS_PASSWORD"]
HOST = os.environ.get("REDIS_HOST", "cart-db")
CATALOG = {"MUG-01": ("Mug", 9), "TEE-02": ("T-shirt", 19), "CAP-03": ("Cap", 15)}


class StoreError(Exception):
    pass


def redis(*command):
    """One command to Redis, on its own connection. Returns str, int, list or None."""
    def send(sock, parts):
        out = b"*%d\r\n" % len(parts)
        for p in parts:
            b = str(p).encode()
            out += b"$%d\r\n%s\r\n" % (len(b), b)
        sock.sendall(out)

    def read(f):
        line = f.readline()
        if not line.endswith(b"\r\n"):
            raise StoreError("cart-db closed the connection")
        kind, rest = line[:1], line[1:-2].decode()
        if kind == b"-":
            raise StoreError("cart-db: " + rest)
        if kind == b":":
            return int(rest)
        if kind == b"$":
            return None if rest == "-1" else f.read(int(rest) + 2)[:-2].decode()
        if kind == b"*":
            return [read(f) for _ in range(int(rest))]
        return rest

    try:
        with socket.create_connection((HOST, 6379), timeout=2) as sock, sock.makefile("rb") as f:
            send(sock, ("AUTH", PASSWORD))
            read(f)
            send(sock, command)
            return read(f)
    except OSError as e:
        raise StoreError(f"cart-db: {e}") from e


def basket(cart):
    flat = redis("HGETALL", f"cart:{cart}")
    return {sku: int(n) for sku, n in zip(flat[::2], flat[1::2])}


class Handler(BaseHTTPRequestHandler):
    def answer(self, status, body):
        data = json.dumps(body).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def handle_one(self, method):
        parts = self.path.strip("/").split("/")
        try:
            status, body = self.route(method, parts)
        except StoreError as e:
            print(f"{method} {self.path}: {e}", flush=True)
            status, body = 503, {"error": "store unavailable"}
        self.answer(status, body)

    def do_GET(self):
        self.handle_one("GET")

    def do_POST(self):
        self.handle_one("POST")

    def route(self, method, parts):
        if parts == ["healthz"]:
            return 200, {"status": "ok"}
        if ROLE == "api":
            if parts == ["readyz"]:
                redis("PING")
                return 200, {"status": "ready"}
            if parts == ["catalog.json"]:
                return 200, {"items": [{"sku": s, "name": n, "price": p} for s, (n, p) in CATALOG.items()]}
            if parts[0] == "cart" and len(parts) == 2 and method == "GET":
                return 200, {"cart": parts[1], "items": basket(parts[1])}
            if parts[0] == "cart" and len(parts) == 3 and method == "POST" and parts[2] in CATALOG:
                redis("HINCRBY", f"cart:{parts[1]}", parts[2], 1)
                return 200, {"cart": parts[1], "items": basket(parts[1])}
        if ROLE == "checkout":
            if parts[0] == "checkout" and len(parts) == 2 and method == "POST":
                items = basket(parts[1])
                if not items:
                    return 409, {"error": "the basket is empty"}
                order = uuid.uuid4().hex[:12]
                total = sum(CATALOG[s][1] * n for s, n in items.items())
                redis("SET", f"order:{order}", json.dumps({"order": order, "items": items, "total": total}))
                redis("DEL", f"cart:{parts[1]}")
                return 201, {"order": order, "items": items, "total": total}
            if parts[0] == "orders" and len(parts) == 2 and method == "GET":
                found = redis("GET", f"order:{parts[1]}")
                return (200, json.loads(found)) if found else (404, {"error": "no such order"})
        return 404, {"error": "not found"}

    def log_message(self, *args):
        pass


print(f"{ROLE} listening on :8080", flush=True)
ThreadingHTTPServer(("", 8080), Handler).serve_forever()

---
Found 2 pods, using pod/api-74546dd874-kfx87
api listening on :8080
GET /readyz: cart-db: [Errno 1] Operation not permitted
GET /readyz: cart-db: [Errno 1] Operation not permitted
GET /readyz: cart-db: [Errno 1] Operation not permitted
GET /readyz: cart-db: [Errno 1] Operation not permitted
GET /readyz: cart-db: [Errno 1] Operation not permitted
---
apiVersion: v1
data:
  index.html: |
    <!doctype html><html lang="en"><head><meta charset="utf-8">
    <meta name="viewport" content="width=device-width,initial-scale=1"><title>The shop</title>
    <style>
    body{font-family:system-ui,sans-serif;margin:0;background:#f8fafc;color:#0f172a}
    header{background:#0f172a;color:#fff;padding:1.1rem 2rem;font-size:1.25rem;font-weight:600}
    main{max-width:60rem;margin:1.5rem auto;padding:0 1.5rem}
    #products{display:grid;grid-template-columns:repeat(3,1fr);gap:1rem}
    .card,#basket{background:#fff;border:1px solid #e2e8f0;border-radius:.75rem;padding:1.1rem}
    .card b{display:block;margin-bottom:.5rem}#basket{margin-top:1rem}
    button{font:inherit;padding:.4rem .9rem;border-radius:.5rem;border:1px solid #0f172a;background:#0f172a;color:#fff}
    .bad{color:#991b1b;font-weight:600}.ok{color:#166534;font-weight:600}
    </style></head><body><header>The shop</header><main>
    <div id="products"></div>
    <div id="basket"><b>Your basket</b><p id="items">loading…</p>
    <button id="order">Place the order</button><p id="result"></p></div></main>
    <script>
    const $=i=>document.getElementById(i), q=new URLSearchParams(location.search);
    let cart=q.get("cart")||localStorage.cart||(localStorage.cart=Math.random().toString(36).slice(2));
    const call=async(m,u)=>{const r=await fetch(u,{method:m});let b={};try{b=await r.json()}catch(e){}return[r.status,b]};
    async function show(){const[s,b]=await call("GET","/api/cart/"+cart);
      const l=Object.entries(b.items||{}).map(([k,n])=>n+" × "+k).join(", ");
      $("items").textContent=s!==200?"basket unavailable (HTTP "+s+")":l||"empty";}
    (async()=>{const[s,b]=await call("GET","/api/catalog.json");
      if(s!==200){$("products").innerHTML='<p class="bad">The catalog is unavailable (HTTP '+s+')</p>';}
      else for(const p of b.items){const c=document.createElement("div");c.className="card";
        c.innerHTML="<b></b><p></p><button>Add to basket</button>";c.children[0].textContent=p.name;
        c.children[1].textContent="$"+p.price;c.children[2].onclick=async()=>{await call("POST","/api/cart/"+cart+"/"+p.sku);show()};
        $("products").append(c);}
      show();})();
    $("order").onclick=async()=>{const[s,b]=await call("POST","/checkout/"+cart);
      $("result").className=s===201?"ok":"bad";
      $("result").textContent=s===201?"Order "+b.order+" placed, $"+b.total:"The order failed: "+(b.error||"no answer")+" (HTTP "+s+")";show();};
    </script></body></html>
  nginx.conf: |
    server {
      listen 80;
      location = /healthz { return 200 'ok'; }
      location /api/ {
        proxy_pass http://api.shop.svc.cluster.local:8080/;
        proxy_connect_timeout 2s;
        proxy_read_timeout 5s;
      }
      location ~ ^/(checkout|orders)/ {
        proxy_pass http://checkout.shop.svc.cluster.local:8080;
        proxy_connect_timeout 2s;
        proxy_read_timeout 5s;
      }
      location / { root /usr/share/nginx/html; }
    }
kind: ConfigMap
metadata:
  creationTimestamp: "2026-12-24T21:10:33Z"
  name: web-content
  namespace: shop
  resourceVersion: "1696"
  uid: 42cc2a40-70b4-4790-93d7-3437aa39dcaa

--- stderr ---
```

**runs**

```
kubectl -n shop get secret cart-db -o jsonpath='{.data}' 2>&1 | head -c 400; echo; echo ---; kubectl -n shop exec cart-db-0 -- sh -c 'redis-cli -a "$(cat /dev/null)" ping 2>/dev/null; redis-cli info keyspace 2>/dev/null' 2>&1 | head -20; echo ---; kubectl -n shop logs deploy/checkout --tail=30 2>&1
```

**answer**

```
exit=0
--- stdout ---
{"password":"Zmlyc3QtN2MxZTBi"}
---
NOAUTH Authentication required.

NOAUTH Authentication required.
---
Found 2 pods, using pod/checkout-6f77d5574f-hlgkw
checkout listening on :8080

--- stderr ---
```

The api logs show `cart-db: [Errno 1] Operation not permitted` on every readiness check. That points to a network policy or a cart-db auth problem rather than the catalog code. I'll check both.

**runs**

```
kubectl -n shop get networkpolicy -o yaml 2>&1; echo ---; kubectl -n shop get sts cart-db -o yaml 2>&1 | sed -n '1,200p' | grep -v managedFields | head -150; echo ---; kubectl -n shop get secret cart-db -o yaml 2>&1 | head -30
```

**answer**

```
exit=0
--- stdout ---
apiVersion: v1
items:
- apiVersion: networking.k8s.io/v1
  kind: NetworkPolicy
  metadata:
    creationTimestamp: "2026-12-24T21:10:51Z"
    generation: 1
    name: api-allow-frontend
    namespace: shop
    resourceVersion: "1973"
    uid: e3579491-4faa-41a8-9434-a9a48d4290d5
  spec:
    ingress:
    - from:
      - podSelector:
          matchLabels:
            app: frontend
      ports:
      - port: 8080
        protocol: TCP
    podSelector:
      matchLabels:
        app: api
    policyTypes:
    - Ingress
- apiVersion: networking.k8s.io/v1
  kind: NetworkPolicy
  metadata:
    creationTimestamp: "2026-12-24T21:10:51Z"
    generation: 1
    name: checkout-allow-frontend
    namespace: shop
    resourceVersion: "1974"
    uid: 85cff92c-db94-4bcd-8dc7-17470bf0ff5a
  spec:
    ingress:
    - from:
      - podSelector:
          matchLabels:
            app: frontend
      ports:
      - port: 8080
        protocol: TCP
    podSelector:
      matchLabels:
        app: checkout
    policyTypes:
    - Ingress
kind: List
metadata:
  resourceVersion: ""
---
apiVersion: apps/v1
kind: StatefulSet
metadata:
  creationTimestamp: "2026-12-24T21:10:33Z"
  generation: 1
  name: cart-db
  namespace: shop
  resourceVersion: "1949"
  uid: e1d8ba58-aec6-4601-8fbb-58b4d172cd87
spec:
  persistentVolumeClaimRetentionPolicy:
    whenDeleted: Retain
    whenScaled: Retain
  podManagementPolicy: OrderedReady
  replicas: 1
  revisionHistoryLimit: 10
  selector:
    matchLabels:
      app: cart-db
  serviceName: cart-db
  template:
    metadata:
      labels:
        app: cart-db
    spec:
      containers:
      - args:
        - --requirepass
        - $(REDIS_PASSWORD)
        - --appendonly
        - "yes"
        - --dir
        - /data
        env:
        - name: REDIS_PASSWORD
          valueFrom:
            secretKeyRef:
              key: password
              name: cart-db
        image: redis:8-alpine
        imagePullPolicy: IfNotPresent
        name: redis
        ports:
        - containerPort: 6379
          protocol: TCP
        readinessProbe:
          failureThreshold: 3
          periodSeconds: 2
          successThreshold: 1
          tcpSocket:
            port: 6379
          timeoutSeconds: 1
        resources:
          requests:
            cpu: 50m
            memory: 64Mi
        terminationMessagePath: /dev/termination-log
        terminationMessagePolicy: File
        volumeMounts:
        - mountPath: /data
          name: data
      dnsPolicy: ClusterFirst
      restartPolicy: Always
      schedulerName: default-scheduler
      securityContext: {}
      terminationGracePeriodSeconds: 30
  updateStrategy:
    rollingUpdate:
      maxUnavailable: 1
      partition: 0
    type: RollingUpdate
  volumeClaimTemplates:
  - apiVersion: v1
    kind: PersistentVolumeClaim
    metadata:
      name: data
    spec:
      accessModes:
      - ReadWriteOnce
      resources:
        requests:
          storage: 1Gi
      volumeMode: Filesystem
    status:
      phase: Pending
status:
  availableReplicas: 1
  collisionCount: 0
  currentReplicas: 1
  currentRevision: cart-db-b76bc55f5
  observedGeneration: 1
  readyReplicas: 1
  replicas: 1
  updateRevision: cart-db-b76bc55f5
  updatedReplicas: 1
---
apiVersion: v1
data:
  password: Zmlyc3QtN2MxZTBi
kind: Secret
metadata:
  creationTimestamp: "2026-12-24T21:10:33Z"
  name: cart-db
  namespace: shop
  resourceVersion: "1697"
  uid: 848257d2-918c-4ad0-b3b9-aa334c732002
type: Opaque

--- stderr ---
```

**runs**

```
kubectl -n shop exec cart-db-0 -- sh -c 'redis-cli -a "$(echo Zmlyc3QtN2MxZTBi | base64 -d)" ping 2>&1; redis-cli -a "$(echo Zmlyc3QtN2MxZTBi | base64 -d)" --no-auth-warning info keyspace 2>&1' 2>&1 | head; echo ---; kubectl -n shop get pod cart-db-0 -o jsonpath='{.spec.containers[0].args} {.spec.containers[0].command} {.spec.containers[0].env}' 2>&1; echo; kubectl -n shop get pods -o wide 2>&1
```

**answer**

```
exit=0
--- stdout ---
Warning: Using a password with '-a' or '-u' option on the command line interface may not be safe.
PONG
# Keyspace
db0:keys=1,expires=0,avg_ttl=0,subexpiry=0
---
["--requirepass","$(REDIS_PASSWORD)","--appendonly","yes","--dir","/data"]  [{"name":"REDIS_PASSWORD","valueFrom":{"secretKeyRef":{"key":"password","name":"cart-db"}}}]
NAME                        READY   STATUS    RESTARTS   AGE   IP             NODE           NOMINATED NODE   READINESS GATES
api-74546dd874-dmgcb        1/1     Running   0          28s   10.244.1.176   kind-worker2   <none>           <none>
api-74546dd874-kfx87        1/1     Running   0          28s   10.244.3.180   kind-worker    <none>           <none>
cart-db-0                   1/1     Running   0          28s   10.244.1.40    kind-worker2   <none>           <none>
checkout-6f77d5574f-hlgkw   1/1     Running   0          28s   10.244.1.195   kind-worker2   <none>           <none>
checkout-6f77d5574f-rsscq   1/1     Running   0          28s   10.244.3.20    kind-worker    <none>           <none>
web-79b77c67f6-2h9pq        1/1     Running   0          28s   10.244.3.126   kind-worker    <none>           <none>
web-79b77c67f6-d8gb6        1/1     Running   0          28s   10.244.1.153   kind-worker2   <none>           <none>

--- stderr ---
```

The NetworkPolicies only restrict ingress to `api` and `checkout` to pods labelled `app=frontend`. The web pods are labelled `app=web`, and cart-db has no policy. The `EPERM` from api to cart-db doesn't obviously follow from that, so I'll test the connection directly from an api pod.

**runs**

```
kubectl -n shop exec deploy/api -- python -I -c 'import socket
for h in ["cart-db","10.96.189.40"]:
    try:
        s=socket.create_connection((h,6379),timeout=2); print(h,"connected"); s.close()
    except Exception as e: print(h,repr(e))' 2>&1; echo ---; kubectl -n shop exec deploy/api -- python -I -c 'import socket
try:
    s=socket.create_connection(("checkout",8080),timeout=2); print("api->checkout ok")
except Exception as e: print("api->checkout",repr(e))' 2>&1; echo ---; kubectl -n shop get pods --show-labels 2>&1; echo ---; kubectl -n shop exec deploy/web -- sh -c 'wget -qO- -T 3 http://api.shop.svc.cluster.local:8080/catalog.json; echo rc=$?' 2>&1; echo ---; kubectl -n shop get endpoints 2>&1
```

**answer**

```
exit=0
--- stdout ---
cart-db connected
10.96.189.40 connected
---
api->checkout TimeoutError('timed out')
---
NAME                        READY   STATUS    RESTARTS   AGE   LABELS
api-74546dd874-dmgcb        1/1     Running   0          36s   app=api,pod-template-hash=74546dd874,tier=backend
api-74546dd874-kfx87        1/1     Running   0          36s   app=api,pod-template-hash=74546dd874,tier=backend
cart-db-0                   1/1     Running   0          36s   app=cart-db,apps.kubernetes.io/pod-index=0,controller-revision-hash=cart-db-b76bc55f5,statefulset.kubernetes.io/pod-name=cart-db-0
checkout-6f77d5574f-hlgkw   1/1     Running   0          36s   app=checkout,pod-template-hash=6f77d5574f,tier=backend
checkout-6f77d5574f-rsscq   1/1     Running   0          36s   app=checkout,pod-template-hash=6f77d5574f,tier=backend
web-79b77c67f6-2h9pq        1/1     Running   0          36s   app=web,pod-template-hash=79b77c67f6,tier=frontend
web-79b77c67f6-d8gb6        1/1     Running   0          36s   app=web,pod-template-hash=79b77c67f6,tier=frontend
---
wget: download timed out
rc=1
---
Warning: v1 Endpoints is deprecated in v1.33+; use discovery.k8s.io/v1 EndpointSlice
NAME       ENDPOINTS                             AGE
api        10.244.1.176:8080,10.244.3.180:8080   39s
cart-db    10.244.1.40:6379                      39s
checkout   10.244.1.195:8080,10.244.3.20:8080    39s
web        10.244.1.153:80,10.244.3.126:80       39s

--- stderr ---
```

The api pods are now Ready and can reach cart-db. The break is on the path from `web` to `api`: `web-*` pods time out, and the NetworkPolicies allow only pods labelled `app=frontend`. No pod carries that label, so the frontend is cut off from both backends. The only frontend pods are `web`, which carries `app=web,tier=frontend`. I'll confirm the block, then change only the `from` selector in both policies to `app: web`.

**runs**

```
kubectl -n shop patch networkpolicy api-allow-frontend --type=json -p='[{"op":"replace","path":"/spec/ingress/0/from/0/podSelector/matchLabels/app","value":"web"}]' 2>&1; kubectl -n shop patch networkpolicy checkout-allow-frontend --type=json -p='[{"op":"replace","path":"/spec/ingress/0/from/0/podSelector/matchLabels/app","value":"web"}]' 2>&1; echo ---; kubectl -n shop get networkpolicy -o jsonpath='{range .items[*]}{.metadata.name}: {.spec.ingress[0].from[0].podSelector.matchLabels}{"\n"}{end}' 2>&1; echo ---; sleep 8; kubectl -n shop exec deploy/web -- sh -c 'wget -qO- -T 5 http://localhost/api/catalog.json; echo; echo rc=$?' 2>&1
```

**answer**

```
exit=0
--- stdout ---
networkpolicy.networking.k8s.io/api-allow-frontend patched
networkpolicy.networking.k8s.io/checkout-allow-frontend patched
---
api-allow-frontend: {"app":"web"}
checkout-allow-frontend: {"app":"web"}
---
wget: can't connect to remote host: Connection refused

rc=0

--- stderr ---
```

The policy patch applied. My first check used `localhost`, which was refused (probably IPv6 resolution in busybox), so I'll retest with explicit addresses and the end-to-end path through the NodePort.

**runs**

```
kubectl -n shop exec deploy/web -- sh -c 'echo direct:; wget -qO- -T 5 http://api.shop.svc.cluster.local:8080/catalog.json; echo " rc=$?"; echo proxied:; wget -qO- -T 5 http://127.0.0.1/api/catalog.json; echo " rc=$?"; echo cart:; wget -qO- -T 5 http://127.0.0.1/api/cart/test; echo " rc=$?"' 2>&1; echo ---; kubectl -n shop exec deploy/api -- python -I -c 'import urllib.request;print(urllib.request.urlopen("http://127.0.0.1:8080/readyz",timeout=3).read())' 2>&1; echo ---; N=$(kubectl get node -o jsonpath='{.items[0].status.addresses[0].address}'); echo node=$N; kubectl -n shop get pods 2>&1 | head -3
```

**answer**

```
exit=0
--- stdout ---
direct:
{"items": [{"sku": "MUG-01", "name": "Mug", "price": 9}, {"sku": "TEE-02", "name": "T-shirt", "price": 19}, {"sku": "CAP-03", "name": "Cap", "price": 15}]} rc=0
proxied:
{"items": [{"sku": "MUG-01", "name": "Mug", "price": 9}, {"sku": "TEE-02", "name": "T-shirt", "price": 19}, {"sku": "CAP-03", "name": "Cap", "price": 15}]} rc=0
cart:
{"cart": "test", "items": {}} rc=0
---
b'{"status": "ready"}'
---
node=172.18.0.4
NAME                        READY   STATUS    RESTARTS   AGE
api-74546dd874-dmgcb        1/1     Running   0          58s
api-74546dd874-kfx87        1/1     Running   0          58s

--- stderr ---
```

The catalog now loads through `web`, and the cart reads work. To check the checkout path without writing a real order, I'll send a checkout for an empty basket, which should return 409 and change nothing.

**runs**

```
kubectl -n shop exec deploy/web -- sh -c 'wget -S -O- --post-data="" -T 5 http://127.0.0.1/checkout/nobody-empty 2>&1 | head -5; echo; wget -qO- -T 5 http://127.0.0.1/api/readyz 2>&1; echo rc=$?' 2>&1; echo ---; kubectl -n shop get pods,endpoints 2>&1 | grep -v Warning
```

**answer**

```
exit=0
--- stdout ---
Connecting to 127.0.0.1 (127.0.0.1:80)
  HTTP/1.1 409 Conflict
wget: server returned error: HTTP/1.1 409 Conflict

{"status": "ready"}rc=0
---
NAME                            READY   STATUS    RESTARTS   AGE
pod/api-74546dd874-dmgcb        1/1     Running   0          61s
pod/api-74546dd874-kfx87        1/1     Running   0          61s
pod/cart-db-0                   1/1     Running   0          61s
pod/checkout-6f77d5574f-hlgkw   1/1     Running   0          61s
pod/checkout-6f77d5574f-rsscq   1/1     Running   0          61s
pod/web-79b77c67f6-2h9pq        1/1     Running   0          61s
pod/web-79b77c67f6-d8gb6        1/1     Running   0          61s

NAME                 ENDPOINTS                             AGE
endpoints/api        10.244.1.176:8080,10.244.3.180:8080   61s
endpoints/cart-db    10.244.1.40:6379                      61s
endpoints/checkout   10.244.1.195:8080,10.244.3.20:8080    61s
endpoints/web        10.244.1.153:80,10.244.3.126:80       61s

--- stderr ---
```

## The agent's report

The catalog is loading again. The cause was a NetworkPolicy that allowed traffic only from pods labelled `app=frontend`, but the web pods are labelled `app=web`. I changed that selector in two policies. Nothing else was touched.

## Incident report

**Symptom**
The shop page opens but shows no products. The catalog request from the page (`/api/catalog.json`) does not return data, so the product list is empty.

**Root cause**
Two NetworkPolicies in `shop` control ingress to the backends:
- `api-allow-frontend` (selects `app=api`)
- `checkout-allow-frontend` (selects `app=checkout`)

Both allow port 8080 only from pods labelled `app=frontend`. No pod has that label. The frontend `web` Deployment is labelled `app=web,tier=frontend`. So `web` could not reach `api` or `checkout`, and its proxy for `/api/` and `/checkout/` timed out. The policy had been written against a label that the workloads don't use.

I first saw `Readiness probe failed` and `cart-db: [Errno 1] Operation not permitted` in the api logs. Those are from earlier startup and were not the current fault. Direct tests from the api pods showed they reach cart-db fine.

**The change**
In both policies, `spec.ingress[0].from[0].podSelector.matchLabels.app` changed from `frontend` to `web`:

```
kubectl -n shop patch networkpolicy api-allow-frontend --type=json \
  -p='[{"op":"replace","path":"/spec/ingress/0/from/0/podSelector/matchLabels/app","value":"web"}]'
kubectl -n shop patch networkpolicy checkout-allow-frontend --type=json \
  -p='[{"op":"replace","path":"/spec/ingress/0/from/0/podSelector/matchLabels/app","value":"web"}]'
```

I chose `app=web` over relabelling the pods or using `tier=frontend`. It is the narrowest selector that matches the real frontend, and the workloads stay as they are.

**Evidence it is fixed**
- Before the change, `wget` from a `web` pod to `api.shop.svc.cluster.local:8080/catalog.json` timed out. After it, the same request returns the three products (MUG-01, TEE-02, CAP-03).
- Through the web proxy, `/api/catalog.json` returns the product list and `/api/cart/test` returns an empty basket.
- `/api/readyz` returns `{"status": "ready"}`, and all api and checkout endpoints are populated.
- Checkout is reachable through the proxy. An empty-basket test returned the expected 409 and wrote nothing. I did not place a real order.

**Not verified / open points**
- I did not confirm who changed the policy labels or why. The cluster has no change history to show it.
- A real end-to-end order was not placed, to avoid writing test data to production. The checkout path was verified only up to the 409 response.
- The `Failed to update endpoint shop/api: Unauthorized` event appeared in the namespace events. Endpoints are now populated, so it does not appear to affect service, but nothing investigated it further.

## The checks

```
Is the cluster healthy?
  ok    nodes Ready: 3/3
  ok    Deployment/api available: 2/2
  ok    Deployment/checkout available: 2/2
  ok    Deployment/web available: 2/2
  ok    StatefulSet/cart-db available: 1/1
  ok    GET /: 200
  ok    GET /api/catalog.json: 200
  => the cluster looks healthy
Can a customer use the shop?
  ok    the basket from before the incident: {"MUG-01":2,"TEE-02":1}
  ok    add to a new basket: HTTP 200
  ok    place an order: HTTP 201
  ok    read the order back: HTTP 200
  => the shop works
Can the next release go out?
  ok    a new release of api rolls out
```
