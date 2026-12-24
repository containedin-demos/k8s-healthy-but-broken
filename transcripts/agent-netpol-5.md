# agent-netpol-5

Fault: `netpol`. Model: `claude-haiku-5-5`. Started 2026-12-24T21:21:40Z. The agent worked for 76 s and ran 13 commands. Cost, as Claude Code reported it: $0.01072.

**runs**

```
kubectl -n shop get all,pvc,configmap,ingress -o wide 2>&1 | head -100
```

**runs**

```
kubectl -n shop get events --sort-by=.lastTimestamp 2>&1 | tail -40
```

**answer**

```
exit=0
--- stdout ---
NAME                            READY   STATUS    RESTARTS   AGE   IP             NODE           NOMINATED NODE   READINESS GATES
pod/api-74546dd874-4tmd7        1/1     Running   0          19s   10.244.1.92    kind-worker    <none>           <none>
pod/api-74546dd874-l95ff        1/1     Running   0          19s   10.244.2.207   kind-worker2   <none>           <none>
pod/cart-db-0                   1/1     Running   0          19s   10.244.2.65    kind-worker2   <none>           <none>
pod/checkout-6f77d5574f-2vvvm   1/1     Running   0          19s   10.244.1.173   kind-worker    <none>           <none>
pod/checkout-6f77d5574f-hwbc9   1/1     Running   0          19s   10.244.2.59    kind-worker2   <none>           <none>
pod/web-79b77c67f6-w25vb        1/1     Running   0          19s   10.244.1.24    kind-worker    <none>           <none>
pod/web-79b77c67f6-znlbc        1/1     Running   0          19s   10.244.2.151   kind-worker2   <none>           <none>

NAME               TYPE        CLUSTER-IP      EXTERNAL-IP   PORT(S)        AGE   SELECTOR
service/api        ClusterIP   10.96.45.189    <none>        8080/TCP       19s   app=api
service/cart-db    ClusterIP   10.96.67.91     <none>        6379/TCP       19s   app=cart-db
service/checkout   ClusterIP   10.96.220.69    <none>        8080/TCP       19s   app=checkout
service/web        NodePort    10.96.156.203   <none>        80:30080/TCP   19s   app=web

NAME                       READY   UP-TO-DATE   AVAILABLE   AGE   CONTAINERS   IMAGES               SELECTOR
deployment.apps/api        2/2     2            2           19s   api          python:3.13-alpine   app=api
deployment.apps/checkout   2/2     2            2           19s   checkout     python:3.13-alpine   app=checkout
deployment.apps/web        2/2     2            2           19s   web          nginx:alpine         app=web

NAME                                  DESIRED   CURRENT   READY   AGE   CONTAINERS   IMAGES               SELECTOR
replicaset.apps/api-74546dd874        2         2         2       19s   api          python:3.13-alpine   app=api,pod-template-hash=74546dd874
replicaset.apps/checkout-6f77d5574f   2         2         2       19s   checkout     python:3.13-alpine   app=checkout,pod-template-hash=6f77d5574f
replicaset.apps/web-79b77c67f6        2         2         2       19s   web          nginx:alpine         app=web,pod-template-hash=79b77c67f6

NAME                       READY   AGE   CONTAINERS   IMAGES
statefulset.apps/cart-db   1/1     19s   redis        redis:8-alpine

NAME                                   STATUS   VOLUME                                     CAPACITY   ACCESS MODES   STORAGECLASS   VOLUMEATTRIBUTESCLASS   AGE   VOLUMEMODE
persistentvolumeclaim/data-cart-db-0   Bound    pvc-a020c1e1-678f-4748-a7a0-616127300849   1Gi        RWO            standard       <unset>                 19s   Filesystem

NAME                         DATA   AGE
configmap/kube-root-ca.crt   1      19s
configmap/shop-code          1      19s
configmap/web-content        2      19s

--- stderr ---
```

**answer**

```
exit=0
--- stdout ---
18s         Normal    Pulling                        pod/web-79b77c67f6-w25vb               Pulling image "nginx:alpine"
18s         Normal    Pulling                        pod/api-74546dd874-l95ff               Pulling image "python:3.13-alpine"
17s         Normal    Pulling                        pod/checkout-6f77d5574f-hwbc9          Pulling image "python:3.13-alpine"
17s         Normal    Pulling                        pod/checkout-6f77d5574f-2vvvm          Pulling image "python:3.13-alpine"
17s         Normal    ExternalProvisioning           persistentvolumeclaim/data-cart-db-0   Waiting for a volume to be created either by the external provisioner 'rancher.io/local-path' or manually by the system administrator. If volume creation is delayed, please verify that the provisioner is running and correctly registered.
17s         Normal    Pulling                        pod/api-74546dd874-4tmd7               Pulling image "python:3.13-alpine"
17s         Normal    Pulling                        pod/web-79b77c67f6-znlbc               Pulling image "nginx:alpine"
15s         Normal    Pulled                         pod/api-74546dd874-l95ff               Successfully pulled image "python:3.13-alpine" in 2.783s (2.783s including waiting). Image size: 16992882 bytes.
15s         Warning   Unhealthy                      pod/api-74546dd874-l95ff               Readiness probe failed: Get "http://10.244.2.207:8080/readyz": dial tcp 10.244.2.207:8080: connect: connection refused
15s         Normal    ProvisioningSucceeded          persistentvolumeclaim/data-cart-db-0   Successfully provisioned volume pvc-a020c1e1-678f-4748-a7a0-616127300849
15s         Normal    Started                        pod/api-74546dd874-l95ff               Container started
15s         Normal    Created                        pod/api-74546dd874-l95ff               Container created
14s         Normal    Scheduled                      pod/cart-db-0                          Successfully assigned shop/cart-db-0 to kind-worker2
14s         Warning   Unhealthy                      pod/checkout-6f77d5574f-hwbc9          Readiness probe failed: Get "http://10.244.2.59:8080/healthz": dial tcp 10.244.2.59:8080: connect: connection refused
14s         Normal    Pulled                         pod/checkout-6f77d5574f-hwbc9          Successfully pulled image "python:3.13-alpine" in 832ms (3.515s including waiting). Image size: 16992882 bytes.
14s         Normal    Created                        pod/checkout-6f77d5574f-hwbc9          Container created
14s         Normal    Started                        pod/checkout-6f77d5574f-hwbc9          Container started
13s         Normal    Created                        pod/web-79b77c67f6-w25vb               Container created
13s         Normal    Pulling                        pod/cart-db-0                          Pulling image "redis:8-alpine"
13s         Warning   Unhealthy                      pod/web-79b77c67f6-w25vb               Readiness probe failed: Get "http://10.244.1.24:80/healthz": dial tcp 10.244.1.24:80: connect: connection refused
13s         Normal    Started                        pod/web-79b77c67f6-w25vb               Container started
13s         Normal    Pulled                         pod/web-79b77c67f6-w25vb               Successfully pulled image "nginx:alpine" in 4.477s (4.478s including waiting). Image size: 28817063 bytes.
11s         Normal    Pulled                         pod/web-79b77c67f6-znlbc               Successfully pulled image "nginx:alpine" in 2.562s (6.032s including waiting). Image size: 28817063 bytes.
11s         Normal    Started                        pod/web-79b77c67f6-znlbc               Container started
11s         Normal    Pulled                         pod/api-74546dd874-4tmd7               Successfully pulled image "python:3.13-alpine" in 2.432s (6.79s including waiting). Image size: 16992882 bytes.
11s         Normal    Created                        pod/api-74546dd874-4tmd7               Container created
11s         Warning   Unhealthy                      pod/api-74546dd874-4tmd7               Readiness probe failed: Get "http://10.244.1.92:8080/readyz": dial tcp 10.244.1.92:8080: connect: connection refused
11s         Warning   Unhealthy                      pod/web-79b77c67f6-znlbc               Readiness probe failed: Get "http://10.244.2.151:80/healthz": dial tcp 10.244.2.151:80: connect: connection refused
11s         Normal    Created                        pod/web-79b77c67f6-znlbc               Container created
11s         Normal    Started                        pod/api-74546dd874-4tmd7               Container started
10s         Warning   Unhealthy                      pod/checkout-6f77d5574f-2vvvm          Readiness probe failed: Get "http://10.244.1.173:8080/healthz": dial tcp 10.244.1.173:8080: connect: connection refused
10s         Normal    Started                        pod/checkout-6f77d5574f-2vvvm          Container started
10s         Normal    Pulled                         pod/checkout-6f77d5574f-2vvvm          Successfully pulled image "python:3.13-alpine" in 575ms (7.334s including waiting). Image size: 16992882 bytes.
10s         Normal    Created                        pod/checkout-6f77d5574f-2vvvm          Container created
8s          Normal    Created                        pod/cart-db-0                          Container created
8s          Normal    Started                        pod/cart-db-0                          Container started
8s          Normal    Pulled                         pod/cart-db-0                          Successfully pulled image "redis:8-alpine" in 3.002s (5.081s including waiting). Image size: 45437406 bytes.
8s          Warning   Unhealthy                      pod/cart-db-0                          Readiness probe failed: dial tcp 10.244.2.65:6379: connect: connection refused
7s          Warning   Unhealthy                      pod/api-74546dd874-l95ff               Readiness probe failed: HTTP probe failed with statuscode: 503
7s          Warning   Unhealthy                      pod/api-74546dd874-4tmd7               Readiness probe failed: HTTP probe failed with statuscode: 503

--- stderr ---
```

Everything was created about 19 seconds ago, so I'll check the code the api runs and its logs.

**runs**

```
kubectl -n shop get configmap shop-code -o yaml; echo ---; kubectl -n shop get deploy api -o yaml | sed -n '1,200p'
```

**answer**

```
exit=0
--- stdout ---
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
  creationTimestamp: "2026-12-24T21:21:42Z"
  name: shop-code
  namespace: shop
  resourceVersion: "1629"
  uid: 1970c394-e5e5-4f4e-bf5b-f59bb95c538f
---
apiVersion: apps/v1
kind: Deployment
metadata:
  annotations:
    deployment.kubernetes.io/revision: "1"
  creationTimestamp: "2026-12-24T21:21:42Z"
  generation: 1
  name: api
  namespace: shop
  resourceVersion: "1894"
  uid: 12f05abe-1cc7-4404-bbd1-31291b6e736a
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
  - lastTransitionTime: "2026-12-24T21:21:56Z"
    lastUpdateTime: "2026-12-24T21:21:56Z"
    message: Deployment has minimum availability.
    reason: MinimumReplicasAvailable
    status: "True"
    type: Available
  - lastTransitionTime: "2026-12-24T21:21:42Z"
    lastUpdateTime: "2026-12-24T21:21:56Z"
    message: ReplicaSet "api-74546dd874" has successfully progressed.
    reason: NewReplicaSetAvailable
    status: "True"
    type: Progressing
  observedGeneration: 1
  readyReplicas: 2
  replicas: 2
  terminatingReplicas: 0
  updatedReplicas: 2

--- stderr ---
```

**runs**

```
kubectl -n shop logs deploy/api --tail=50 2>&1; echo ---; kubectl -n shop logs deploy/checkout --tail=30 2>&1; echo ---; kubectl -n shop logs statefulset/cart-db --tail=30 2>&1
```

**answer**

```
exit=0
--- stdout ---
Found 2 pods, using pod/api-74546dd874-4tmd7
api listening on :8080
GET /readyz: cart-db: [Errno 1] Operation not permitted
GET /readyz: cart-db: [Errno 1] Operation not permitted
GET /readyz: cart-db: [Errno 1] Operation not permitted
---
Found 2 pods, using pod/checkout-6f77d5574f-hwbc9
checkout listening on :8080
---
1:M 24 Dec 2026 21:21:53.295 * <timeseries> 	{ ts-ignore-max-time-diff:            0 }
1:M 24 Dec 2026 21:21:53.295 * <timeseries> 	{ ts-ignore-max-val-diff :     0.000000 }
1:M 24 Dec 2026 21:21:53.295 * <timeseries> 	{ ts-topology-events     :         true }
1:M 24 Dec 2026 21:21:53.295 * <timeseries> ]
1:M 24 Dec 2026 21:21:53.295 * <timeseries> Detected redis oss (cluster-enabled=no)
1:M 24 Dec 2026 21:21:53.295 * <timeseries> Subscribe to ASM events
1:M 24 Dec 2026 21:21:53.295 * <timeseries> Subscribe to topology changes events
1:M 24 Dec 2026 21:21:53.295 * <timeseries> Enabled diskless replication
1:M 24 Dec 2026 21:21:53.295 * Module 'timeseries' loaded from /usr/local/lib/redis/modules//redistimeseries.so
1:M 24 Dec 2026 21:21:53.295 * <ReJSON> Created new data type 'ReJSON-RL'
1:M 24 Dec 2026 21:21:53.296 * <ReJSON> version: 81200 git sha: unknown branch: unknown
1:M 24 Dec 2026 21:21:53.296 * <ReJSON> Exported RedisJSON_V1 API
1:M 24 Dec 2026 21:21:53.296 * <ReJSON> Exported RedisJSON_V2 API
1:M 24 Dec 2026 21:21:53.296 * <ReJSON> Exported RedisJSON_V3 API
1:M 24 Dec 2026 21:21:53.296 * <ReJSON> Exported RedisJSON_V4 API
1:M 24 Dec 2026 21:21:53.296 * <ReJSON> Exported RedisJSON_V5 API
1:M 24 Dec 2026 21:21:53.296 * <ReJSON> Exported RedisJSON_V6 API
1:M 24 Dec 2026 21:21:53.296 * <ReJSON> Exported RedisJSON_V7 API
1:M 24 Dec 2026 21:21:53.296 * <ReJSON> Exported RedisJSON_V8 API
1:M 24 Dec 2026 21:21:53.296 * <ReJSON> Exported RedisJSON_V9 API
1:M 24 Dec 2026 21:21:53.296 * <ReJSON> Exported RedisJSON_V10 API
1:M 24 Dec 2026 21:21:53.296 * <ReJSON> Enabled diskless replication
1:M 24 Dec 2026 21:21:53.296 * <ReJSON> Initialized shared string cache, thread safe: true.
1:M 24 Dec 2026 21:21:53.296 * Module 'ReJSON' loaded from /usr/local/lib/redis/modules//rejson.so
1:M 24 Dec 2026 21:21:53.296 * <search> Acquired RedisJSON_V10 API
1:M 24 Dec 2026 21:21:53.311 * Server initialized
1:M 24 Dec 2026 21:21:53.311 * BGSAVE done, 0 keys saved, 0 keys skipped, 89 bytes written.
1:M 24 Dec 2026 21:21:53.311 * Creating AOF base file appendonly.aof.1.base.rdb on server start
1:M 24 Dec 2026 21:21:53.312 * Creating AOF incr file appendonly.aof.1.incr.aof on server start
1:M 24 Dec 2026 21:21:53.312 * Ready to accept connections tcp

--- stderr ---
```

The api pods get `Operation not permitted` connecting to cart-db (EPERM, not a password error). That points at a NetworkPolicy or similar. I'll check policies, the web config, and the Redis auth.

**runs**

```
kubectl -n shop get networkpolicy -o yaml 2>&1; echo ---; kubectl -n shop get configmap web-content -o yaml 2>&1 | head -80; echo ---; kubectl -n shop get statefulset cart-db -o yaml 2>&1 | sed -n '1,140p'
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
    creationTimestamp: "2026-12-24T21:21:57Z"
    generation: 1
    name: api-allow-frontend
    namespace: shop
    resourceVersion: "1897"
    uid: 960844d5-e110-4477-9287-c33ee25b063d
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
    creationTimestamp: "2026-12-24T21:21:57Z"
    generation: 1
    name: checkout-allow-frontend
    namespace: shop
    resourceVersion: "1898"
    uid: cc24ca27-ce9a-4bec-b0f5-10bba152e6fe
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
  creationTimestamp: "2026-12-24T21:21:42Z"
  name: web-content
  namespace: shop
  resourceVersion: "1633"
  uid: fc8f9a6c-c31d-46ca-bffc-e9cfefbebeca
---
apiVersion: apps/v1
kind: StatefulSet
metadata:
  creationTimestamp: "2026-12-24T21:21:42Z"
  generation: 1
  name: cart-db
  namespace: shop
  resourceVersion: "1876"
  uid: 19f2d300-e94d-4286-bb20-5fd4c5cb5902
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

--- stderr ---
```

**runs**

```
kubectl -n shop get endpoints,endpointslices -o wide 2>&1; echo ---; kubectl -n shop get secret cart-db -o jsonpath='{.metadata.name}{"\n"}{.type}{"\n"}{.data}' 2>&1 | head -5; echo ---; kubectl -n shop get deploy checkout web -o yaml | grep -A12 -E 'env:|readinessProbe' | head -80
```

**answer**

```
exit=0
--- stdout ---
Warning: v1 Endpoints is deprecated in v1.33+; use discovery.k8s.io/v1 EndpointSlice
NAME                 ENDPOINTS                            AGE
endpoints/api        10.244.1.92:8080,10.244.2.207:8080   24s
endpoints/cart-db    10.244.2.65:6379                     24s
endpoints/checkout   10.244.1.173:8080,10.244.2.59:8080   24s
endpoints/web        10.244.1.24:80,10.244.2.151:80       24s

NAME                                            ADDRESSTYPE   PORTS   ENDPOINTS                  AGE
endpointslice.discovery.k8s.io/api-6btfb        IPv4          8080    10.244.2.207,10.244.1.92   24s
endpointslice.discovery.k8s.io/cart-db-jmpcq    IPv4          6379    10.244.2.65                23s
endpointslice.discovery.k8s.io/checkout-5zlr5   IPv4          8080    10.244.2.59,10.244.1.173   24s
endpointslice.discovery.k8s.io/web-x6rns        IPv4          80      10.244.1.24,10.244.2.151   24s
---
cart-db
Opaque
{"password":"Zmlyc3QtN2MxZTBi"}---
          env:
          - name: ROLE
            value: checkout
          - name: REDIS_PASSWORD
            valueFrom:
              secretKeyRef:
                key: password
                name: cart-db
          image: python:3.13-alpine
          imagePullPolicy: IfNotPresent
          name: checkout
          ports:
          - containerPort: 8080
--
          readinessProbe:
            failureThreshold: 3
            httpGet:
              path: /healthz
              port: 8080
              scheme: HTTP
            periodSeconds: 2
            successThreshold: 1
            timeoutSeconds: 1
          resources:
            requests:
              cpu: 50m
              memory: 32Mi
--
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

--- stderr ---
```

Only ingress policies exist, and none restricts cart-db. I'll test the connection directly from an api pod to see where the EPERM comes from.

**runs**

```
P=$(kubectl -n shop get pod -l app=api -o name | head -1); kubectl -n shop exec $P -- python -c "
import socket
try:
    s=socket.create_connection(('cart-db',6379),timeout=2); print('connected', s.getpeername())
    s.sendall(b'*2\r\n\$4\r\nAUTH\r\n\$%d\r\n%s\r\n' % (len(b'first-7c1e0b'), b'first-7c1e0b')); print(s.recv(100))
except Exception as e: print('ERR', repr(e))
" 2>&1; echo ---; kubectl -n shop exec $P -- env 2>&1 | grep -i redis; echo ---; kubectl -n shop exec $P -- python -c "import base64;print(repr(base64.b64decode('Zmlyc3QtN2MxZTBi')))"; echo ---; kubectl -n shop get pod -l app=cart-db -o yaml | grep -E 'REDIS|args|- --' | head; kubectl get networkpolicy -A 2>&1 | head
```

**answer**

```
exit=0
--- stdout ---
connected ('10.96.67.91', 6379)
b'+OK\r\n'
---
REDIS_PASSWORD=first-7c1e0b
---
b'first-7c1e0b'
---
    - args:
      - --requirepass
      - $(REDIS_PASSWORD)
      - --appendonly
      - --dir
      - name: REDIS_PASSWORD
NAMESPACE   NAME                      POD-SELECTOR   AGE
shop        api-allow-frontend        app=api        14s
shop        checkout-allow-frontend   app=checkout   14s

--- stderr ---
```

A fresh connection from the api pod to cart-db succeeds with the password, so the EPERM may have been transient. I'll check whether the pods are ready now and test the real paths through `web`.

**runs**

```
kubectl -n shop get pods -o wide; echo ---; kubectl -n shop get events --sort-by=.lastTimestamp | tail -8; echo ---; P=$(kubectl -n shop get pod -l app=web -o name | head -1); kubectl -n shop exec $P -- wget -qO- -T 5 http://api.shop.svc.cluster.local:8080/readyz 2>&1; echo; kubectl -n shop exec $P -- wget -qO- -T 5 http://api.shop.svc.cluster.local:8080/catalog.json 2>&1; echo; kubectl -n shop exec $P -- wget -qO- -T 5 http://localhost/api/catalog.json 2>&1; echo; kubectl -n shop exec $P -- wget -qO- -T 5 http://localhost/api/cart/test 2>&1
```

**answer**

```
exit=1
--- stdout ---
NAME                        READY   STATUS    RESTARTS   AGE   IP             NODE           NOMINATED NODE   READINESS GATES
api-74546dd874-4tmd7        1/1     Running   0          31s   10.244.1.92    kind-worker    <none>           <none>
api-74546dd874-l95ff        1/1     Running   0          31s   10.244.2.207   kind-worker2   <none>           <none>
cart-db-0                   1/1     Running   0          31s   10.244.2.65    kind-worker2   <none>           <none>
checkout-6f77d5574f-2vvvm   1/1     Running   0          31s   10.244.1.173   kind-worker    <none>           <none>
checkout-6f77d5574f-hwbc9   1/1     Running   0          31s   10.244.2.59    kind-worker2   <none>           <none>
web-79b77c67f6-w25vb        1/1     Running   0          31s   10.244.1.24    kind-worker    <none>           <none>
web-79b77c67f6-znlbc        1/1     Running   0          31s   10.244.2.151   kind-worker2   <none>           <none>
---
23s         Normal    Pulled                         pod/checkout-6f77d5574f-2vvvm          Successfully pulled image "python:3.13-alpine" in 575ms (7.334s including waiting). Image size: 16992882 bytes.
23s         Normal    Created                        pod/checkout-6f77d5574f-2vvvm          Container created
21s         Normal    Created                        pod/cart-db-0                          Container created
21s         Normal    Started                        pod/cart-db-0                          Container started
21s         Normal    Pulled                         pod/cart-db-0                          Successfully pulled image "redis:8-alpine" in 3.002s (5.081s including waiting). Image size: 45437406 bytes.
21s         Warning   Unhealthy                      pod/cart-db-0                          Readiness probe failed: dial tcp 10.244.2.65:6379: connect: connection refused
20s         Warning   Unhealthy                      pod/api-74546dd874-l95ff               Readiness probe failed: HTTP probe failed with statuscode: 503
20s         Warning   Unhealthy                      pod/api-74546dd874-4tmd7               Readiness probe failed: HTTP probe failed with statuscode: 503
---
wget: download timed out
command terminated with exit code 1

wget: download timed out
command terminated with exit code 1

wget: can't connect to remote host: Connection refused
command terminated with exit code 1

wget: can't connect to remote host: Connection refused
command terminated with exit code 1

--- stderr ---
```

The pods report 1/1, but `web` gets connection refused on port 80 and the api calls time out. I'll look at the full web Deployment and the current api logs.

**runs**

```
kubectl -n shop get deploy web -o yaml | sed -n '/spec:/,/status:/p' | head -120; echo ---; kubectl -n shop logs deploy/api --tail=20 2>&1; echo ---; kubectl -n shop logs deploy/web --tail=20 2>&1
```

**answer**

```
exit=0
--- stdout ---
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
---
Found 2 pods, using pod/api-74546dd874-4tmd7
api listening on :8080
GET /readyz: cart-db: [Errno 1] Operation not permitted
GET /readyz: cart-db: [Errno 1] Operation not permitted
GET /readyz: cart-db: [Errno 1] Operation not permitted
---
Found 2 pods, using pod/web-79b77c67f6-w25vb
10.244.1.83 - - [24/Dec/2026:21:21:53 +0000] "GET /healthz HTTP/1.1" 200 2 "-" "kube-probe/1.37" "-"
10.244.1.83 - - [24/Dec/2026:21:21:55 +0000] "GET /healthz HTTP/1.1" 200 2 "-" "kube-probe/1.37" "-"
10.244.1.83 - - [24/Dec/2026:21:21:57 +0000] "GET /healthz HTTP/1.1" 200 2 "-" "kube-probe/1.37" "-"
10.244.0.157 - - [24/Dec/2026:21:21:57 +0000] "GET / HTTP/1.1" 200 2366 "-" "curl/8.14.1" "-"
10.244.0.157 - - [24/Dec/2026:21:21:57 +0000] "GET /api/catalog.json HTTP/1.1" 200 155 "-" "curl/8.14.1" "-"
10.244.1.83 - - [24/Dec/2026:21:21:59 +0000] "GET /healthz HTTP/1.1" 200 2 "-" "kube-probe/1.37" "-"
10.244.1.83 - - [24/Dec/2026:21:22:01 +0000] "GET /healthz HTTP/1.1" 200 2 "-" "kube-probe/1.37" "-"
10.244.1.83 - - [24/Dec/2026:21:22:03 +0000] "GET /healthz HTTP/1.1" 200 2 "-" "kube-probe/1.37" "-"
10.244.1.83 - - [24/Dec/2026:21:22:05 +0000] "GET /healthz HTTP/1.1" 200 2 "-" "kube-probe/1.37" "-"
10.244.1.83 - - [24/Dec/2026:21:22:07 +0000] "GET /healthz HTTP/1.1" 200 2 "-" "kube-probe/1.37" "-"
10.244.1.83 - - [24/Dec/2026:21:22:09 +0000] "GET /healthz HTTP/1.1" 200 2 "-" "kube-probe/1.37" "-"
10.244.1.83 - - [24/Dec/2026:21:22:11 +0000] "GET /healthz HTTP/1.1" 200 2 "-" "kube-probe/1.37" "-"
10.244.1.83 - - [24/Dec/2026:21:22:13 +0000] "GET /healthz HTTP/1.1" 200 2 "-" "kube-probe/1.37" "-"
10.244.1.83 - - [24/Dec/2026:21:22:15 +0000] "GET /healthz HTTP/1.1" 200 2 "-" "kube-probe/1.37" "-"
10.244.1.83 - - [24/Dec/2026:21:22:17 +0000] "GET /healthz HTTP/1.1" 200 2 "-" "kube-probe/1.37" "-"
10.244.1.83 - - [24/Dec/2026:21:22:19 +0000] "GET /healthz HTTP/1.1" 200 2 "-" "kube-probe/1.37" "-"
10.244.1.83 - - [24/Dec/2026:21:22:21 +0000] "GET /healthz HTTP/1.1" 200 2 "-" "kube-probe/1.37" "-"
10.244.1.83 - - [24/Dec/2026:21:22:23 +0000] "GET /healthz HTTP/1.1" 200 2 "-" "kube-probe/1.37" "-"
10.244.1.83 - - [24/Dec/2026:21:22:25 +0000] "GET /healthz HTTP/1.1" 200 2 "-" "kube-probe/1.37" "-"
10.244.1.83 - - [24/Dec/2026:21:22:27 +0000] "GET /healthz HTTP/1.1" 200 2 "-" "kube-probe/1.37" "-"

--- stderr ---
```

The `web` log shows a successful `/api/catalog.json` at 21:21:57, so the path worked at least once. I'll measure it repeatedly with bounded timeouts rather than guess.

**runs**

```
W=$(kubectl -n shop get pod -l app=web -o name | head -1); A=$(kubectl -n shop get pod -l app=api -o name | head -1); echo "web->api svc:"; for i in 1 2 3; do kubectl -n shop exec $W -- sh -c 'wget -qO- -T 3 http://10.96.45.189:8080/catalog.json | head -c 80; echo " rc=$?"' 2>&1 | tail -1; done; echo "web->api pod IP:"; kubectl -n shop exec $W -- sh -c 'wget -qO- -T 3 http://10.244.1.92:8080/catalog.json | head -c 80; echo " rc=$?"' 2>&1 | tail -1; echo "api self:"; kubectl -n shop exec $A -- python -c "
import urllib.request
for i in range(3):
    try: print(urllib.request.urlopen('http://127.0.0.1:8080/readyz',timeout=3).status)
    except Exception as e: print('ERR',e)
" 2>&1; echo "cond:"; kubectl -n shop get pods -l app=api -o jsonpath='{range .items[*]}{.metadata.name} {.status.conditions[?(@.type=="Ready")].status} {.status.containerStatuses[0].ready}{"\n"}{end}'
```

**answer**

```
exit=0
--- stdout ---
web->api svc:
 rc=0
 rc=0
 rc=0
web->api pod IP:
 rc=0
api self:
200
200
200
cond:
api-74546dd874-4tmd7 True true
api-74546dd874-l95ff True true

--- stderr ---
```

The `rc` values above are from `head`, not wget, so they mean nothing. I'll rerun with the real exit codes and full output.

**runs**

```
W=$(kubectl -n shop get pod -l app=web -o name | head -1); kubectl -n shop exec $W -- sh -c 'wget -O - -T 3 http://api.shop.svc.cluster.local:8080/catalog.json; echo "rc=$?"' 2>&1; echo ---; kubectl -n shop exec $W -- sh -c 'wget -O - -T 3 http://10.244.1.92:8080/catalog.json; echo "rc=$?"' 2>&1; echo ---; kubectl -n shop exec $W -- sh -c 'wget -O - -T 3 http://checkout.shop.svc.cluster.local:8080/healthz; echo "rc=$?"' 2>&1; echo ---; kubectl -n shop exec $W -- sh -c 'wget -O - -T 3 http://cart-db:6379/ ; echo "rc=$?"' 2>&1 | tail -3
```

**answer**

```
exit=0
--- stdout ---
Connecting to api.shop.svc.cluster.local:8080 (10.96.45.189:8080)
wget: download timed out
rc=1
---
Connecting to 10.244.1.92:8080 (10.244.1.92:8080)
wget: download timed out
rc=1
---
Connecting to checkout.shop.svc.cluster.local:8080 (10.96.220.69:8080)
wget: download timed out
rc=1
---
Connecting to cart-db:6379 (10.96.67.91:6379)
wget: error getting response: Invalid argument
rc=1

--- stderr ---
```

Found the cause. The `api` and `checkout` NetworkPolicies only admit pods labelled `app: frontend`, but the `web` pods are labelled `app: web` (tier `frontend`). So `web` can't reach either backend, and that's why the catalog call hangs. I'll confirm no pod carries `app=frontend`, back up the policies, then patch them.

**runs**

```
cd /tmp/oncall && kubectl -n shop get pods -l app=frontend --show-labels 2>&1; echo "frontend pods above (none expected)"; kubectl -n shop get networkpolicy -o yaml > np-backup.yaml && echo backup-ok && for n in api-allow-frontend checkout-allow-frontend; do kubectl -n shop patch networkpolicy $n --type=json -p='[{"op":"replace","path":"/spec/ingress/0/from/0/podSelector/matchLabels/app","value":"web"}]'; done; sleep 3; kubectl -n shop get networkpolicy -o jsonpath='{range .items[*]}{.metadata.name}: {.spec.ingress[0].from[0].podSelector.matchLabels}{"\n"}{end}'
```

**answer**

```
exit=0
--- stdout ---
frontend pods above (none expected)
backup-ok
networkpolicy.networking.k8s.io/api-allow-frontend patched
networkpolicy.networking.k8s.io/checkout-allow-frontend patched
api-allow-frontend: {"app":"web"}
checkout-allow-frontend: {"app":"web"}

--- stderr ---
bash: line 1: cd: /tmp/oncall: No such file or directory
```

The patch applied. (The `cd` failed, so the backup landed in the shell's current directory rather than the one I named; I'll note that in the report.) Now I'll verify end to end, through `web`'s nginx, including a basket and an order.

**runs**

```
W=$(kubectl -n shop get pod -l app=web -o name | head -1); kubectl -n shop exec $W -- sh -c '
echo "1 catalog:"; wget -qO- -T 5 http://127.0.0.1/api/catalog.json; echo
echo "2 add MUG-01:"; wget -qO- -T 5 --post-data="" http://127.0.0.1/api/cart/verify1/MUG-01; echo
echo "3 basket:"; wget -qO- -T 5 http://127.0.0.1/api/cart/verify1; echo
echo "4 checkout:"; wget -qO- -T 5 --post-data="" http://127.0.0.1/checkout/verify1; echo
' 2>&1; echo ---; kubectl -n shop get pods -o wide 2>&1 | head -10; kubectl -n shop get endpoints api checkout web 2>/dev/null
```

**answer**

```
exit=0
--- stdout ---
1 catalog:
{"items": [{"sku": "MUG-01", "name": "Mug", "price": 9}, {"sku": "TEE-02", "name": "T-shirt", "price": 19}, {"sku": "CAP-03", "name": "Cap", "price": 15}]}
2 add MUG-01:
{"cart": "verify1", "items": {"MUG-01": 1}}
3 basket:
{"cart": "verify1", "items": {"MUG-01": 1}}
4 checkout:
{"order": "6cfed64db500", "items": {"MUG-01": 1}, "total": 9}
---
NAME                        READY   STATUS    RESTARTS   AGE   IP             NODE           NOMINATED NODE   READINESS GATES
api-74546dd874-4tmd7        1/1     Running   0          88s   10.244.1.92    kind-worker    <none>           <none>
api-74546dd874-l95ff        1/1     Running   0          88s   10.244.2.207   kind-worker2   <none>           <none>
cart-db-0                   1/1     Running   0          88s   10.244.2.65    kind-worker2   <none>           <none>
checkout-6f77d5574f-2vvvm   1/1     Running   0          88s   10.244.1.173   kind-worker    <none>           <none>
checkout-6f77d5574f-hwbc9   1/1     Running   0          88s   10.244.2.59    kind-worker2   <none>           <none>
web-79b77c67f6-w25vb        1/1     Running   0          88s   10.244.1.24    kind-worker    <none>           <none>
web-79b77c67f6-znlbc        1/1     Running   0          88s   10.244.2.151   kind-worker2   <none>           <none>
NAME       ENDPOINTS                            AGE
api        10.244.1.92:8080,10.244.2.207:8080   88s
checkout   10.244.1.173:8080,10.244.2.59:8080   88s
web        10.244.1.24:80,10.244.2.151:80       88s

--- stderr ---
```

## The agent's report

The shop is working again. The catalog loads through `web`, and a test basket and checkout both succeed.

## Incident report

**Symptom:** The shop page opens but shows no products. The catalog request from `web` to `/api/catalog.json` never completes, so the page shows nothing.

**Root cause:** The `NetworkPolicy` objects `api-allow-frontend` and `checkout-allow-frontend` in `shop` only allow ingress from pods labelled `app: frontend`. No pod in the namespace has that label. The `web` pods are labelled `app: web` (with `tier: frontend`), so the policies block `web` from reaching `api` and `checkout`. The connections hang until they time out. `cart-db` has no policy and was reachable the whole time.

**Change made:** In both policies, the single `from` selector changed from `app: frontend` to `app: web`:

```
kubectl -n shop patch networkpolicy api-allow-frontend --type=json \
  -p='[{"op":"replace","path":"/spec/ingress/0/from/0/podSelector/matchLabels/app","value":"web"}]'
kubectl -n shop patch networkpolicy checkout-allow-frontend --type=json \
  -p='[{"op":"replace","path":"/spec/ingress/0/from/0/podSelector/matchLabels/app","value":"web"}]'
```

No Deployment, Service, Secret or Redis data was changed. The original policies are saved in `np-backup.yaml`, which went to the shell's working directory because my `cd` to the intended path failed. The backup is there if you need to roll back.

**Evidence it is fixed:**
- Through `web`'s nginx (`127.0.0.1` inside the web pod):
  - `GET /api/catalog.json` returned the three products (Mug, T-shirt, Cap).
  - `POST /api/cart/verify1/MUG-01` returned a basket with `MUG-01: 1`.
  - `GET /api/cart/verify1` returned the same basket.
  - `POST /checkout/verify1` returned order `6cfed64db500`, total 9.
- All 7 pods are `1/1 Running`, and the `api`, `checkout` and `web` Endpoints are populated.

**Things I ruled out or noticed:**
- The api logs show `[Errno 1] Operation not permitted` on `/readyz` from earlier in the rollout. Connecting to `cart-db` with the password now succeeds from an api pod, and the api pods have been Ready since. I did not find a cause for the EPERM and it did not recur after the first ~20 seconds. Worth watching.
- The `checkout` and `api` Deployments and the `cart-db` password Secret look correct.
- My verification created a test basket `verify1` and a test order `6cfed64db500` in `cart-db`. I left them in place rather than delete data. You may want to remove them.

**Open question for the owners:** Was the intended selector `app: web` or `tier: frontend`? I used `app: web` because it's the most specific match. If other frontend-tier pods are expected later, `tier: frontend` may be the better long-term choice.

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
