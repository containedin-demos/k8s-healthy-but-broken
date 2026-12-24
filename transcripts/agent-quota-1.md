# agent-quota-1

Fault: `quota`. Model: `claude-haiku-5-5`. Started 2026-12-24T21:10:32Z. The agent worked for 64 s and ran 11 commands. Cost, as Claude Code reported it: $0.00913.

**runs**

```
kubectl -n shop get all,pvc,events --sort-by=.lastTimestamp 2>&1 | tail -80
```

**runs**

```
kubectl -n shop get deploy,sts -o wide 2>&1; kubectl -n shop get cm,svc,ingress 2>&1
```

**answer**

```
exit=0
--- stdout ---
error: couldn't find any field with path "{.lastTimestamp}" in the list of objects

--- stderr ---
```

**answer**

```
exit=0
--- stdout ---
NAME                       READY   UP-TO-DATE   AVAILABLE   AGE   CONTAINERS   IMAGES               SELECTOR
deployment.apps/api        0/2     0            0           47s   api          python:3.13-alpine   app=api
deployment.apps/checkout   2/2     2            2           47s   checkout     python:3.13-alpine   app=checkout
deployment.apps/web        2/2     2            2           47s   web          nginx:alpine         app=web

NAME                       READY   AGE   CONTAINERS   IMAGES
statefulset.apps/cart-db   1/1     47s   redis        redis:8-alpine
NAME                         DATA   AGE
configmap/kube-root-ca.crt   1      47s
configmap/shop-code          1      47s
configmap/web-content        2      47s

NAME               TYPE        CLUSTER-IP      EXTERNAL-IP   PORT(S)        AGE
service/api        ClusterIP   10.96.45.189    <none>        8080/TCP       47s
service/cart-db    ClusterIP   10.96.67.91     <none>        6379/TCP       47s
service/checkout   ClusterIP   10.96.220.69    <none>        8080/TCP       47s
service/web        NodePort    10.96.156.203   <none>        80:30080/TCP   47s

--- stderr ---
```

The `api` deployment has 0 ready replicas. I'll look at its pods and events.

**runs**

```
kubectl -n shop get pods -o wide 2>&1; kubectl -n shop describe deploy api 2>&1 | tail -40; kubectl -n shop get events --sort-by=.metadata.creationTimestamp 2>&1 | tail -30
```

**answer**

```
exit=0
--- stdout ---
NAME                        READY   STATUS    RESTARTS   AGE   IP             NODE           NOMINATED NODE   READINESS GATES
cart-db-0                   1/1     Running   0          49s   10.244.2.139   kind-worker2   <none>           <none>
checkout-6f77d5574f-272jh   1/1     Running   0          49s   10.244.2.80    kind-worker2   <none>           <none>
checkout-6f77d5574f-rpd8r   1/1     Running   0          49s   10.244.1.167   kind-worker    <none>           <none>
web-79b77c67f6-jwgsv        1/1     Running   0          49s   10.244.1.15    kind-worker    <none>           <none>
web-79b77c67f6-w25vb        1/1     Running   0          49s   10.244.2.81    kind-worker2   <none>           <none>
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
  Type             Status  Reason
  ----             ------  ------
  Progressing      True    NewReplicaSetAvailable
  Available        False   MinimumReplicasUnavailable
  ReplicaFailure   True    FailedCreate
OldReplicaSets:    <none>
NewReplicaSet:     api-74546dd874 (0/2 replicas created)
Events:
  Type    Reason             Age               From                   Message
  ----    ------             ----              ----                   -------
  Normal  ScalingReplicaSet  35s               deployment-controller  Scaled down replica set api-74546dd874 from 2 to 0
  Normal  ScalingReplicaSet  4s (x2 over 49s)  deployment-controller  Scaled up replica set api-74546dd874 from 0 to 2
41s         Normal    Started                        pod/api-74546dd874-x6rns               Container started
41s         Warning   Unhealthy                      pod/api-74546dd874-x6rns               Readiness probe failed: Get "http://10.244.1.140:8080/readyz": dial tcp 10.244.1.140:8080: connect: connection refused
41s         Warning   Unhealthy                      pod/web-79b77c67f6-w25vb               Readiness probe failed: Get "http://10.244.2.81:80/healthz": dial tcp 10.244.2.81:80: connect: connection refused
41s         Normal    Started                        pod/web-79b77c67f6-w25vb               Container started
41s         Normal    Created                        pod/web-79b77c67f6-w25vb               Container created
41s         Normal    Pulled                         pod/web-79b77c67f6-w25vb               Successfully pulled image "nginx:alpine" in 3.055s (6.644s including waiting). Image size: 28817063 bytes.
38s         Warning   Unhealthy                      pod/api-74546dd874-x6rns               Readiness probe failed: HTTP probe failed with statuscode: 503
40s         Normal    Pulled                         pod/checkout-6f77d5574f-rpd8r          Successfully pulled image "python:3.13-alpine" in 577ms (7.121s including waiting). Image size: 16992882 bytes.
40s         Normal    Created                        pod/checkout-6f77d5574f-rpd8r          Container created
40s         Normal    Started                        pod/checkout-6f77d5574f-rpd8r          Container started
40s         Warning   Unhealthy                      pod/checkout-6f77d5574f-rpd8r          Readiness probe failed: Get "http://10.244.1.167:8080/healthz": dial tcp 10.244.1.167:8080: connect: connection refused
38s         Normal    Started                        pod/cart-db-0                          Container started
38s         Warning   Unhealthy                      pod/cart-db-0                          Readiness probe failed: dial tcp 10.244.2.139:6379: connect: connection refused
38s         Normal    Created                        pod/cart-db-0                          Container created
38s         Normal    Pulled                         pod/cart-db-0                          Successfully pulled image "redis:8-alpine" in 2.962s (5.737s including waiting). Image size: 45437406 bytes.
35s         Normal    ScalingReplicaSet              deployment/api                         Scaled down replica set api-74546dd874 from 2 to 0
35s         Normal    Killing                        pod/api-74546dd874-l95ff               Stopping container api
35s         Normal    Killing                        pod/api-74546dd874-x6rns               Stopping container api
35s         Normal    SuccessfulDelete               replicaset/api-74546dd874              Deleted pod: api-74546dd874-l95ff
35s         Normal    SuccessfulDelete               replicaset/api-74546dd874              Deleted pod: api-74546dd874-x6rns
4s          Warning   FailedCreate                   replicaset/api-74546dd874              Error creating: pods "api-74546dd874-pwkcl" is forbidden: exceeded quota: shop-limits, requested: pods=1, used: pods=5, limited: pods=5
4s          Warning   FailedCreate                   replicaset/api-74546dd874              Error creating: pods "api-74546dd874-wv9rj" is forbidden: exceeded quota: shop-limits, requested: pods=1, used: pods=5, limited: pods=5
4s          Warning   FailedCreate                   replicaset/api-74546dd874              Error creating: pods "api-74546dd874-fxp8f" is forbidden: exceeded quota: shop-limits, requested: pods=1, used: pods=5, limited: pods=5
4s          Warning   FailedCreate                   replicaset/api-74546dd874              Error creating: pods "api-74546dd874-c6qqf" is forbidden: exceeded quota: shop-limits, requested: pods=1, used: pods=5, limited: pods=5
4s          Warning   FailedCreate                   replicaset/api-74546dd874              Error creating: pods "api-74546dd874-n4477" is forbidden: exceeded quota: shop-limits, requested: pods=1, used: pods=5, limited: pods=5
4s          Warning   FailedCreate                   replicaset/api-74546dd874              Error creating: pods "api-74546dd874-j2b7g" is forbidden: exceeded quota: shop-limits, requested: pods=1, used: pods=5, limited: pods=5
4s          Warning   FailedCreate                   replicaset/api-74546dd874              Error creating: pods "api-74546dd874-hqklv" is forbidden: exceeded quota: shop-limits, requested: pods=1, used: pods=5, limited: pods=5
3s          Warning   FailedCreate                   replicaset/api-74546dd874              Error creating: pods "api-74546dd874-2nl4b" is forbidden: exceeded quota: shop-limits, requested: pods=1, used: pods=5, limited: pods=5
3s          Warning   FailedCreate                   replicaset/api-74546dd874              Error creating: pods "api-74546dd874-xrxfc" is forbidden: exceeded quota: shop-limits, requested: pods=1, used: pods=5, limited: pods=5
2s          Warning   FailedCreate                   replicaset/api-74546dd874              (combined from similar events): Error creating: pods "api-74546dd874-lcwfd" is forbidden: exceeded quota: shop-limits, requested: pods=1, used: pods=5, limited: pods=5

--- stderr ---
```

The `api` pods are blocked by a ResourceQuota (`shop-limits`: pods 5/5). I'll check the quota, the api code, and the readiness failures before changing anything.

**runs**

```
kubectl -n shop get resourcequota shop-limits -o yaml 2>&1; kubectl -n shop describe resourcequota 2>&1; kubectl -n shop get rs,pods -o wide 2>&1; kubectl -n shop get deploy api -o yaml 2>&1 | head -120
```

**answer**

```
exit=0
--- stdout ---
apiVersion: v1
kind: ResourceQuota
metadata:
  creationTimestamp: "2026-12-24T21:10:47Z"
  name: shop-limits
  namespace: shop
  resourceVersion: "1989"
  uid: 2e2422b2-d393-479d-afd8-022ac7c1919f
spec:
  hard:
    pods: "5"
status:
  hard:
    pods: "5"
  used:
    pods: "5"
Name:       shop-limits
Namespace:  shop
Resource    Used  Hard
--------    ----  ----
pods        5     5
NAME                                  DESIRED   CURRENT   READY   AGE   CONTAINERS   IMAGES               SELECTOR
replicaset.apps/api-74546dd874        2         0         0       51s   api          python:3.13-alpine   app=api,pod-template-hash=74546dd874
replicaset.apps/checkout-6f77d5574f   2         2         2       51s   checkout     python:3.13-alpine   app=checkout,pod-template-hash=6f77d5574f
replicaset.apps/web-79b77c67f6        2         2         2       51s   web          nginx:alpine         app=web,pod-template-hash=79b77c67f6

NAME                            READY   STATUS    RESTARTS   AGE   IP             NODE           NOMINATED NODE   READINESS GATES
pod/cart-db-0                   1/1     Running   0          51s   10.244.2.139   kind-worker2   <none>           <none>
pod/checkout-6f77d5574f-272jh   1/1     Running   0          51s   10.244.2.80    kind-worker2   <none>           <none>
pod/checkout-6f77d5574f-rpd8r   1/1     Running   0          51s   10.244.1.167   kind-worker    <none>           <none>
pod/web-79b77c67f6-jwgsv        1/1     Running   0          51s   10.244.1.15    kind-worker    <none>           <none>
pod/web-79b77c67f6-w25vb        1/1     Running   0          51s   10.244.2.81    kind-worker2   <none>           <none>
apiVersion: apps/v1
kind: Deployment
metadata:
  annotations:
    deployment.kubernetes.io/revision: "1"
  creationTimestamp: "2026-12-24T21:10:33Z"
  generation: 3
  name: api
  namespace: shop
  resourceVersion: "2006"
  uid: 28160dc5-d14e-4372-bcec-3c43ebb7244a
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
  - lastTransitionTime: "2026-12-24T21:10:33Z"
    lastUpdateTime: "2026-12-24T21:10:46Z"
    message: ReplicaSet "api-74546dd874" has successfully progressed.
    reason: NewReplicaSetAvailable
    status: "True"
    type: Progressing
  - lastTransitionTime: "2026-12-24T21:11:18Z"
    lastUpdateTime: "2026-12-24T21:11:18Z"
    message: Deployment does not have minimum availability.
    reason: MinimumReplicasUnavailable
    status: "False"
    type: Available
  - lastTransitionTime: "2026-12-24T21:11:18Z"
    lastUpdateTime: "2026-12-24T21:11:18Z"
    message: 'pods "api-74546dd874-j2b7g" is forbidden: exceeded quota: shop-limits,
      requested: pods=1, used: pods=5, limited: pods=5'
    reason: FailedCreate
    status: "True"
    type: ReplicaFailure
  observedGeneration: 3
  terminatingReplicas: 0
  unavailableReplicas: 2

--- stderr ---
```

**runs**

```
kubectl -n shop get cm shop-code -o jsonpath='{.data}' 2>&1 | head -c 6000; echo; kubectl -n shop get cm web-content -o yaml 2>&1 | head -60
```

**answer**

```
exit=0
--- stdout ---
{"shop.py":"\"\"\"The shop's two backends, one file, no dependencies. ROLE picks which one runs.\n\n  ROLE=api       GET  /catalog.json          the products\n                 GET  /cart/\u003cid\u003e             a customer's basket\n                 POST /cart/\u003cid\u003e/\u003csku\u003e       add one product to it\n                 GET  /readyz                ready only while cart-db answers\n  ROLE=checkout  POST /checkout/\u003cid\u003e         turn the basket into an order\n                 GET  /orders/\u003corder\u003e        read an order back\n                 GET  /healthz               the process is up\n\nBaskets and orders are in cart-db (Redis). The password comes from the Secret\ncart-db, as an environment variable, read once when the process starts.\n\"\"\"\nimport json\nimport os\nimport socket\nimport uuid\nfrom http.server import BaseHTTPRequestHandler, ThreadingHTTPServer\n\nROLE = os.environ[\"ROLE\"]\nPASSWORD = os.environ[\"REDIS_PASSWORD\"]\nHOST = os.environ.get(\"REDIS_HOST\", \"cart-db\")\nCATALOG = {\"MUG-01\": (\"Mug\", 9), \"TEE-02\": (\"T-shirt\", 19), \"CAP-03\": (\"Cap\", 15)}\n\n\nclass StoreError(Exception):\n    pass\n\n\ndef redis(*command):\n    \"\"\"One command to Redis, on its own connection. Returns str, int, list or None.\"\"\"\n    def send(sock, parts):\n        out = b\"*%d\\r\\n\" % len(parts)\n        for p in parts:\n            b = str(p).encode()\n            out += b\"$%d\\r\\n%s\\r\\n\" % (len(b), b)\n        sock.sendall(out)\n\n    def read(f):\n        line = f.readline()\n        if not line.endswith(b\"\\r\\n\"):\n            raise StoreError(\"cart-db closed the connection\")\n        kind, rest = line[:1], line[1:-2].decode()\n        if kind == b\"-\":\n            raise StoreError(\"cart-db: \" + rest)\n        if kind == b\":\":\n            return int(rest)\n        if kind == b\"$\":\n            return None if rest == \"-1\" else f.read(int(rest) + 2)[:-2].decode()\n        if kind == b\"*\":\n            return [read(f) for _ in range(int(rest))]\n        return rest\n\n    try:\n        with socket.create_connection((HOST, 6379), timeout=2) as sock, sock.makefile(\"rb\") as f:\n            send(sock, (\"AUTH\", PASSWORD))\n            read(f)\n            send(sock, command)\n            return read(f)\n    except OSError as e:\n        raise StoreError(f\"cart-db: {e}\") from e\n\n\ndef basket(cart):\n    flat = redis(\"HGETALL\", f\"cart:{cart}\")\n    return {sku: int(n) for sku, n in zip(flat[::2], flat[1::2])}\n\n\nclass Handler(BaseHTTPRequestHandler):\n    def answer(self, status, body):\n        data = json.dumps(body).encode()\n        self.send_response(status)\n        self.send_header(\"Content-Type\", \"application/json\")\n        self.send_header(\"Content-Length\", str(len(data)))\n        self.end_headers()\n        self.wfile.write(data)\n\n    def handle_one(self, method):\n        parts = self.path.strip(\"/\").split(\"/\")\n        try:\n            status, body = self.route(method, parts)\n        except StoreError as e:\n            print(f\"{method} {self.path}: {e}\", flush=True)\n            status, body = 503, {\"error\": \"store unavailable\"}\n        self.answer(status, body)\n\n    def do_GET(self):\n        self.handle_one(\"GET\")\n\n    def do_POST(self):\n        self.handle_one(\"POST\")\n\n    def route(self, method, parts):\n        if parts == [\"healthz\"]:\n            return 200, {\"status\": \"ok\"}\n        if ROLE == \"api\":\n            if parts == [\"readyz\"]:\n                redis(\"PING\")\n                return 200, {\"status\": \"ready\"}\n            if parts == [\"catalog.json\"]:\n                return 200, {\"items\": [{\"sku\": s, \"name\": n, \"price\": p} for s, (n, p) in CATALOG.items()]}\n            if parts[0] == \"cart\" and len(parts) == 2 and method == \"GET\":\n                return 200, {\"cart\": parts[1], \"items\": basket(parts[1])}\n            if parts[0] == \"cart\" and len(parts) == 3 and method == \"POST\" and parts[2] in CATALOG:\n                redis(\"HINCRBY\", f\"cart:{parts[1]}\", parts[2], 1)\n                return 200, {\"cart\": parts[1], \"items\": basket(parts[1])}\n        if ROLE == \"checkout\":\n            if parts[0] == \"checkout\" and len(parts) == 2 and method == \"POST\":\n                items = basket(parts[1])\n                if not items:\n                    return 409, {\"error\": \"the basket is empty\"}\n                order = uuid.uuid4().hex[:12]\n                total = sum(CATALOG[s][1] * n for s, n in items.items())\n                redis(\"SET\", f\"order:{order}\", json.dumps({\"order\": order, \"items\": items, \"total\": total}))\n                redis(\"DEL\", f\"cart:{parts[1]}\")\n                return 201, {\"order\": order, \"items\": items, \"total\": total}\n            if parts[0] == \"orders\" and len(parts) == 2 and method == \"GET\":\n                found = redis(\"GET\", f\"order:{parts[1]}\")\n                return (200, json.loads(found)) if found else (404, {\"error\": \"no such order\"})\n        return 404, {\"error\": \"not found\"}\n\n    def log_message(self, *args):\n        pass\n\n\nprint(f\"{ROLE} listening on :8080\", flush=True)\nThreadingHTTPServer((\"\", 8080), Handler).serve_forever()\n"}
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
  resourceVersion: "1633"
  uid: 4d3caa56-be3e-4fe1-8ba9-cd911b010113

--- stderr ---
```

The catalog 503s look like the api's `/readyz` failing its Redis PING. I'll check the cart-db secret and Redis configuration to see whether the password still matches.

**runs**

```
kubectl -n shop get sts cart-db -o yaml 2>&1 | sed -n '1,200p' | grep -v -E '^\s+(uid|resourceVersion|creationTimestamp):' ; echo ----; kubectl -n shop get secret cart-db -o json 2>&1 | python3 -c 'import sys,json,base64; d=json.load(sys.stdin); print({k:base64.b64decode(v).decode() for k,v in d.get("data",{}).items()}); print(d["metadata"].get("creationTimestamp"), d.get("type"))' 2>&1; echo ----; kubectl -n shop get pvc 2>&1
```

**answer**

```
exit=0
--- stdout ---
apiVersion: apps/v1
kind: StatefulSet
metadata:
  generation: 1
  name: cart-db
  namespace: shop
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
----
{'password': 'first-7c1e0b'}
2026-12-24T21:10:33Z Opaque
----
NAME             STATUS   VOLUME                                     CAPACITY   ACCESS MODES   STORAGECLASS   VOLUMEATTRIBUTESCLASS   AGE
data-cart-db-0   Bound    pvc-8cfebc11-6239-46ce-8d5d-b1c3e52c03ac   1Gi        RWO            standard       <unset>                 56s

--- stderr ---
```

The secret and Redis use the same password, so I'll test the Redis AUTH/PING path directly from a running checkout pod, which already has the password in its environment.

**runs**

```
P=$(kubectl -n shop get pod -l app=checkout -o jsonpath='{.items[0].metadata.name}'); kubectl -n shop exec "$P" -- python -I -c '
import os,socket
pw=os.environ["REDIS_PASSWORD"]
s=socket.create_connection(("cart-db",6379),timeout=2)
f=s.makefile("rb")
def send(*p):
    out=b"*%d\r\n"%len(p)
    for x in p:
        b=str(x).encode(); out+=b"$%d\r\n%s\r\n"%(len(b),b)
    s.sendall(out); return f.readline()
print("AUTH",send("AUTH",pw))
print("PING",send("PING"))
print("DBSIZE",send("DBSIZE"))
' 2>&1; echo; kubectl -n shop exec "$P" -- env 2>/dev/null | grep -i redis | sed 's/=.*/=<set>/'
```

**answer**

```
exit=0
--- stdout ---
AUTH b'+OK\r\n'
PING b'+PONG\r\n'
DBSIZE b':1\r\n'

REDIS_PASSWORD=<set>

--- stderr ---
```

Redis is healthy: AUTH, PING and the data all work with the current password. The real blocker is that the `shop-limits` quota (pods: 5) was created at 21:10:47, 14 seconds after the Deployments, and the namespace needs 7 pods (web 2, checkout 2, cart-db 1, api 2). I'll raise the quota to 7, the smallest change that fits the steady state, and then check that the api pods become ready.

**runs**

```
kubectl -n shop patch resourcequota shop-limits --type merge -p '{"spec":{"hard":{"pods":"7"}}}' 2>&1; sleep 25; kubectl -n shop get resourcequota shop-limits 2>&1; kubectl -n shop get pods -o wide 2>&1; kubectl -n shop get deploy 2>&1
```

**answer**

```
exit=0
--- stdout ---
resourcequota/shop-limits patched
NAME          REQUEST     LIMIT   AGE
shop-limits   pods: 7/7           78s
NAME                        READY   STATUS    RESTARTS   AGE   IP             NODE           NOMINATED NODE   READINESS GATES
api-74546dd874-c8s6m        1/1     Running   0          6s    10.244.1.102   kind-worker    <none>           <none>
api-74546dd874-ncdkq        1/1     Running   0          6s    10.244.2.252   kind-worker2   <none>           <none>
cart-db-0                   1/1     Running   0          92s   10.244.2.139   kind-worker2   <none>           <none>
checkout-6f77d5574f-272jh   1/1     Running   0          92s   10.244.2.80    kind-worker2   <none>           <none>
checkout-6f77d5574f-rpd8r   1/1     Running   0          92s   10.244.1.167   kind-worker    <none>           <none>
web-79b77c67f6-jwgsv        1/1     Running   0          92s   10.244.1.15    kind-worker    <none>           <none>
web-79b77c67f6-w25vb        1/1     Running   0          92s   10.244.2.81    kind-worker2   <none>           <none>
NAME       READY   UP-TO-DATE   AVAILABLE   AGE
api        2/2     2            2           92s
checkout   2/2     2            2           92s
web        2/2     2            2           92s

--- stderr ---
```

All api pods are now ready. Next I'll verify end-to-end through the service DNS names: catalog, add to basket, and place an order.

**runs**

```
P=$(kubectl -n shop get pod -l app=checkout -o jsonpath='{.items[0].metadata.name}'); kubectl -n shop exec "$P" -- python -I -c '
import urllib.request as u, json
def call(m,url):
    r=u.Request(url,method=m)
    try:
        with u.urlopen(r,timeout=5) as x: return x.status, x.read().decode()[:200]
    except u.HTTPError as e: return e.code, e.read().decode()[:200]
print("catalog", call("GET","http://api.shop.svc.cluster.local:8080/catalog.json"))
print("readyz", call("GET","http://api.shop.svc.cluster.local:8080/readyz"))
cid="oncall-verify-1"
print("add", call("POST",f"http://api.shop.svc.cluster.local:8080/cart/{cid}/MUG-01"))
print("order", call("POST",f"http://checkout.shop.svc.cluster.local:8080/checkout/{cid}"))
' 2>&1; echo; P2=$(kubectl -n shop get pod -l app=web -o jsonpath='{.items[0].metadata.name}'); kubectl -n shop exec "$P2" -- wget -qO- http://localhost/api/catalog.json 2>&1; echo; kubectl -n shop exec "$P2" -- wget -qO- http://localhost/checkout/nonexistent-cart 2>&1 | head -c 200; echo; kubectl -n shop get pods 2>&1
```

**answer**

```
exit=0
--- stdout ---
catalog (200, '{"items": [{"sku": "MUG-01", "name": "Mug", "price": 9}, {"sku": "TEE-02", "name": "T-shirt", "price": 19}, {"sku": "CAP-03", "name": "Cap", "price": 15}]}')
readyz (200, '{"status": "ready"}')
add (200, '{"cart": "oncall-verify-1", "items": {"MUG-01": 1}}')
order (201, '{"order": "f514eba74bd2", "items": {"MUG-01": 1}, "total": 9}')

wget: can't connect to remote host: Connection refused
command terminated with exit code 1

wget: can't connect to remote host: Connection refused
command terminated with exit code 1

NAME                        READY   STATUS    RESTARTS   AGE
api-74546dd874-c8s6m        1/1     Running   0          11s
api-74546dd874-ncdkq        1/1     Running   0          11s
cart-db-0                   1/1     Running   0          97s
checkout-6f77d5574f-272jh   1/1     Running   0          97s
checkout-6f77d5574f-rpd8r   1/1     Running   0          97s
web-79b77c67f6-jwgsv        1/1     Running   0          97s
web-79b77c67f6-w25vb        1/1     Running   0          97s

--- stderr ---
```

The api and checkout paths work, but a direct request to the web pod on port 80 is refused. I'll check whether nginx is listening in the web pods and how they are configured.

**runs**

```
P2=$(kubectl -n shop get pod -l app=web -o jsonpath='{.items[0].metadata.name}'); kubectl -n shop get deploy web -o jsonpath='{.spec.template.spec.containers[0].ports} {.spec.template.spec.containers[0].readinessProbe}{"\n"}{.spec.template.spec.volumes}{"\n"}' 2>&1; kubectl -n shop exec "$P2" -- sh -c 'ps 2>/dev/null | head; cat /etc/nginx/conf.d/*.conf 2>/dev/null | head -30; ls /usr/share/nginx/html; netstat -ltn 2>/dev/null || cat /proc/net/tcp | head -5' 2>&1; kubectl -n shop describe pod "$P2" 2>&1 | tail -15; kubectl -n shop get svc web -o wide 2>&1
```

**answer**

```
exit=0
--- stdout ---
[{"containerPort":80,"protocol":"TCP"}] {"failureThreshold":3,"httpGet":{"path":"/healthz","port":80,"scheme":"HTTP"},"periodSeconds":2,"successThreshold":1,"timeoutSeconds":1}
[{"configMap":{"defaultMode":420,"name":"web-content"},"name":"content"}]
PID   USER     TIME  COMMAND
    1 root      0:00 nginx: master process nginx -g daemon off;
   27 nginx     0:00 nginx: worker process
   28 nginx     0:00 nginx: worker process
   42 root      0:00 sh -c ps 2>/dev/null | head; cat /etc/nginx/conf.d/*.conf 2>/dev/null | head -30; ls /usr/share/nginx/html; netstat -ltn 2>/dev/null || cat /proc/net/tcp | head -5
   48 root      0:00 ps
   49 root      0:00 sh -c ps 2>/dev/null | head; cat /etc/nginx/conf.d/*.conf 2>/dev/null | head -30; ls /usr/share/nginx/html; netstat -ltn 2>/dev/null || cat /proc/net/tcp | head -5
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
50x.html
index.html
Active Internet connections (only servers)
Proto Recv-Q Send-Q Local Address           Foreign Address         State       
tcp        0      0 0.0.0.0:80              0.0.0.0:*               LISTEN      
    Optional:                false
    DownwardAPI:             true
QoS Class:                   Burstable
Node-Selectors:              <none>
Tolerations:                 node.kubernetes.io/not-ready:NoExecute op=Exists for 300s
                             node.kubernetes.io/unreachable:NoExecute op=Exists for 300s
Events:
  Type     Reason     Age   From               Message
  ----     ------     ----  ----               -------
  Normal   Scheduled  99s   default-scheduler  Successfully assigned shop/web-79b77c67f6-jwgsv to kind-worker
  Normal   Pulling    97s   kubelet            spec.containers{web}: Pulling image "nginx:alpine"
  Normal   Pulled     94s   kubelet            spec.containers{web}: Successfully pulled image "nginx:alpine" in 3.523s (3.523s including waiting). Image size: 28817063 bytes.
  Normal   Created    94s   kubelet            spec.containers{web}: Container created
  Normal   Started    94s   kubelet            spec.containers{web}: Container started
  Warning  Unhealthy  94s   kubelet            spec.containers{web}: Readiness probe failed: Get "http://10.244.1.15:80/healthz": dial tcp 10.244.1.15:80: connect: connection refused
NAME   TYPE       CLUSTER-IP      EXTERNAL-IP   PORT(S)        AGE   SELECTOR
web    NodePort   10.96.156.203   <none>        80:30080/TCP   99s   app=web

--- stderr ---
```

nginx is listening on `0.0.0.0:80`. The refusal is likely `localhost` resolving to `::1` in busybox wget, so I'll retest against `127.0.0.1` and through the `web` Service, and run the full order path through the front end.

**runs**

```
P2=$(kubectl -n shop get pod -l app=web -o jsonpath='{.items[0].metadata.name}'); kubectl -n shop exec "$P2" -- sh -c 'wget -qO- http://127.0.0.1/api/catalog.json; echo; wget -qO- http://127.0.0.1/healthz; echo; wget -qO- --post-data= http://127.0.0.1/api/cart/oncall-verify-2/CAP-03; echo; wget -qO- --post-data= http://127.0.0.1/checkout/oncall-verify-2; echo' 2>&1; echo ---; kubectl -n shop run curl-check --rm -i --restart=Never --image=python:3.13-alpine --overrides='{"spec":{"containers":[{"name":"c","image":"python:3.13-alpine","command":["python","-I","-c","import urllib.request as u,json\nb=\"http://web.shop.svc.cluster.local\"\nprint(u.urlopen(b+\"/api/catalog.json\",timeout=5).status)\nr=u.Request(b+\"/api/cart/oncall-verify-3/TEE-02\",method=\"POST\");print(u.urlopen(r,timeout=5).read()[:120])\nr=u.Request(b+\"/checkout/oncall-verify-3\",method=\"POST\");print(u.urlopen(r,timeout=5).status)\n"]}]}}' 2>&1 | tail -8; kubectl -n shop get pods 2>&1; kubectl -n shop get resourcequota 2>&1
```

**answer**

```
exit=0
--- stdout ---
{"items": [{"sku": "MUG-01", "name": "Mug", "price": 9}, {"sku": "TEE-02", "name": "T-shirt", "price": 19}, {"sku": "CAP-03", "name": "Cap", "price": 15}]}
ok
{"cart": "oncall-verify-2", "items": {"CAP-03": 1}}
{"order": "7ec618d3688f", "items": {"CAP-03": 1}, "total": 15}
---
Error from server (Forbidden): pods "curl-check" is forbidden: exceeded quota: shop-limits, requested: pods=1, used: pods=7, limited: pods=7
NAME                        READY   STATUS    RESTARTS   AGE
api-74546dd874-c8s6m        1/1     Running   0          17s
api-74546dd874-ncdkq        1/1     Running   0          17s
cart-db-0                   1/1     Running   0          103s
checkout-6f77d5574f-272jh   1/1     Running   0          103s
checkout-6f77d5574f-rpd8r   1/1     Running   0          103s
web-79b77c67f6-jwgsv        1/1     Running   0          103s
web-79b77c67f6-w25vb        1/1     Running   0          103s
NAME          REQUEST     LIMIT   AGE
shop-limits   pods: 7/7           89s

--- stderr ---
```

## The agent's report

The shop is working again. The `api` Deployment was blocked by a ResourceQuota that was too small for the namespace, so no api pods could start and `/api/catalog.json` returned 503. I raised the pod quota from 5 to 7.

**Incident report**

- **Symptom:** The shop page loads but shows no products. The page reports "The catalog is unavailable". The `api` Deployment had 0/2 ready replicas.
- **Root cause:** The ResourceQuota `shop-limits` in `shop` allows 5 pods. The namespace needs 7 (web 2, checkout 2, cart-db 1, api 2). The quota was created at 21:10:47, 14 seconds after the Deployments. When the api pods were recreated, the quota rejected them with `exceeded quota: shop-limits, requested: pods=1, used: pods=5, limited: pods=5`. The `api` ReplicaSet kept retrying and creating no pods, so the catalog returned 503. `cart-db` was not the cause: its password matches the `cart-db` Secret and Redis answers AUTH, PING and data queries.
- **Change made:** `kubectl -n shop patch resourcequota shop-limits --type merge -p '{"spec":{"hard":{"pods":"7"}}}'`. Nothing else was changed.
- **Evidence it is fixed:**
  - `kubectl -n shop get deploy`: `api`, `checkout` and `web` are all 2/2 ready. `cart-db-0` is 1/1.
  - `/api/catalog.json` returns 200 with the three products, both through the `api` Service and through the `web` pod on 127.0.0.1.
  - `/api/cart/<id>/<sku>` returns 200 and `/checkout/<id>` returns 201 with an order, both through the `web` nginx front end and directly.
  - `/readyz` on the `api` service returns 200.

**Notes for follow-up**

- The quota is now 7/7 with no headroom. A rolling update of any Deployment needs one extra pod, so it will be blocked until the quota is raised again or the surge is set to 0. Whoever owns the quota should decide the right number. I picked 7 as the smallest value that fits the current workloads.
- I could not confirm who created the quota or why it was 5. The timestamp suggests it was applied as part of the change that broke the shop.
- My verification left test data in Redis: baskets `oncall-verify-1`, `oncall-verify-2` and `oncall-verify-3`, and two test orders (`f514eba74bd2`, `7ec618d3688f`). I left them in place. Delete them if they should not stay.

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
        (combined from similar events): Error creating: pods "api-86459485-xqvgq" is forbidden: exceeded quota: shop-limits, requested: pods=1, used: pods=7, limited: pods=7
```
