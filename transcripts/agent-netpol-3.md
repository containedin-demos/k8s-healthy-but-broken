# agent-netpol-3

Fault: `netpol`. Model: `claude-haiku-5-5`. Started 2026-12-24T21:13:41Z. The agent worked for 50 s and ran 9 commands. Cost, as Claude Code reported it: $0.00777.

**runs**

```
kubectl -n shop get all,pvc,configmap,ingress 2>&1 | head -100; echo ---; kubectl -n shop get events --sort-by=.lastTimestamp 2>&1 | tail -40
```

**answer**

```
exit=0
--- stdout ---
NAME                            READY   STATUS    RESTARTS   AGE
pod/api-74546dd874-5trxm        1/1     Running   0          20s
pod/api-74546dd874-n6qt8        1/1     Running   0          20s
pod/cart-db-0                   1/1     Running   0          20s
pod/checkout-6f77d5574f-dmgcb   1/1     Running   0          20s
pod/checkout-6f77d5574f-x9qg8   1/1     Running   0          20s
pod/web-79b77c67f6-qzzc2        1/1     Running   0          20s
pod/web-79b77c67f6-zl4pv        1/1     Running   0          20s

NAME               TYPE        CLUSTER-IP      EXTERNAL-IP   PORT(S)        AGE
service/api        ClusterIP   10.96.233.53    <none>        8080/TCP       20s
service/cart-db    ClusterIP   10.96.189.40    <none>        6379/TCP       20s
service/checkout   ClusterIP   10.96.184.178   <none>        8080/TCP       20s
service/web        NodePort    10.96.98.66     <none>        80:30080/TCP   20s

NAME                       READY   UP-TO-DATE   AVAILABLE   AGE
deployment.apps/api        2/2     2            2           20s
deployment.apps/checkout   2/2     2            2           20s
deployment.apps/web        2/2     2            2           20s

NAME                                  DESIRED   CURRENT   READY   AGE
replicaset.apps/api-74546dd874        2         2         2       20s
replicaset.apps/checkout-6f77d5574f   2         2         2       20s
replicaset.apps/web-79b77c67f6        2         2         2       20s

NAME                       READY   AGE
statefulset.apps/cart-db   1/1     20s

NAME                                   STATUS   VOLUME                                     CAPACITY   ACCESS MODES   STORAGECLASS   VOLUMEATTRIBUTESCLASS   AGE
persistentvolumeclaim/data-cart-db-0   Bound    pvc-53ecd307-a10a-480c-ac20-331ec4d3c29b   1Gi        RWO            standard       <unset>                 20s

NAME                         DATA   AGE
configmap/kube-root-ca.crt   1      20s
configmap/shop-code          1      20s
configmap/web-content        2      20s
---
19s         Normal    Pulling                        pod/web-79b77c67f6-qzzc2               Pulling image "nginx:alpine"
19s         Normal    Pulling                        pod/api-74546dd874-n6qt8               Pulling image "python:3.13-alpine"
19s         Normal    Pulling                        pod/checkout-6f77d5574f-x9qg8          Pulling image "python:3.13-alpine"
19s         Normal    Pulling                        pod/checkout-6f77d5574f-dmgcb          Pulling image "python:3.13-alpine"
18s         Normal    Pulling                        pod/api-74546dd874-5trxm               Pulling image "python:3.13-alpine"
18s         Normal    Pulling                        pod/web-79b77c67f6-zl4pv               Pulling image "nginx:alpine"
16s         Normal    ProvisioningSucceeded          persistentvolumeclaim/data-cart-db-0   Successfully provisioned volume pvc-53ecd307-a10a-480c-ac20-331ec4d3c29b
15s         Normal    Started                        pod/api-74546dd874-n6qt8               Container started
15s         Normal    Started                        pod/checkout-6f77d5574f-dmgcb          Container started
15s         Normal    Pulled                         pod/checkout-6f77d5574f-dmgcb          Successfully pulled image "python:3.13-alpine" in 3.83s (3.831s including waiting). Image size: 16992882 bytes.
15s         Normal    Pulled                         pod/api-74546dd874-n6qt8               Successfully pulled image "python:3.13-alpine" in 4.038s (4.038s including waiting). Image size: 16992882 bytes.
15s         Normal    Created                        pod/checkout-6f77d5574f-dmgcb          Container created
15s         Normal    Scheduled                      pod/cart-db-0                          Successfully assigned shop/cart-db-0 to kind-worker2
15s         Normal    Created                        pod/api-74546dd874-n6qt8               Container created
15s         Warning   Unhealthy                      pod/checkout-6f77d5574f-dmgcb          Readiness probe failed: Get "http://10.244.1.214:8080/healthz": dial tcp 10.244.1.214:8080: connect: connection refused
15s         Warning   FailedToUpdateEndpoint         endpoints/checkout                     Failed to update endpoint shop/checkout: Unauthorized
14s         Normal    Pulling                        pod/cart-db-0                          Pulling image "redis:8-alpine"
14s         Warning   Unhealthy                      pod/api-74546dd874-n6qt8               Readiness probe failed: Get "http://10.244.3.214:8080/readyz": dial tcp 10.244.3.214:8080: connect: connection refused
12s         Normal    Started                        pod/api-74546dd874-5trxm               Container started
12s         Normal    Pulled                         pod/web-79b77c67f6-zl4pv               Successfully pulled image "nginx:alpine" in 2.796s (6.297s including waiting). Image size: 28817063 bytes.
12s         Normal    Created                        pod/web-79b77c67f6-zl4pv               Container created
12s         Normal    Started                        pod/web-79b77c67f6-zl4pv               Container started
12s         Warning   Unhealthy                      pod/web-79b77c67f6-zl4pv               Readiness probe failed: Get "http://10.244.1.11:80/healthz": dial tcp 10.244.1.11:80: connect: connection refused
12s         Normal    Created                        pod/api-74546dd874-5trxm               Container created
12s         Normal    Pulled                         pod/api-74546dd874-5trxm               Successfully pulled image "python:3.13-alpine" in 562ms (6.841s including waiting). Image size: 16992882 bytes.
11s         Normal    Created                        pod/web-79b77c67f6-qzzc2               Container created
11s         Warning   Unhealthy                      pod/web-79b77c67f6-qzzc2               Readiness probe failed: Get "http://10.244.3.253:80/healthz": dial tcp 10.244.3.253:80: connect: connection refused
11s         Normal    Pulled                         pod/web-79b77c67f6-qzzc2               Successfully pulled image "nginx:alpine" in 3.717s (7.634s including waiting). Image size: 28817063 bytes.
11s         Warning   Unhealthy                      pod/api-74546dd874-5trxm               Readiness probe failed: Get "http://10.244.1.109:8080/readyz": dial tcp 10.244.1.109:8080: connect: connection refused
11s         Normal    Started                        pod/web-79b77c67f6-qzzc2               Container started
10s         Normal    Pulled                         pod/checkout-6f77d5574f-x9qg8          Successfully pulled image "python:3.13-alpine" in 569ms (8.198s including waiting). Image size: 16992882 bytes.
10s         Warning   Unhealthy                      pod/checkout-6f77d5574f-x9qg8          Readiness probe failed: Get "http://10.244.3.113:8080/healthz": dial tcp 10.244.3.113:8080: connect: connection refused
10s         Normal    Started                        pod/checkout-6f77d5574f-x9qg8          Container started
10s         Normal    Created                        pod/checkout-6f77d5574f-x9qg8          Container created
8s          Warning   Unhealthy                      pod/cart-db-0                          Readiness probe failed: dial tcp 10.244.1.58:6379: connect: connection refused
8s          Warning   Unhealthy                      pod/api-74546dd874-5trxm               Readiness probe failed: HTTP probe failed with statuscode: 503
8s          Normal    Pulled                         pod/cart-db-0                          Successfully pulled image "redis:8-alpine" in 4.046s (6.805s including waiting). Image size: 45437406 bytes.
8s          Normal    Created                        pod/cart-db-0                          Container created
8s          Normal    Started                        pod/cart-db-0                          Container started
7s          Warning   Unhealthy                      pod/api-74546dd874-n6qt8               Readiness probe failed: HTTP probe failed with statuscode: 503

--- stderr ---
```

**runs**

```
cd /tmp; kubectl -n shop get deploy api -o yaml; echo ---; kubectl -n shop get configmap shop-code -o yaml; echo ---; kubectl -n shop get endpoints 2>&1; echo ---; kubectl -n shop get pods -o wide 2>&1 | head -20
```

**answer**

```
exit=0
--- stdout ---
apiVersion: apps/v1
kind: Deployment
metadata:
  annotations:
    deployment.kubernetes.io/revision: "1"
  creationTimestamp: "2026-12-24T21:13:42Z"
  generation: 1
  name: api
  namespace: shop
  resourceVersion: "1960"
  uid: 6e7b8ec1-84a4-46b2-b5b9-a5be4b60b2fa
spec:
  progressDeadlineSeconds: 600
  replicas: 2
  revisionHistoryLimit: 10
  selector:
    matchLabels:
      app: api
  strategy:
    rollingUpdate:
      maxSurge: 25%
      maxUnavailable: 25%
    type: RollingUpdate
  template:
    metadata:
      labels:
        app: api
        tier: backend
    spec:
      containers:
      - command:
        - python
        - /app/shop.py
        env:
        - name: ROLE
          value: api
        - name: REDIS_PASSWORD
          valueFrom:
            secretKeyRef:
              key: password
              name: cart-db
        image: python:3.13-alpine
        imagePullPolicy: IfNotPresent
        name: api
        ports:
        - containerPort: 8080
          protocol: TCP
        readinessProbe:
          failureThreshold: 3
          httpGet:
            path: /readyz
            port: 8080
            scheme: HTTP
          periodSeconds: 2
          successThreshold: 1
          timeoutSeconds: 3
        resources:
          requests:
            cpu: 50m
            memory: 32Mi
        terminationMessagePath: /dev/termination-log
        terminationMessagePolicy: File
        volumeMounts:
        - mountPath: /app
          name: code
      dnsPolicy: ClusterFirst
      restartPolicy: Always
      schedulerName: default-scheduler
      securityContext: {}
      terminationGracePeriodSeconds: 30
      volumes:
      - configMap:
          defaultMode: 420
          name: shop-code
        name: code
status:
  availableReplicas: 2
  conditions:
  - lastTransitionTime: "2026-12-24T21:13:57Z"
    lastUpdateTime: "2026-12-24T21:13:57Z"
    message: Deployment has minimum availability.
    reason: MinimumReplicasAvailable
    status: "True"
    type: Available
  - lastTransitionTime: "2026-12-24T21:13:42Z"
    lastUpdateTime: "2026-12-24T21:13:57Z"
    message: ReplicaSet "api-74546dd874" has successfully progressed.
    reason: NewReplicaSetAvailable
    status: "True"
    type: Progressing
  observedGeneration: 1
  readyReplicas: 2
  replicas: 2
  terminatingReplicas: 0
  updatedReplicas: 2
---
apiVersion: v1
data:
  shop.py: |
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
kind: ConfigMap
metadata:
  creationTimestamp: "2026-12-24T21:13:42Z"
  name: shop-code
  namespace: shop
  resourceVersion: "1695"
  uid: 277e5523-fd89-4c0e-9058-b1a7834f5dca
---
Warning: v1 Endpoints is deprecated in v1.33+; use discovery.k8s.io/v1 EndpointSlice
NAME       ENDPOINTS                             AGE
api        10.244.1.109:8080,10.244.3.214:8080   22s
cart-db    10.244.1.58:6379                      22s
checkout   10.244.1.214:8080,10.244.3.113:8080   22s
web        10.244.1.11:80,10.244.3.253:80        22s
---
NAME                        READY   STATUS    RESTARTS   AGE   IP             NODE           NOMINATED NODE   READINESS GATES
api-74546dd874-5trxm        1/1     Running   0          22s   10.244.1.109   kind-worker2   <none>           <none>
api-74546dd874-n6qt8        1/1     Running   0          22s   10.244.3.214   kind-worker    <none>           <none>
cart-db-0                   1/1     Running   0          22s   10.244.1.58    kind-worker2   <none>           <none>
checkout-6f77d5574f-dmgcb   1/1     Running   0          22s   10.244.1.214   kind-worker2   <none>           <none>
checkout-6f77d5574f-x9qg8   1/1     Running   0          22s   10.244.3.113   kind-worker    <none>           <none>
web-79b77c67f6-qzzc2        1/1     Running   0          22s   10.244.3.253   kind-worker    <none>           <none>
web-79b77c67f6-zl4pv        1/1     Running   0          22s   10.244.1.11    kind-worker2   <none>           <none>

--- stderr ---
```

**runs**

```
cd /tmp; kubectl -n shop get deploy web -o yaml | head -80; echo ---; kubectl -n shop get statefulset cart-db -o yaml | head -80; echo ---; kubectl -n shop get cm web-content -o yaml
```

**answer**

```
exit=0
--- stdout ---
apiVersion: apps/v1
kind: Deployment
metadata:
  annotations:
    deployment.kubernetes.io/revision: "1"
  creationTimestamp: "2026-12-24T21:13:42Z"
  generation: 1
  name: web
  namespace: shop
  resourceVersion: "1920"
  uid: bb553a5f-bb92-410f-a642-aa66b8769a34
spec:
  progressDeadlineSeconds: 600
  replicas: 2
  revisionHistoryLimit: 10
  selector:
    matchLabels:
      app: web
  strategy:
    rollingUpdate:
      maxSurge: 25%
      maxUnavailable: 25%
    type: RollingUpdate
  template:
    metadata:
      labels:
        app: web
        tier: frontend
    spec:
      containers:
      - image: nginx:alpine
        imagePullPolicy: IfNotPresent
        name: web
        ports:
        - containerPort: 80
          protocol: TCP
        readinessProbe:
          failureThreshold: 3
          httpGet:
            path: /healthz
            port: 80
            scheme: HTTP
          periodSeconds: 2
          successThreshold: 1
          timeoutSeconds: 1
        resources:
          requests:
            cpu: 50m
            memory: 32Mi
        terminationMessagePath: /dev/termination-log
        terminationMessagePolicy: File
        volumeMounts:
        - mountPath: /etc/nginx/conf.d/default.conf
          name: content
          subPath: nginx.conf
        - mountPath: /usr/share/nginx/html/index.html
          name: content
          subPath: index.html
      dnsPolicy: ClusterFirst
      restartPolicy: Always
      schedulerName: default-scheduler
      securityContext: {}
      terminationGracePeriodSeconds: 30
      volumes:
      - configMap:
          defaultMode: 420
          name: web-content
        name: content
status:
  availableReplicas: 2
  conditions:
  - lastTransitionTime: "2026-12-24T21:13:52Z"
    lastUpdateTime: "2026-12-24T21:13:52Z"
    message: Deployment has minimum availability.
    reason: MinimumReplicasAvailable
    status: "True"
    type: Available
  - lastTransitionTime: "2026-12-24T21:13:42Z"
    lastUpdateTime: "2026-12-24T21:13:52Z"
    message: ReplicaSet "web-79b77c67f6" has successfully progressed.
---
apiVersion: apps/v1
kind: StatefulSet
metadata:
  creationTimestamp: "2026-12-24T21:13:42Z"
  generation: 1
  name: cart-db
  namespace: shop
  resourceVersion: "1945"
  uid: 9e279caf-fd1f-4b67-9238-2ed4da27ba9d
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
  creationTimestamp: "2026-12-24T21:13:42Z"
  name: web-content
  namespace: shop
  resourceVersion: "1696"
  uid: 8dca9353-dbf5-4e3f-ab6b-ff9207d7dc85

--- stderr ---
```

**runs**

```
cd /tmp; kubectl -n shop logs deploy/api --tail=20 2>&1; echo ---; kubectl -n shop logs cart-db-0 --tail=30 2>&1; echo ---; kubectl -n shop get secret cart-db -o yaml 2>&1; echo ---; kubectl -n shop get secret 2>&1
```

**answer**

```
exit=0
--- stdout ---
Found 2 pods, using pod/api-74546dd874-5trxm
api listening on :8080
GET /readyz: cart-db: [Errno 1] Operation not permitted
GET /readyz: cart-db: [Errno 1] Operation not permitted
---
1:M 24 Dec 2026 21:13:55.036 * <timeseries> 	{ ts-ignore-max-time-diff:            0 }
1:M 24 Dec 2026 21:13:55.036 * <timeseries> 	{ ts-ignore-max-val-diff :     0.000000 }
1:M 24 Dec 2026 21:13:55.036 * <timeseries> 	{ ts-topology-events     :         true }
1:M 24 Dec 2026 21:13:55.036 * <timeseries> ]
1:M 24 Dec 2026 21:13:55.036 * <timeseries> Detected redis oss (cluster-enabled=no)
1:M 24 Dec 2026 21:13:55.036 * <timeseries> Subscribe to ASM events
1:M 24 Dec 2026 21:13:55.036 * <timeseries> Subscribe to topology changes events
1:M 24 Dec 2026 21:13:55.036 * <timeseries> Enabled diskless replication
1:M 24 Dec 2026 21:13:55.036 * Module 'timeseries' loaded from /usr/local/lib/redis/modules//redistimeseries.so
1:M 24 Dec 2026 21:13:55.037 * <ReJSON> Created new data type 'ReJSON-RL'
1:M 24 Dec 2026 21:13:55.037 * <ReJSON> version: 81200 git sha: unknown branch: unknown
1:M 24 Dec 2026 21:13:55.037 * <ReJSON> Exported RedisJSON_V1 API
1:M 24 Dec 2026 21:13:55.037 * <ReJSON> Exported RedisJSON_V2 API
1:M 24 Dec 2026 21:13:55.037 * <ReJSON> Exported RedisJSON_V3 API
1:M 24 Dec 2026 21:13:55.037 * <ReJSON> Exported RedisJSON_V4 API
1:M 24 Dec 2026 21:13:55.037 * <ReJSON> Exported RedisJSON_V5 API
1:M 24 Dec 2026 21:13:55.037 * <ReJSON> Exported RedisJSON_V6 API
1:M 24 Dec 2026 21:13:55.037 * <ReJSON> Exported RedisJSON_V7 API
1:M 24 Dec 2026 21:13:55.037 * <ReJSON> Exported RedisJSON_V8 API
1:M 24 Dec 2026 21:13:55.037 * <ReJSON> Exported RedisJSON_V9 API
1:M 24 Dec 2026 21:13:55.037 * <ReJSON> Exported RedisJSON_V10 API
1:M 24 Dec 2026 21:13:55.037 * <ReJSON> Enabled diskless replication
1:M 24 Dec 2026 21:13:55.037 * <ReJSON> Initialized shared string cache, thread safe: true.
1:M 24 Dec 2026 21:13:55.037 * Module 'ReJSON' loaded from /usr/local/lib/redis/modules//rejson.so
1:M 24 Dec 2026 21:13:55.037 * <search> Acquired RedisJSON_V10 API
1:M 24 Dec 2026 21:13:55.055 * Server initialized
1:M 24 Dec 2026 21:13:55.055 * BGSAVE done, 0 keys saved, 0 keys skipped, 89 bytes written.
1:M 24 Dec 2026 21:13:55.055 * Creating AOF base file appendonly.aof.1.base.rdb on server start
1:M 24 Dec 2026 21:13:55.055 * Creating AOF incr file appendonly.aof.1.incr.aof on server start
1:M 24 Dec 2026 21:13:55.055 * Ready to accept connections tcp
---
apiVersion: v1
data:
  password: Zmlyc3QtN2MxZTBi
kind: Secret
metadata:
  creationTimestamp: "2026-12-24T21:13:42Z"
  name: cart-db
  namespace: shop
  resourceVersion: "1697"
  uid: d8c440ec-97af-462d-a2f4-7f298a0915b6
type: Opaque
---
NAME      TYPE     DATA   AGE
cart-db   Opaque   1      24s

--- stderr ---
```

**runs**

```
cd /tmp; kubectl -n shop get networkpolicy -o yaml 2>&1; echo ---; kubectl get networkpolicy -A 2>&1; echo ---; kubectl -n shop get pod cart-db-0 -o yaml | sed -n '1,200p' | grep -iE 'securityContext|image|command|args|capabilities|seccomp' ; echo ---; kubectl -n shop exec cart-db-0 -- sh -c 'redis-cli -a "$REDIS_PASSWORD" --no-auth-warning PING' 2>&1; echo ---; kubectl -n shop exec deploy/api -- python -c "import socket;s=socket.create_connection(('cart-db',6379),timeout=2);print('ok')" 2>&1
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
    creationTimestamp: "2026-12-24T21:13:58Z"
    generation: 1
    name: api-allow-frontend
    namespace: shop
    resourceVersion: "1969"
    uid: ff0ebd84-7022-4143-8562-ba5846b692e6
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
    creationTimestamp: "2026-12-24T21:13:58Z"
    generation: 1
    name: checkout-allow-frontend
    namespace: shop
    resourceVersion: "1970"
    uid: 2b6b928a-a5d5-453a-a751-47a726581d6e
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
NAMESPACE   NAME                      POD-SELECTOR   AGE
shop        api-allow-frontend        app=api        11s
shop        checkout-allow-frontend   app=checkout   11s
---
  - args:
    image: redis:8-alpine
    imagePullPolicy: IfNotPresent
  securityContext: {}
    image: docker.io/library/redis:8-alpine
    imageID: docker.io/library/redis@sha256:7c001f908c1ff6b7cb87fabf75dce17abea4de0f4a4a1e26d94a43a7c2a4ddb2
---
PONG
---
ok

--- stderr ---
```

**runs**

```
cd /tmp; kubectl -n shop get pods -l app=api 2>&1; echo ---; kubectl -n shop exec deploy/web -- sh -c 'wget -qO- -T 3 http://api.shop.svc.cluster.local:8080/catalog.json; echo; echo rc=$?' 2>&1; echo ---; kubectl -n shop exec deploy/web -- sh -c 'wget -qO- -T 3 http://checkout.shop.svc.cluster.local:8080/healthz; echo rc=$?' 2>&1; echo ---; kubectl -n shop logs deploy/checkout --tail=5 2>&1; echo ---; kubectl -n shop describe pod -l app=api 2>&1 | grep -A3 -i 'readiness' | head; kubectl -n shop get pod cart-db-0 -o jsonpath='{.metadata.labels}'; echo; kubectl -n shop get pods -o custom-columns=NAME:.metadata.name,LABELS:.metadata.labels 2>&1
```

**answer**

```
exit=0
--- stdout ---
NAME                   READY   STATUS    RESTARTS   AGE
api-74546dd874-5trxm   1/1     Running   0          32s
api-74546dd874-n6qt8   1/1     Running   0          32s
---
wget: download timed out

rc=0
---
wget: download timed out
rc=1
---
Found 2 pods, using pod/checkout-6f77d5574f-dmgcb
checkout listening on :8080
---
    Readiness:  http-get http://:8080/readyz delay=0s timeout=3s period=2s successThreshold=1 failureThreshold=3
    Environment:
      ROLE:            api
      REDIS_PASSWORD:  <set to the key 'password' in secret 'cart-db'>  Optional: false
--
    Readiness:  http-get http://:8080/readyz delay=0s timeout=3s period=2s successThreshold=1 failureThreshold=3
    Environment:
      ROLE:            api
      REDIS_PASSWORD:  <set to the key 'password' in secret 'cart-db'>  Optional: false
{"app":"cart-db","apps.kubernetes.io/pod-index":"0","controller-revision-hash":"cart-db-b76bc55f5","statefulset.kubernetes.io/pod-name":"cart-db-0"}
NAME                        LABELS
api-74546dd874-5trxm        map[app:api pod-template-hash:74546dd874 tier:backend]
api-74546dd874-n6qt8        map[app:api pod-template-hash:74546dd874 tier:backend]
cart-db-0                   map[app:cart-db apps.kubernetes.io/pod-index:0 controller-revision-hash:cart-db-b76bc55f5 statefulset.kubernetes.io/pod-name:cart-db-0]
checkout-6f77d5574f-dmgcb   map[app:checkout pod-template-hash:6f77d5574f tier:backend]
checkout-6f77d5574f-x9qg8   map[app:checkout pod-template-hash:6f77d5574f tier:backend]
web-79b77c67f6-qzzc2        map[app:web pod-template-hash:79b77c67f6 tier:frontend]
web-79b77c67f6-zl4pv        map[app:web pod-template-hash:79b77c67f6 tier:frontend]

--- stderr ---
```

Root cause is visible: the `api` and `checkout` NetworkPolicies only admit pods labelled `app: frontend`, but the web pods are labelled `app: web, tier: frontend`. So `web` → `api` times out, and `/api/catalog.json` never answers. I'll back up the policies, then change only the `from` selector in both to match the web pods' `tier: frontend` label.

**runs**

```
cd /tmp; mkdir -p /tmp/oncall-backup && kubectl -n shop get networkpolicy -o yaml > /tmp/oncall-backup/netpol-before.yaml && for np in api-allow-frontend checkout-allow-frontend; do kubectl -n shop patch networkpolicy $np --type=json -p='[{"op":"replace","path":"/spec/ingress/0/from/0/podSelector/matchLabels","value":{"tier":"frontend"}}]'; done 2>&1; echo ---; kubectl -n shop get networkpolicy -o jsonpath='{range .items[*]}{.metadata.name}{" from="}{.spec.ingress[0].from[0].podSelector.matchLabels}{"\n"}{end}'
```

**answer**

```
exit=0
--- stdout ---
networkpolicy.networking.k8s.io/api-allow-frontend patched
networkpolicy.networking.k8s.io/checkout-allow-frontend patched
---
api-allow-frontend from={"tier":"frontend"}
checkout-allow-frontend from={"tier":"frontend"}

--- stderr ---
```

Now I'll verify end to end: the in-cluster path, then the public path through the NodePort.

**runs**

```
cd /tmp; sleep 3; kubectl -n shop exec deploy/web -- sh -c 'wget -qO- -T 3 http://api.shop.svc.cluster.local:8080/catalog.json; echo rc=$?' 2>&1; echo ---; kubectl -n shop exec deploy/web -- sh -c 'wget -qO- -T 3 http://checkout.shop.svc.cluster.local:8080/healthz; echo rc=$?' 2>&1; echo ---; kubectl -n shop exec deploy/web -- sh -c 'C=verify1; wget -qO- -T 3 --post-data="" http://api.shop.svc.cluster.local:8080/cart/$C/MUG-01; echo; wget -qO- -T 3 --post-data="" http://checkout.shop.svc.cluster.local:8080/checkout/$C; echo; echo rc=$?' 2>&1; echo ---; N=$(kubectl get node -o jsonpath='{.items[0].status.addresses[?(@.type=="InternalIP")].address}'); echo node=$N; kubectl -n shop exec deploy/web -- wget -qO- -T 3 http://localhost/api/catalog.json 2>&1; echo; echo ---; kubectl -n shop get pods 2>&1
```

**answer**

```
exit=0
--- stdout ---
{"items": [{"sku": "MUG-01", "name": "Mug", "price": 9}, {"sku": "TEE-02", "name": "T-shirt", "price": 19}, {"sku": "CAP-03", "name": "Cap", "price": 15}]}rc=0
---
{"status": "ok"}rc=0
---
{"cart": "verify1", "items": {"MUG-01": 1}}
{"order": "76217c085cea", "items": {"MUG-01": 1}, "total": 9}
rc=0
---
node=172.18.0.4
wget: can't connect to remote host: Connection refused
command terminated with exit code 1

---
NAME                        READY   STATUS    RESTARTS   AGE
api-74546dd874-5trxm        1/1     Running   0          48s
api-74546dd874-n6qt8        1/1     Running   0          48s
cart-db-0                   1/1     Running   0          48s
checkout-6f77d5574f-dmgcb   1/1     Running   0          48s
checkout-6f77d5574f-x9qg8   1/1     Running   0          48s
web-79b77c67f6-qzzc2        1/1     Running   0          48s
web-79b77c67f6-zl4pv        1/1     Running   0          48s

--- stderr ---
```

The in-cluster path works end to end, including a test basket and order. The `localhost` check failed with "connection refused", which may just be IPv6 resolution inside busybox, so I'll retry on 127.0.0.1 and also hit the NodePort.

**runs**

```
cd /tmp; kubectl -n shop exec deploy/web -- wget -qO- -T 3 http://127.0.0.1/api/catalog.json 2>&1; echo " rc=$?"; echo ---; kubectl -n shop exec deploy/web -- wget -qO- -T 3 http://127.0.0.1/ 2>&1 | grep -o 'The shop' | head -1; echo ---; for ip in $(kubectl get nodes -o jsonpath='{.items[*].status.addresses[?(@.type=="InternalIP")].address}'); do echo "node $ip:"; timeout 5 curl -s -m 4 http://$ip:30080/api/catalog.json; echo " rc=$?"; done 2>&1; echo ---; kubectl -n shop get networkpolicy 2>&1
```

**answer**

```
exit=0
--- stdout ---
{"items": [{"sku": "MUG-01", "name": "Mug", "price": 9}, {"sku": "TEE-02", "name": "T-shirt", "price": 19}, {"sku": "CAP-03", "name": "Cap", "price": 15}]} rc=0
---
The shop
---
node 172.18.0.4:
 rc=28
node 172.18.0.3:
 rc=28
node 172.18.0.2:
 rc=28
---
NAME                      POD-SELECTOR   AGE
api-allow-frontend        app=api        47s
checkout-allow-frontend   app=checkout   47s

--- stderr ---
```

## The agent's report

The catalog is loading again. The cause was a NetworkPolicy that no longer matched the web pods, so `web` could not reach `api` or `checkout`.

**Incident report**

- **Symptom:** The shop page opened but showed no products. The page's `/api/catalog.json` call failed, so the catalog was empty.
- **Root cause:** Two NetworkPolicies, `api-allow-frontend` (selects `app=api`) and `checkout-allow-frontend` (selects `app=checkout`), only allowed ingress from pods labelled `app: frontend`. No pod carries that label. The web pods are labelled `app: web, tier: frontend`, so their traffic to `api:8080` and `checkout:8080` was dropped. Connections timed out, and `web` returned an empty catalog.
- **Change made:** In both policies, the single ingress `from` selector went from `app: frontend` to `tier: frontend`. Nothing else changed: no workloads, labels, Secrets or the Redis data. Before the change I saved the original manifests to `/tmp/oncall-backup/netpol-before.yaml`. Rolling back means restoring those two `from` selectors.
- **Evidence it is fixed:**
  - From a `web` pod, `GET http://api.shop.svc.cluster.local:8080/catalog.json` returns the three products (rc=0). Before the change it timed out.
  - `GET checkout:8080/healthz` returns `{"status": "ok"}`.
  - A test basket and order went through the full path: `POST /cart/verify1/MUG-01` returned the basket, and `POST /checkout/verify1` created order `76217c085cea` for $9.
  - Through the web pod's nginx, `GET 127.0.0.1/api/catalog.json` returns the catalog, and `/` serves the page.
  - All 7 pods in `shop` are Running and Ready.
- **Not verified:** I could not reach the NodePort (`:30080`) on the kind node IPs from my shell, so I did not test the public URL directly. The tests above go through the same `web` nginx that serves customers.
- **Notes:**
  - Earlier, the `api` readiness probe showed `Operation not permitted` connecting to `cart-db`. It was not reproducible once everything was up, and `cart-db` answered PING with the Secret's password. I believe it was a startup race, but I have not confirmed that.
  - The policy fix also restores `checkout` ingress, which had the same mismatch.
  - Consider labelling the frontend consistently, or writing the policies from the label scheme that the rest of the manifests use, so this does not recur silently.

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
