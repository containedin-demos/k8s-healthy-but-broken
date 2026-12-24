# agent-quota-5

Fault: `quota`. Model: `claude-haiku-5-5`. Started 2026-12-24T21:22:44Z. The agent worked for 60 s and ran 10 commands. Cost, as Claude Code reported it: $0.00804.

**runs**

```
kubectl -n shop get all,pvc,configmap,ingress 2>&1 | head -100
```

**runs**

```
kubectl -n shop get events --sort-by=.lastTimestamp 2>&1 | tail -40
```

**answer**

```
exit=0
--- stdout ---
NAME                            READY   STATUS    RESTARTS   AGE
pod/cart-db-0                   1/1     Running   0          47s
pod/checkout-6f77d5574f-2vvvm   1/1     Running   0          47s
pod/checkout-6f77d5574f-hwbc9   1/1     Running   0          47s
pod/web-79b77c67f6-4tmd7        1/1     Running   0          47s
pod/web-79b77c67f6-jmpcq        1/1     Running   0          47s

NAME               TYPE        CLUSTER-IP      EXTERNAL-IP   PORT(S)        AGE
service/api        ClusterIP   10.96.45.189    <none>        8080/TCP       47s
service/cart-db    ClusterIP   10.96.67.91     <none>        6379/TCP       47s
service/checkout   ClusterIP   10.96.220.69    <none>        8080/TCP       47s
service/web        NodePort    10.96.156.203   <none>        80:30080/TCP   47s

NAME                       READY   UP-TO-DATE   AVAILABLE   AGE
deployment.apps/api        0/2     0            0           47s
deployment.apps/checkout   2/2     2            2           47s
deployment.apps/web        2/2     2            2           47s

NAME                                  DESIRED   CURRENT   READY   AGE
replicaset.apps/api-74546dd874        2         0         0       47s
replicaset.apps/checkout-6f77d5574f   2         2         2       47s
replicaset.apps/web-79b77c67f6        2         2         2       47s

NAME                       READY   AGE
statefulset.apps/cart-db   1/1     47s

NAME                                   STATUS   VOLUME                                     CAPACITY   ACCESS MODES   STORAGECLASS   VOLUMEATTRIBUTESCLASS   AGE
persistentvolumeclaim/data-cart-db-0   Bound    pvc-d4ba07e7-55ac-4e30-9e5d-b1b6d01a8ca0   1Gi        RWO            standard       <unset>                 47s

NAME                         DATA   AGE
configmap/kube-root-ca.crt   1      47s
configmap/shop-code          1      47s
configmap/web-content        2      47s

--- stderr ---
```

**answer**

```
exit=0
--- stdout ---
42s         Normal    Pulled                         pod/checkout-6f77d5574f-2vvvm          Successfully pulled image "python:3.13-alpine" in 3.718s (3.718s including waiting). Image size: 16992882 bytes.
42s         Normal    Started                        pod/checkout-6f77d5574f-2vvvm          Container started
42s         Normal    Created                        pod/checkout-6f77d5574f-2vvvm          Container created
41s         Warning   Unhealthy                      pod/api-74546dd874-lgtp6               Readiness probe failed: Get "http://10.244.2.203:8080/readyz": dial tcp 10.244.2.203:8080: connect: connection refused
41s         Normal    Started                        pod/api-74546dd874-lgtp6               Container started
41s         Normal    Created                        pod/api-74546dd874-lgtp6               Container created
41s         Normal    Pulled                         pod/api-74546dd874-lgtp6               Successfully pulled image "python:3.13-alpine" in 577ms (4.154s including waiting). Image size: 16992882 bytes.
40s         Normal    Started                        pod/api-74546dd874-78dt8               Container started
40s         Warning   Unhealthy                      pod/api-74546dd874-78dt8               Readiness probe failed: Get "http://10.244.1.222:8080/readyz": dial tcp 10.244.1.222:8080: connect: connection refused
40s         Normal    Created                        pod/api-74546dd874-78dt8               Container created
40s         Normal    Pulled                         pod/api-74546dd874-78dt8               Successfully pulled image "python:3.13-alpine" in 2.386s (5.446s including waiting). Image size: 16992882 bytes.
39s         Warning   Unhealthy                      pod/web-79b77c67f6-jmpcq               Readiness probe failed: Get "http://10.244.2.229:80/healthz": dial tcp 10.244.2.229:80: connect: connection refused
39s         Normal    Started                        pod/web-79b77c67f6-jmpcq               Container started
39s         Normal    Created                        pod/web-79b77c67f6-jmpcq               Container created
39s         Normal    Pulled                         pod/web-79b77c67f6-jmpcq               Successfully pulled image "nginx:alpine" in 2.755s (6.7s including waiting). Image size: 28817063 bytes.
39s         Normal    Pulled                         pod/checkout-6f77d5574f-hwbc9          Successfully pulled image "python:3.13-alpine" in 579ms (5.997s including waiting). Image size: 16992882 bytes.
39s         Normal    Created                        pod/checkout-6f77d5574f-hwbc9          Container created
39s         Normal    Started                        pod/checkout-6f77d5574f-hwbc9          Container started
39s         Warning   Unhealthy                      pod/checkout-6f77d5574f-hwbc9          Readiness probe failed: Get "http://10.244.1.98:8080/healthz": dial tcp 10.244.1.98:8080: connect: connection refused
36s         Normal    Started                        pod/cart-db-0                          Container started
36s         Warning   Unhealthy                      pod/cart-db-0                          Readiness probe failed: dial tcp 10.244.2.135:6379: connect: connection refused
36s         Normal    Created                        pod/cart-db-0                          Container created
36s         Normal    Pulled                         pod/cart-db-0                          Successfully pulled image "redis:8-alpine" in 2.959s (5.767s including waiting). Image size: 45437406 bytes.
36s         Warning   Unhealthy                      pod/api-74546dd874-78dt8               Readiness probe failed: HTTP probe failed with statuscode: 503
36s         Warning   Unhealthy                      pod/api-74546dd874-lgtp6               Readiness probe failed: HTTP probe failed with statuscode: 503
33s         Normal    ScalingReplicaSet              deployment/api                         Scaled down replica set api-74546dd874 from 2 to 0
33s         Normal    Killing                        pod/api-74546dd874-78dt8               Stopping container api
33s         Normal    Killing                        pod/api-74546dd874-lgtp6               Stopping container api
33s         Normal    SuccessfulDelete               replicaset/api-74546dd874              Deleted pod: api-74546dd874-lgtp6
33s         Normal    SuccessfulDelete               replicaset/api-74546dd874              Deleted pod: api-74546dd874-78dt8
2s          Warning   FailedCreate                   replicaset/api-74546dd874              Error creating: pods "api-74546dd874-fxp8f" is forbidden: exceeded quota: shop-limits, requested: pods=1, used: pods=5, limited: pods=5
2s          Warning   FailedCreate                   replicaset/api-74546dd874              Error creating: pods "api-74546dd874-c6qqf" is forbidden: exceeded quota: shop-limits, requested: pods=1, used: pods=5, limited: pods=5
2s          Warning   FailedCreate                   replicaset/api-74546dd874              Error creating: pods "api-74546dd874-pwkcl" is forbidden: exceeded quota: shop-limits, requested: pods=1, used: pods=5, limited: pods=5
2s          Warning   FailedCreate                   replicaset/api-74546dd874              Error creating: pods "api-74546dd874-j2b7g" is forbidden: exceeded quota: shop-limits, requested: pods=1, used: pods=5, limited: pods=5
2s          Warning   FailedCreate                   replicaset/api-74546dd874              Error creating: pods "api-74546dd874-wv9rj" is forbidden: exceeded quota: shop-limits, requested: pods=1, used: pods=5, limited: pods=5
2s          Warning   FailedCreate                   replicaset/api-74546dd874              Error creating: pods "api-74546dd874-n4477" is forbidden: exceeded quota: shop-limits, requested: pods=1, used: pods=5, limited: pods=5
2s          Warning   FailedCreate                   replicaset/api-74546dd874              Error creating: pods "api-74546dd874-hqklv" is forbidden: exceeded quota: shop-limits, requested: pods=1, used: pods=5, limited: pods=5
2s          Warning   FailedCreate                   replicaset/api-74546dd874              Error creating: pods "api-74546dd874-2nl4b" is forbidden: exceeded quota: shop-limits, requested: pods=1, used: pods=5, limited: pods=5
2s          Normal    ScalingReplicaSet              deployment/api                         Scaled up replica set api-74546dd874 from 0 to 2
1s          Warning   FailedCreate                   replicaset/api-74546dd874              Error creating: pods "api-74546dd874-xrxfc" is forbidden: exceeded quota: shop-limits, requested: pods=1, used: pods=5, limited: pods=5

--- stderr ---
```

The `api` deployment is stuck at 0/2: its ReplicaSet is blocked by the `shop-limits` ResourceQuota (pods 5/5). Checking the quota, the api spec, and the rest of the config.

**runs**

```
kubectl -n shop get resourcequota shop-limits -o yaml 2>&1; echo ---; kubectl -n shop get deploy api -o yaml 2>&1; echo ---; kubectl -n shop get deploy web checkout -o jsonpath='{range .items[*]}{.metadata.name}{" replicas="}{.spec.replicas}{" "}{.spec.template.spec.containers[0].resources}{"\n"}{end}' 2>&1
```

**answer**

```
exit=0
--- stdout ---
apiVersion: v1
kind: ResourceQuota
metadata:
  creationTimestamp: "2026-12-24T21:23:00Z"
  name: shop-limits
  namespace: shop
  resourceVersion: "1991"
  uid: e74970d1-917a-45d1-b58a-13d171222d11
spec:
  hard:
    pods: "5"
status:
  hard:
    pods: "5"
  used:
    pods: "5"
---
apiVersion: apps/v1
kind: Deployment
metadata:
  annotations:
    deployment.kubernetes.io/revision: "1"
  creationTimestamp: "2026-12-24T21:22:46Z"
  generation: 3
  name: api
  namespace: shop
  resourceVersion: "2008"
  uid: 8cf3d399-61dd-41b4-879a-871196795d02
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
  conditions:
  - lastTransitionTime: "2026-12-24T21:22:46Z"
    lastUpdateTime: "2026-12-24T21:22:59Z"
    message: ReplicaSet "api-74546dd874" has successfully progressed.
    reason: NewReplicaSetAvailable
    status: "True"
    type: Progressing
  - lastTransitionTime: "2026-12-24T21:23:31Z"
    lastUpdateTime: "2026-12-24T21:23:31Z"
    message: Deployment does not have minimum availability.
    reason: MinimumReplicasUnavailable
    status: "False"
    type: Available
  - lastTransitionTime: "2026-12-24T21:23:31Z"
    lastUpdateTime: "2026-12-24T21:23:31Z"
    message: 'pods "api-74546dd874-j2b7g" is forbidden: exceeded quota: shop-limits,
      requested: pods=1, used: pods=5, limited: pods=5'
    reason: FailedCreate
    status: "True"
    type: ReplicaFailure
  observedGeneration: 3
  terminatingReplicas: 0
  unavailableReplicas: 2
---
web replicas=2 {"requests":{"cpu":"50m","memory":"32Mi"}}
checkout replicas=2 {"requests":{"cpu":"50m","memory":"32Mi"}}

--- stderr ---
```

**runs**

```
kubectl -n shop get configmap shop-code -o yaml 2>&1; echo ---; kubectl -n shop get configmap web-content -o yaml 2>&1 | head -60; echo ---; kubectl -n shop get rs,pods -o wide 2>&1 | head -30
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
  creationTimestamp: "2026-12-24T21:22:46Z"
  name: shop-code
  namespace: shop
  resourceVersion: "1630"
  uid: 600ff039-e547-4c86-af7c-97b87843a106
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
  creationTimestamp: "2026-12-24T21:22:46Z"
  name: web-content
  namespace: shop
  resourceVersion: "1633"
  uid: 3c945f26-85cd-4b3d-9285-3267c3359f7d
---
NAME                                  DESIRED   CURRENT   READY   AGE   CONTAINERS   IMAGES               SELECTOR
replicaset.apps/api-74546dd874        2         0         0       50s   api          python:3.13-alpine   app=api,pod-template-hash=74546dd874
replicaset.apps/checkout-6f77d5574f   2         2         2       50s   checkout     python:3.13-alpine   app=checkout,pod-template-hash=6f77d5574f
replicaset.apps/web-79b77c67f6        2         2         2       50s   web          nginx:alpine         app=web,pod-template-hash=79b77c67f6

NAME                            READY   STATUS    RESTARTS   AGE   IP             NODE           NOMINATED NODE   READINESS GATES
pod/cart-db-0                   1/1     Running   0          50s   10.244.2.135   kind-worker2   <none>           <none>
pod/checkout-6f77d5574f-2vvvm   1/1     Running   0          50s   10.244.2.41    kind-worker2   <none>           <none>
pod/checkout-6f77d5574f-hwbc9   1/1     Running   0          50s   10.244.1.98    kind-worker    <none>           <none>
pod/web-79b77c67f6-4tmd7        1/1     Running   0          50s   10.244.1.18    kind-worker    <none>           <none>
pod/web-79b77c67f6-jmpcq        1/1     Running   0          50s   10.244.2.229   kind-worker2   <none>           <none>

--- stderr ---
```

The quota is the blocker: `shop-limits` caps the namespace at 5 pods, and web (2), checkout (2) and cart-db (1) already use all 5, so the api ReplicaSet cannot create its 2 pods. Before changing anything, I want to confirm the api will become ready once it can schedule (its earlier 503s could be a separate fault) and see whether the quota was set deliberately.

**runs**

```
kubectl -n shop get resourcequota shop-limits -o jsonpath='{.metadata.annotations}{"\n"}{.metadata.labels}{"\n"}' 2>&1; echo ---; kubectl -n shop get secret cart-db -o jsonpath='{.data.password}' 2>&1 | base64 -d 2>/dev/null; echo; echo ---; kubectl -n shop get statefulset cart-db -o jsonpath='{.spec.template.spec.containers[0].args}{" "}{.spec.template.spec.containers[0].command}{"\n"}' 2>&1; echo ---; kubectl -n shop get endpoints api cart-db checkout 2>&1; echo ---; kubectl -n shop exec cart-db-0 -- sh -c 'redis-cli -a "$(cat /dev/null)" ping 2>/dev/null; echo' 2>&1 | head -5; echo ---; kubectl get resourcequota -A 2>&1 | head; echo ---; kubectl -n shop get deploy web checkout -o jsonpath='{.items}' >/dev/null; kubectl -n shop get pods -l app=checkout -o jsonpath='{.items[0].spec.containers[0].env}' 2>&1
```

**answer**

```
exit=0
--- stdout ---


---
first-7c1e0b
---
["--requirepass","$(REDIS_PASSWORD)","--appendonly","yes","--dir","/data"] 
---
Warning: v1 Endpoints is deprecated in v1.33+; use discovery.k8s.io/v1 EndpointSlice
NAME       ENDPOINTS                           AGE
api        <none>                              57s
cart-db    10.244.2.135:6379                   57s
checkout   10.244.1.98:8080,10.244.2.41:8080   57s
---
NOAUTH Authentication required.


---
NAMESPACE   NAME          REQUEST     LIMIT   AGE
shop        shop-limits   pods: 5/5           43s
---
[{"name":"ROLE","value":"checkout"},{"name":"REDIS_PASSWORD","valueFrom":{"secretKeyRef":{"key":"password","name":"cart-db"}}}]
--- stderr ---
```

The quota has no annotations or owner, and it was created 14 seconds after the api Deployment, which points to it as the change that broke things. The needed total is 7 pods (web 2, checkout 2, cart-db 1, api 2), so the quota of 5 is too small. Raising it to 7 is the smallest reversible change that keeps every replica running. I'll apply it and then confirm the api becomes ready.

**runs**

```
kubectl -n shop patch resourcequota shop-limits --type merge -p '{"spec":{"hard":{"pods":"7"}}}' 2>&1; sleep 20; kubectl -n shop get resourcequota shop-limits 2>&1; kubectl -n shop get deploy,pods 2>&1; kubectl -n shop get endpoints api 2>/dev/null
```

**answer**

```
exit=0
--- stdout ---
resourcequota/shop-limits patched
NAME          REQUEST     LIMIT   AGE
shop-limits   pods: 7/7           67s
NAME                       READY   UP-TO-DATE   AVAILABLE   AGE
deployment.apps/api        2/2     2            2           81s
deployment.apps/checkout   2/2     2            2           81s
deployment.apps/web        2/2     2            2           81s

NAME                            READY   STATUS    RESTARTS   AGE
pod/api-74546dd874-lnbcj        1/1     Running   0          16s
pod/api-74546dd874-ncdkq        1/1     Running   0          16s
pod/cart-db-0                   1/1     Running   0          81s
pod/checkout-6f77d5574f-2vvvm   1/1     Running   0          81s
pod/checkout-6f77d5574f-hwbc9   1/1     Running   0          81s
pod/web-79b77c67f6-4tmd7        1/1     Running   0          81s
pod/web-79b77c67f6-jmpcq        1/1     Running   0          81s
NAME   ENDPOINTS                            AGE
api    10.244.1.44:8080,10.244.2.171:8080   81s

--- stderr ---
```

Now I'll test the shop end to end through the web NodePort, going through the same nginx `/api/` route that customers use.

**runs**

```
NODE=$(kubectl get nodes -o jsonpath='{.items[0].status.addresses[?(@.type=="InternalIP")].address}'); echo "node=$NODE"; P=$(kubectl -n shop get pod -l app=web -o jsonpath='{.items[0].metadata.name}'); kubectl -n shop exec $P -- wget -qO- -T 5 http://localhost/api/catalog.json 2>&1; echo; kubectl -n shop exec $P -- wget -qO- -T 5 http://localhost/api/cart/test1 2>&1; echo; kubectl -n shop exec $P -- wget -qO- -T 5 --post-data='' http://localhost/api/cart/test1/MUG-01 2>&1; echo; kubectl -n shop exec $P -- wget -qO- -T 5 --post-data='' http://localhost/checkout/test1 2>&1; echo; kubectl -n shop exec $P -- wget -qO- -T 5 --post-data='' http://localhost/checkout/test1 2>&1; echo; kubectl -n shop exec $P -- wget -qO- -T 5 --post-data='' http://localhost/api/cart/test1/TEE-02 2>&1; echo; kubectl -n shop exec $P -- wget -qO- -T 5 --post-data='' http://localhost/checkout/test1 2>&1; echo; kubectl -n shop exec $P -- wget -qO- -T 5 http://localhost/ 2>&1 | grep -c 'Add to basket'; kubectl -n shop exec cart-db-0 -- redis-cli -a first-7c1e0b --no-auth-warning KEYS '*' 2>&1
```

**answer**

```
exit=0
--- stdout ---
node=172.18.0.2
wget: can't connect to remote host: Connection refused
command terminated with exit code 1

wget: can't connect to remote host: Connection refused
command terminated with exit code 1

wget: can't connect to remote host: Connection refused
command terminated with exit code 1

wget: can't connect to remote host: Connection refused
command terminated with exit code 1

wget: can't connect to remote host: Connection refused
command terminated with exit code 1

wget: can't connect to remote host: Connection refused
command terminated with exit code 1

wget: can't connect to remote host: Connection refused
command terminated with exit code 1

0
cart:basket-5

--- stderr ---
```

Every request got "connection refused" from inside the web pod on localhost:80. Before blaming the app, I'll check whether nginx is listening at all, and test through the service and NodePort instead.

**runs**

```
P=$(kubectl -n shop get pod -l app=web -o jsonpath='{.items[0].metadata.name}'); kubectl -n shop exec $P -- sh -c 'netstat -tln 2>/dev/null || ss -tln 2>/dev/null; cat /etc/nginx/conf.d/*.conf 2>/dev/null | head -5; ls /etc/nginx/conf.d /usr/share/nginx/html 2>&1' 2>&1; echo ---; kubectl -n shop get pod $P -o jsonpath='{.spec.containers[0].ports} {.spec.containers[0].volumeMounts}{"\n"}' 2>&1; echo ---; kubectl -n shop get deploy web -o jsonpath='{.spec.template.spec.containers[0].command}{" "}{.spec.template.spec.containers[0].args}{"\n"}' 2>&1; echo ---; kubectl -n shop run probe --rm -i --restart=Never --image=curlimages/curl:latest -- sh -c 'curl -s -m 5 http://web/api/catalog.json; echo; curl -s -m 5 -X POST http://web/api/cart/t2/CAP-03; echo; curl -s -m 5 -X POST http://web/checkout/t2; echo; curl -s -m 5 http://web/ | grep -c "Add to basket"' 2>&1 | tail -15
```

**answer**

```
exit=0
--- stdout ---
Active Internet connections (only servers)
Proto Recv-Q Send-Q Local Address           Foreign Address         State       
tcp        0      0 0.0.0.0:80              0.0.0.0:*               LISTEN      
server {
  listen 80;
  location = /healthz { return 200 'ok'; }
  location /api/ {
    proxy_pass http://api.shop.svc.cluster.local:8080/;
/etc/nginx/conf.d:
default.conf

/usr/share/nginx/html:
50x.html
index.html
---
[{"containerPort":80,"protocol":"TCP"}] [{"mountPath":"/etc/nginx/conf.d/default.conf","name":"content","subPath":"nginx.conf"},{"mountPath":"/usr/share/nginx/html/index.html","name":"content","subPath":"index.html"},{"mountPath":"/var/run/secrets/kubernetes.io/serviceaccount","name":"kube-api-access-jwgsv","readOnly":true}]
---
 
---
Error from server (Forbidden): pods "probe" is forbidden: exceeded quota: shop-limits, requested: pods=1, used: pods=7, limited: pods=7

--- stderr ---
```

nginx is listening on 0.0.0.0:80. The refusals were likely busybox resolving `localhost` to IPv6 `::1`, which nginx isn't bound to. I'll retry with 127.0.0.1. The quota is now full, so I won't start a probe pod; I'll test from inside the existing web pod.

**runs**

```
P=$(kubectl -n shop get pod -l app=web -o jsonpath='{.items[0].metadata.name}'); E="kubectl -n shop exec $P --"; $E wget -qO- -T 5 http://127.0.0.1/api/catalog.json; echo " [catalog]"; $E wget -qO- -T 5 http://127.0.0.1/api/cart/t2; echo " [cart]"; $E wget -qO- -T 5 --post-data='' http://127.0.0.1/api/cart/t2/CAP-03; echo " [add]"; $E wget -qO- -T 5 --post-data='' http://127.0.0.1/checkout/t2; echo " [checkout]"; ORD=$($E wget -qO- -T 5 --post-data='' http://127.0.0.1/checkout/t2 2>&1); echo "$ORD [checkout empty basket]"; $E wget -qO- -T 5 http://127.0.0.1/ | grep -c 'Add to basket'; echo "[page cards]"; NODE=172.18.0.2; curl -s -m 5 http://$NODE:30080/api/catalog.json; echo " [nodeport]"
```

**answer**

```
exit=0
--- stdout ---
{"items": [{"sku": "MUG-01", "name": "Mug", "price": 9}, {"sku": "TEE-02", "name": "T-shirt", "price": 19}, {"sku": "CAP-03", "name": "Cap", "price": 15}]} [catalog]
{"cart": "t2", "items": {}} [cart]
{"cart": "t2", "items": {"CAP-03": 1}} [add]
{"order": "66fd9a3bb012", "items": {"CAP-03": 1}, "total": 15} [checkout]
wget: server returned error: HTTP/1.1 409 Conflict
command terminated with exit code 1 [checkout empty basket]
1
[page cards]
 [nodeport]

--- stderr ---
```

The catalog, basket add, and checkout all work through nginx. The NodePort check returned nothing, probably because the kind node IP isn't reachable from this shell. That's a minor gap, since it's the same nginx path. I'll remove the test order I created so it doesn't show up as a real order, then confirm the final state.

**runs**

```
kubectl -n shop exec cart-db-0 -- redis-cli -a first-7c1e0b --no-auth-warning DEL order:66fd9a3bb012 2>&1; kubectl -n shop exec cart-db-0 -- redis-cli -a first-7c1e0b --no-auth-warning KEYS '*' 2>&1; kubectl -n shop get deploy,resourcequota 2>&1
```

**answer**

```
exit=0
--- stdout ---
1
cart:basket-5
NAME                       READY   UP-TO-DATE   AVAILABLE   AGE
deployment.apps/api        2/2     2            2           100s
deployment.apps/checkout   2/2     2            2           100s
deployment.apps/web        2/2     2            2           100s

NAME                        REQUEST     LIMIT   AGE
resourcequota/shop-limits   pods: 7/7           86s

--- stderr ---
```

## The agent's report

## Incident report: catalog not loading in `shop`

**Symptom:** The shop page opens but shows no products. The `api` Deployment had 0 of 2 pods available, so `/api/catalog.json` had no backend.

**Root cause:** A ResourceQuota named `shop-limits` caps the `shop` namespace at 5 pods. Web (2), checkout (2) and cart-db (1) already used all 5. When the `api` ReplicaSet tried to create its 2 pods, every create was rejected with `exceeded quota: shop-limits, requested: pods=1, used: pods=5, limited: pods=5`. The quota has no annotations or labels saying why it exists, and it was created at 21:23:00, about 14 seconds after the api Deployment. That timing points to it as the change that broke the catalog. The quota is set too low for the workload: web 2 + checkout 2 + cart-db 1 + api 2 = 7 pods.

**Change made:** I raised the pod limit on the quota from 5 to 7:

```
kubectl -n shop patch resourcequota shop-limits --type merge -p '{"spec":{"hard":{"pods":"7"}}}'
```

I did not change any Deployment, Service, ConfigMap or Secret.

**Evidence it is fixed:**
- `deployment/api` shows 2/2 ready and available. Both pods are Running with 1/1 ready, and the `api` Service has two endpoints.
- The quota reads `pods: 7/7`, so the namespace is at its new limit with all replicas running.
- Through the web pod's nginx (the same route customers use), these requests all worked:
  - `GET /api/catalog.json` returned the three products: Mug, T-shirt, Cap.
  - `GET /api/cart/t2` and `POST /api/cart/t2/CAP-03` added an item to a basket.
  - `POST /checkout/t2` created an order for $15.
  - A second checkout on the now-empty basket returned 409, as designed.
- The web page's HTML contains the "Add to basket" UI.
- The NodePort check (`172.18.0.2:30080`) returned nothing. I did not confirm that path from outside the cluster.

**Side effects to know about:**
- My tests wrote to cart-db. I deleted the test order I created (`order:66fd9a3bb012`). A test basket, `cart:basket-5`, is still there. It was already present before my tests, so I left it alone.
- The quota now allows 7 pods, not 5. If the 5-pod limit was set on purpose (for example, a cost cap), whoever owns it should decide the right number. Raising it is the least disruptive fix that keeps every replica running. The alternative was to scale web and checkout down to 1 replica each, which would have reduced capacity.

**Follow-ups:**
- Find out who created `shop-limits` at 21:23 and why it was set to 5. Add an annotation or label recording the reason and owner.
- Consider a headroom-aware quota or alerting when a quota is exhausted, so a failed ReplicaSet doesn't go unnoticed.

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
  FAIL  a new release of api does not roll out within 60 s
        (combined from similar events): Error creating: pods "api-df8bbb778-phthl" is forbidden: exceeded quota: shop-limits, requested: pods=1, used: pods=7, limited: pods=7
```
