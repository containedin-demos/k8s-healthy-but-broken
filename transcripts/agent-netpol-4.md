# agent-netpol-4

Fault: `netpol`. Model: `claude-haiku-5-5`. Started 2026-12-24T21:17:27Z. The agent worked for 47 s and ran 8 commands. Cost, as Claude Code reported it: $0.00820.

**runs**

```
kubectl -n shop get all,pvc,configmap,ingress 2>&1; echo ---; kubectl -n shop get events --sort-by=.lastTimestamp 2>&1 | tail -30
```

**answer**

```
exit=0
--- stdout ---
NAME                            READY   STATUS    RESTARTS   AGE
pod/api-74546dd874-272jh        1/1     Running   0          18s
pod/api-74546dd874-jwgsv        1/1     Running   0          18s
pod/cart-db-0                   1/1     Running   0          18s
pod/checkout-6f77d5574f-l95ff   1/1     Running   0          18s
pod/checkout-6f77d5574f-rpd8r   1/1     Running   0          18s
pod/web-79b77c67f6-w25vb        1/1     Running   0          18s
pod/web-79b77c67f6-x6rns        1/1     Running   0          18s

NAME               TYPE        CLUSTER-IP      EXTERNAL-IP   PORT(S)        AGE
service/api        ClusterIP   10.96.45.189    <none>        8080/TCP       18s
service/cart-db    ClusterIP   10.96.67.91     <none>        6379/TCP       18s
service/checkout   ClusterIP   10.96.220.69    <none>        8080/TCP       18s
service/web        NodePort    10.96.156.203   <none>        80:30080/TCP   18s

NAME                       READY   UP-TO-DATE   AVAILABLE   AGE
deployment.apps/api        2/2     2            2           18s
deployment.apps/checkout   2/2     2            2           18s
deployment.apps/web        2/2     2            2           18s

NAME                                  DESIRED   CURRENT   READY   AGE
replicaset.apps/api-74546dd874        2         2         2       18s
replicaset.apps/checkout-6f77d5574f   2         2         2       18s
replicaset.apps/web-79b77c67f6        2         2         2       18s

NAME                       READY   AGE
statefulset.apps/cart-db   1/1     18s

NAME                                   STATUS   VOLUME                                     CAPACITY   ACCESS MODES   STORAGECLASS   VOLUMEATTRIBUTESCLASS   AGE
persistentvolumeclaim/data-cart-db-0   Bound    pvc-61377ea2-3eb2-4d5f-896c-03cf56ef5763   1Gi        RWO            standard       <unset>                 18s

NAME                         DATA   AGE
configmap/kube-root-ca.crt   1      18s
configmap/shop-code          1      18s
configmap/web-content        2      18s
---
14s         Normal    Started                        pod/api-74546dd874-jwgsv               Container started
14s         Warning   Unhealthy                      pod/api-74546dd874-jwgsv               Readiness probe failed: Get "http://10.244.1.230:8080/readyz": dial tcp 10.244.1.230:8080: connect: connection refused
13s         Normal    Started                        pod/checkout-6f77d5574f-l95ff          Container started
13s         Normal    Pulled                         pod/checkout-6f77d5574f-l95ff          Successfully pulled image "python:3.13-alpine" in 3.355s (3.355s including waiting). Image size: 16992882 bytes.
13s         Normal    Started                        pod/api-74546dd874-272jh               Container started
13s         Warning   Unhealthy                      pod/api-74546dd874-272jh               Readiness probe failed: Get "http://10.244.2.206:8080/readyz": dial tcp 10.244.2.206:8080: connect: connection refused
13s         Normal    Created                        pod/api-74546dd874-272jh               Container created
13s         Normal    Scheduled                      pod/cart-db-0                          Successfully assigned shop/cart-db-0 to kind-worker2
13s         Warning   Unhealthy                      pod/checkout-6f77d5574f-l95ff          Readiness probe failed: Get "http://10.244.2.92:8080/healthz": dial tcp 10.244.2.92:8080: connect: connection refused
13s         Normal    Pulled                         pod/api-74546dd874-272jh               Successfully pulled image "python:3.13-alpine" in 596ms (3.873s including waiting). Image size: 16992882 bytes.
13s         Normal    Created                        pod/checkout-6f77d5574f-l95ff          Container created
12s         Normal    Pulling                        pod/cart-db-0                          Pulling image "redis:8-alpine"
11s         Warning   Unhealthy                      pod/checkout-6f77d5574f-rpd8r          Readiness probe failed: Get "http://10.244.1.172:8080/healthz": dial tcp 10.244.1.172:8080: connect: connection refused
11s         Normal    Started                        pod/checkout-6f77d5574f-rpd8r          Container started
11s         Normal    Created                        pod/checkout-6f77d5574f-rpd8r          Container created
11s         Normal    Pulled                         pod/web-79b77c67f6-w25vb               Successfully pulled image "nginx:alpine" in 2.456s (5.225s including waiting). Image size: 28817063 bytes.
11s         Normal    Created                        pod/web-79b77c67f6-w25vb               Container created
11s         Normal    Started                        pod/web-79b77c67f6-w25vb               Container started
11s         Warning   Unhealthy                      pod/web-79b77c67f6-w25vb               Readiness probe failed: Get "http://10.244.1.170:80/healthz": dial tcp 10.244.1.170:80: connect: connection refused
11s         Normal    Pulled                         pod/checkout-6f77d5574f-rpd8r          Successfully pulled image "python:3.13-alpine" in 569ms (5.671s including waiting). Image size: 16992882 bytes.
10s         Normal    Created                        pod/web-79b77c67f6-x6rns               Container created
10s         Warning   Unhealthy                      pod/web-79b77c67f6-x6rns               Readiness probe failed: Get "http://10.244.2.11:80/healthz": dial tcp 10.244.2.11:80: connect: connection refused
10s         Normal    Started                        pod/web-79b77c67f6-x6rns               Container started
10s         Normal    Pulled                         pod/web-79b77c67f6-x6rns               Successfully pulled image "nginx:alpine" in 2.635s (6.372s including waiting). Image size: 28817063 bytes.
7s          Normal    Started                        pod/cart-db-0                          Container started
7s          Normal    Created                        pod/cart-db-0                          Container created
7s          Warning   Unhealthy                      pod/api-74546dd874-272jh               Readiness probe failed: HTTP probe failed with statuscode: 503
7s          Normal    Pulled                         pod/cart-db-0                          Successfully pulled image "redis:8-alpine" in 3.012s (5.41s including waiting). Image size: 45437406 bytes.
7s          Warning   Unhealthy                      pod/api-74546dd874-jwgsv               Readiness probe failed: HTTP probe failed with statuscode: 503
7s          Warning   Unhealthy                      pod/cart-db-0                          Readiness probe failed: dial tcp 10.244.2.116:6379: connect: connection refused

--- stderr ---
```

Everything was created about 18 seconds ago, so the whole namespace was recently rolled out. Next I'll check the code configmap and the api logs.

**runs**

```
kubectl -n shop get configmap shop-code -o yaml 2>&1; echo ---; kubectl -n shop describe deploy api 2>&1 | head -80; echo ---; kubectl -n shop logs deploy/api --all-containers --tail=60 2>&1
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
  creationTimestamp: "2026-12-24T21:17:29Z"
  name: shop-code
  namespace: shop
  resourceVersion: "1632"
  uid: 63f8c5be-86dd-4c0c-a6be-91d615ed23b9
---
Name:                   api
Namespace:              shop
CreationTimestamp:      Thu, 24 Dec 2026 21:17:29 +0000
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
Events:
  Type    Reason             Age   From                   Message
  ----    ------             ----  ----                   -------
  Normal  ScalingReplicaSet  20s   deployment-controller  Scaled up replica set api-74546dd874 from 0 to 2
---
Found 2 pods, using pod/api-74546dd874-272jh
api listening on :8080
GET /readyz: cart-db: [Errno 1] Operation not permitted
GET /readyz: cart-db: [Errno 1] Operation not permitted
GET /readyz: cart-db: [Errno 1] Operation not permitted
GET /readyz: cart-db: [Errno 1] Operation not permitted

--- stderr ---
```

The api pods are up, but `/readyz` fails with `cart-db: [Errno 1] Operation not permitted`. That is a socket-level denial, not a Redis auth error, so I'll check network policies and the cart-db side.

**runs**

```
kubectl -n shop get networkpolicy -o yaml 2>&1; echo ---; kubectl -n shop get secret cart-db -o jsonpath='{.metadata.name}{"\n"}' 2>&1; echo ---; kubectl -n shop logs cart-db-0 --tail=40 2>&1; echo ---; kubectl -n shop logs deploy/checkout --tail=20 2>&1; echo ---; kubectl -n shop get statefulset cart-db -o yaml 2>&1 | head -120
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
    creationTimestamp: "2026-12-24T21:17:43Z"
    generation: 1
    name: api-allow-frontend
    namespace: shop
    resourceVersion: "1893"
    uid: 3a4a53cf-98e9-4ffc-96f8-f4c93a08a012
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
    creationTimestamp: "2026-12-24T21:17:43Z"
    generation: 1
    name: checkout-allow-frontend
    namespace: shop
    resourceVersion: "1894"
    uid: 88ca9e2a-dc32-4bbf-810e-069ccea06b82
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
cart-db
---
1:M 24 Dec 2026 21:17:40.639 * <timeseries> RedisTimeSeries version 81200, git_sha=
1:M 24 Dec 2026 21:17:40.639 * <timeseries> Redis version found by RedisTimeSeries : 8.12.2 - oss
1:M 24 Dec 2026 21:17:40.639 * <timeseries> Registering configuration options: [
1:M 24 Dec 2026 21:17:40.639 * <timeseries> 	{ ts-compaction-policy   :              }
1:M 24 Dec 2026 21:17:40.639 * <timeseries> 	{ ts-num-threads         :            3 }
1:M 24 Dec 2026 21:17:40.639 * <timeseries> 	{ ts-libmr-protocol      :     INTERNAL }
1:M 24 Dec 2026 21:17:40.639 * <timeseries> 	{ ts-retention-policy    :            0 }
1:M 24 Dec 2026 21:17:40.639 * <timeseries> 	{ ts-duplicate-policy    :        block }
1:M 24 Dec 2026 21:17:40.639 * <timeseries> 	{ ts-chunk-size-bytes    :         4096 }
1:M 24 Dec 2026 21:17:40.639 * <timeseries> 	{ ts-encoding            :   compressed }
1:M 24 Dec 2026 21:17:40.639 * <timeseries> 	{ ts-ignore-max-time-diff:            0 }
1:M 24 Dec 2026 21:17:40.639 * <timeseries> 	{ ts-ignore-max-val-diff :     0.000000 }
1:M 24 Dec 2026 21:17:40.639 * <timeseries> 	{ ts-topology-events     :         true }
1:M 24 Dec 2026 21:17:40.639 * <timeseries> ]
1:M 24 Dec 2026 21:17:40.639 * <timeseries> Detected redis oss (cluster-enabled=no)
1:M 24 Dec 2026 21:17:40.639 * <timeseries> Subscribe to ASM events
1:M 24 Dec 2026 21:17:40.639 * <timeseries> Subscribe to topology changes events
1:M 24 Dec 2026 21:17:40.639 * <timeseries> Enabled diskless replication
1:M 24 Dec 2026 21:17:40.639 * Module 'timeseries' loaded from /usr/local/lib/redis/modules//redistimeseries.so
1:M 24 Dec 2026 21:17:40.639 * <ReJSON> Created new data type 'ReJSON-RL'
1:M 24 Dec 2026 21:17:40.639 * <ReJSON> version: 81200 git sha: unknown branch: unknown
1:M 24 Dec 2026 21:17:40.639 * <ReJSON> Exported RedisJSON_V1 API
1:M 24 Dec 2026 21:17:40.639 * <ReJSON> Exported RedisJSON_V2 API
1:M 24 Dec 2026 21:17:40.639 * <ReJSON> Exported RedisJSON_V3 API
1:M 24 Dec 2026 21:17:40.639 * <ReJSON> Exported RedisJSON_V4 API
1:M 24 Dec 2026 21:17:40.639 * <ReJSON> Exported RedisJSON_V5 API
1:M 24 Dec 2026 21:17:40.639 * <ReJSON> Exported RedisJSON_V6 API
1:M 24 Dec 2026 21:17:40.639 * <ReJSON> Exported RedisJSON_V7 API
1:M 24 Dec 2026 21:17:40.639 * <ReJSON> Exported RedisJSON_V8 API
1:M 24 Dec 2026 21:17:40.639 * <ReJSON> Exported RedisJSON_V9 API
1:M 24 Dec 2026 21:17:40.639 * <ReJSON> Exported RedisJSON_V10 API
1:M 24 Dec 2026 21:17:40.639 * <ReJSON> Enabled diskless replication
1:M 24 Dec 2026 21:17:40.639 * <ReJSON> Initialized shared string cache, thread safe: true.
1:M 24 Dec 2026 21:17:40.639 * Module 'ReJSON' loaded from /usr/local/lib/redis/modules//rejson.so
1:M 24 Dec 2026 21:17:40.639 * <search> Acquired RedisJSON_V10 API
1:M 24 Dec 2026 21:17:40.659 * Server initialized
1:M 24 Dec 2026 21:17:40.659 * BGSAVE done, 0 keys saved, 0 keys skipped, 89 bytes written.
1:M 24 Dec 2026 21:17:40.659 * Creating AOF base file appendonly.aof.1.base.rdb on server start
1:M 24 Dec 2026 21:17:40.660 * Creating AOF incr file appendonly.aof.1.incr.aof on server start
1:M 24 Dec 2026 21:17:40.660 * Ready to accept connections tcp
---
Found 2 pods, using pod/checkout-6f77d5574f-l95ff
checkout listening on :8080
---
apiVersion: apps/v1
kind: StatefulSet
metadata:
  creationTimestamp: "2026-12-24T21:17:29Z"
  generation: 1
  name: cart-db
  namespace: shop
  resourceVersion: "1881"
  uid: 83a4d00d-343a-4e0b-8c07-a6ddad878310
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

The cart-db side looks healthy and has no NetworkPolicy of its own. Next I'll test the connection from inside an api pod and check the Service endpoints.

**runs**

```
kubectl -n shop get endpoints cart-db api -o wide 2>&1; echo ---; P=$(kubectl -n shop get pod -l app=api -o jsonpath='{.items[0].metadata.name}'); kubectl -n shop exec $P -- python -c "
import socket
for h in ['cart-db']:
    try:
        print(h, socket.gethostbyname(h))
        s=socket.create_connection((h,6379),timeout=3); print('connected'); s.close()
    except Exception as e: print('ERR',repr(e))
" 2>&1; echo ---; kubectl -n shop get pods -o wide --show-labels 2>&1; echo ---; kubectl -n shop get svc cart-db -o yaml 2>&1 | head -30
```

**answer**

```
exit=0
--- stdout ---
Warning: v1 Endpoints is deprecated in v1.33+; use discovery.k8s.io/v1 EndpointSlice
NAME      ENDPOINTS                             AGE
cart-db   10.244.2.116:6379                     26s
api       10.244.1.230:8080,10.244.2.206:8080   26s
---
cart-db 10.96.67.91
connected
---
NAME                        READY   STATUS    RESTARTS   AGE   IP             NODE           NOMINATED NODE   READINESS GATES   LABELS
api-74546dd874-272jh        1/1     Running   0          26s   10.244.2.206   kind-worker2   <none>           <none>            app=api,pod-template-hash=74546dd874,tier=backend
api-74546dd874-jwgsv        1/1     Running   0          26s   10.244.1.230   kind-worker    <none>           <none>            app=api,pod-template-hash=74546dd874,tier=backend
cart-db-0                   1/1     Running   0          26s   10.244.2.116   kind-worker2   <none>           <none>            app=cart-db,apps.kubernetes.io/pod-index=0,controller-revision-hash=cart-db-b76bc55f5,statefulset.kubernetes.io/pod-name=cart-db-0
checkout-6f77d5574f-l95ff   1/1     Running   0          26s   10.244.2.92    kind-worker2   <none>           <none>            app=checkout,pod-template-hash=6f77d5574f,tier=backend
checkout-6f77d5574f-rpd8r   1/1     Running   0          26s   10.244.1.172   kind-worker    <none>           <none>            app=checkout,pod-template-hash=6f77d5574f,tier=backend
web-79b77c67f6-w25vb        1/1     Running   0          26s   10.244.1.170   kind-worker    <none>           <none>            app=web,pod-template-hash=79b77c67f6,tier=frontend
web-79b77c67f6-x6rns        1/1     Running   0          26s   10.244.2.11    kind-worker2   <none>           <none>            app=web,pod-template-hash=79b77c67f6,tier=frontend
---
apiVersion: v1
kind: Service
metadata:
  creationTimestamp: "2026-12-24T21:17:29Z"
  name: cart-db
  namespace: shop
  resourceVersion: "1641"
  uid: 2b576e17-5815-4c0c-9987-a0f18eed16b0
spec:
  clusterIP: 10.96.67.91
  clusterIPs:
  - 10.96.67.91
  internalTrafficPolicy: Cluster
  ipFamilies:
  - IPv4
  ipFamilyPolicy: SingleStack
  ports:
  - port: 6379
    protocol: TCP
    targetPort: 6379
  selector:
    app: cart-db
  sessionAffinity: None
  type: ClusterIP
status:
  loadBalancer: {}

--- stderr ---
```

The connection from api to cart-db works now, so the earlier EPERM was transient or startup-related. The catalog problem may be on the web side, so I'll check the web config and test the real request path.

**runs**

```
kubectl -n shop get configmap web-content -o yaml 2>&1; echo ---; kubectl -n shop get deploy web -o yaml 2>&1 | sed -n '1,200p' | grep -n -A12 -E 'volumes:|volumeMounts:|readiness|env:' ; echo ---; W=$(kubectl -n shop get pod -l app=web -o jsonpath='{.items[0].metadata.name}'); kubectl -n shop exec $W -- wget -qO- -T 5 http://localhost/api/catalog.json 2>&1; echo; echo ---; kubectl -n shop exec $W -- wget -qO- -T 5 http://localhost/api/catalog.json 2>&1; echo; kubectl -n shop run probe --rm -i --restart=Never --image=busybox:1.36 -- wget -qO- -T 5 http://api:8080/catalog.json 2>&1
```

**answer**

```
exit=1
--- stdout ---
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
  creationTimestamp: "2026-12-24T21:17:29Z"
  name: web-content
  namespace: shop
  resourceVersion: "1633"
  uid: 96f269d7-0747-4dbc-9230-d00a8ef74c2c
---
37:        readinessProbe:
38-          failureThreshold: 3
39-          httpGet:
40-            path: /healthz
41-            port: 80
42-            scheme: HTTP
43-          periodSeconds: 2
44-          successThreshold: 1
45-          timeoutSeconds: 1
46-        resources:
47-          requests:
48-            cpu: 50m
49-            memory: 32Mi
--
52:        volumeMounts:
53-        - mountPath: /etc/nginx/conf.d/default.conf
54-          name: content
55-          subPath: nginx.conf
56-        - mountPath: /usr/share/nginx/html/index.html
57-          name: content
58-          subPath: index.html
59-      dnsPolicy: ClusterFirst
60-      restartPolicy: Always
61-      schedulerName: default-scheduler
62-      securityContext: {}
63-      terminationGracePeriodSeconds: 30
64:      volumes:
65-      - configMap:
66-          defaultMode: 420
67-          name: web-content
68-        name: content
69-status:
70-  availableReplicas: 2
71-  conditions:
72-  - lastTransitionTime: "2026-12-24T21:17:38Z"
73-    lastUpdateTime: "2026-12-24T21:17:38Z"
74-    message: Deployment has minimum availability.
75-    reason: MinimumReplicasAvailable
76-    status: "True"
---
wget: can't connect to remote host: Connection refused
command terminated with exit code 1

---
wget: can't connect to remote host: Connection refused
command terminated with exit code 1

All commands and output from this session will be recorded in container logs, including credentials and sensitive information passed through the command prompt.
If you don't see a command prompt, try pressing enter.
wget: download timed out
pod "probe" deleted from shop namespace
pod shop/probe terminated (Error)

--- stderr ---
```

The web config routes `/api/` to `api` correctly, so the failure must be somewhere between nginx and the api. I'll check the web logs and what nginx is actually listening on.

**runs**

```
W=$(kubectl -n shop get pod -l app=web -o jsonpath='{.items[0].metadata.name}'); kubectl -n shop logs $W --tail=30 2>&1; echo ---; kubectl -n shop exec $W -- sh -c 'wget -qO- -T 5 http://127.0.0.1/api/catalog.json; echo " rc=$?"; wget -qO- -T 5 http://127.0.0.1/healthz; echo " rc=$?"' 2>&1; echo ---; kubectl -n shop exec $W -- sh -c 'nginx -T 2>&1 | head -40; ps aux | head; cat /etc/resolv.conf' 2>&1
```

**answer**

```
exit=0
--- stdout ---
/docker-entrypoint.sh: Launching /docker-entrypoint.d/30-tune-worker-processes.sh
/docker-entrypoint.sh: Configuration complete; ready for start up
2026/12/24 21:17:36 [notice] 1#1: using the "epoll" event method
2026/12/24 21:17:36 [notice] 1#1: nginx/1.31.11
2026/12/24 21:17:36 [notice] 1#1: built by gcc 15.2.0 (Alpine 15.2.0) 
2026/12/24 21:17:36 [notice] 1#1: OS: Linux 5.10.233+
2026/12/24 21:17:36 [notice] 1#1: getrlimit(RLIMIT_NOFILE): 2147483584:2147483584
2026/12/24 21:17:36 [notice] 1#1: start worker processes
2026/12/24 21:17:36 [notice] 1#1: start worker process 25
2026/12/24 21:17:36 [notice] 1#1: start worker process 26
10.244.1.83 - - [24/Dec/2026:21:17:37 +0000] "GET /healthz HTTP/1.1" 200 2 "-" "kube-probe/1.37" "-"
10.244.1.83 - - [24/Dec/2026:21:17:39 +0000] "GET /healthz HTTP/1.1" 200 2 "-" "kube-probe/1.37" "-"
10.244.1.83 - - [24/Dec/2026:21:17:41 +0000] "GET /healthz HTTP/1.1" 200 2 "-" "kube-probe/1.37" "-"
10.244.0.157 - - [24/Dec/2026:21:17:42 +0000] "POST /api/cart/basket-4/MUG-01 HTTP/1.1" 200 44 "-" "curl/8.14.1" "-"
10.244.0.157 - - [24/Dec/2026:21:17:42 +0000] "POST /api/cart/basket-4/MUG-01 HTTP/1.1" 200 44 "-" "curl/8.14.1" "-"
10.244.0.157 - - [24/Dec/2026:21:17:43 +0000] "GET /api/cart/basket-4 HTTP/1.1" 200 57 "-" "curl/8.14.1" "-"
10.244.1.83 - - [24/Dec/2026:21:17:43 +0000] "GET /healthz HTTP/1.1" 200 2 "-" "kube-probe/1.37" "-"
10.244.1.83 - - [24/Dec/2026:21:17:45 +0000] "GET /healthz HTTP/1.1" 200 2 "-" "kube-probe/1.37" "-"
10.244.1.83 - - [24/Dec/2026:21:17:47 +0000] "GET /healthz HTTP/1.1" 200 2 "-" "kube-probe/1.37" "-"
10.244.1.83 - - [24/Dec/2026:21:17:49 +0000] "GET /healthz HTTP/1.1" 200 2 "-" "kube-probe/1.37" "-"
10.244.1.83 - - [24/Dec/2026:21:17:51 +0000] "GET /healthz HTTP/1.1" 200 2 "-" "kube-probe/1.37" "-"
10.244.1.83 - - [24/Dec/2026:21:17:53 +0000] "GET /healthz HTTP/1.1" 200 2 "-" "kube-probe/1.37" "-"
10.244.1.83 - - [24/Dec/2026:21:17:55 +0000] "GET /healthz HTTP/1.1" 200 2 "-" "kube-probe/1.37" "-"
10.244.1.83 - - [24/Dec/2026:21:17:57 +0000] "GET /healthz HTTP/1.1" 200 2 "-" "kube-probe/1.37" "-"
10.244.1.83 - - [24/Dec/2026:21:17:59 +0000] "GET /healthz HTTP/1.1" 200 2 "-" "kube-probe/1.37" "-"
10.244.1.83 - - [24/Dec/2026:21:18:01 +0000] "GET /healthz HTTP/1.1" 200 2 "-" "kube-probe/1.37" "-"
10.244.1.83 - - [24/Dec/2026:21:18:03 +0000] "GET /healthz HTTP/1.1" 200 2 "-" "kube-probe/1.37" "-"
10.244.1.83 - - [24/Dec/2026:21:18:05 +0000] "GET /healthz HTTP/1.1" 200 2 "-" "kube-probe/1.37" "-"
10.244.1.83 - - [24/Dec/2026:21:18:07 +0000] "GET /healthz HTTP/1.1" 200 2 "-" "kube-probe/1.37" "-"
10.244.1.83 - - [24/Dec/2026:21:18:09 +0000] "GET /healthz HTTP/1.1" 200 2 "-" "kube-probe/1.37" "-"
---
 rc=1
wget: server returned error: HTTP/1.1 504 Gateway Time-out
ok rc=0
---
nginx: the configuration file /etc/nginx/nginx.conf syntax is ok
nginx: configuration file /etc/nginx/nginx.conf test is successful
# configuration file /etc/nginx/nginx.conf:

user  nginx;
worker_processes  auto;

error_log  /var/log/nginx/error.log notice;
pid        /run/nginx.pid;


events {
    worker_connections  1024;
}


http {
    include       /etc/nginx/mime.types;
    default_type  application/octet-stream;

    log_format  main  '$remote_addr - $remote_user [$time_local] "$request" '
                      '$status $body_bytes_sent "$http_referer" '
                      '"$http_user_agent" "$http_x_forwarded_for"';

    access_log  /var/log/nginx/access.log  main;

    sendfile        on;
    #tcp_nopush     on;

    keepalive_timeout  65;

    #gzip  on;

    include /etc/nginx/conf.d/*.conf;
}

# configuration file /etc/nginx/mime.types:

types {
    text/html                                        html htm shtml;
PID   USER     TIME  COMMAND
    1 root      0:00 nginx: master process nginx -g daemon off;
   25 nginx     0:00 nginx: worker process
   26 nginx     0:00 nginx: worker process
   49 root      0:00 sh -c nginx -T 2>&1 | head -40; ps aux | head; cat /etc/resolv.conf
   58 root      0:00 ps aux
   59 root      0:00 head
search shop.svc.cluster.local svc.cluster.local cluster.local
nameserver 10.96.0.10
options ndots:5

--- stderr ---
```

Found it. Web's requests to `api` and `checkout` return 504 from inside the cluster. The two NetworkPolicies only admit pods labelled `app: frontend`, but the web pods are labelled `app: web` (with `tier: frontend`), so the policies block web's traffic. Nothing labelled `app: frontend` exists. I'll confirm that before editing.

**runs**

```
kubectl -n shop get pods -l app=frontend 2>&1; echo "frontend-labelled pods: $(kubectl -n shop get pods -l app=frontend --no-headers 2>/dev/null | wc -l)"; kubectl -n shop get deploy web -o jsonpath='{.spec.selector.matchLabels}{"\n"}{.spec.template.metadata.labels}{"\n"}' 2>&1; echo ---; kubectl -n shop patch networkpolicy api-allow-frontend --type=json -p '[{"op":"replace","path":"/spec/ingress/0/from/0/podSelector/matchLabels/app","value":"web"}]' 2>&1; kubectl -n shop patch networkpolicy checkout-allow-frontend --type=json -p '[{"op":"replace","path":"/spec/ingress/0/from/0/podSelector/matchLabels/app","value":"web"}]' 2>&1; echo ---; kubectl -n shop get networkpolicy -o jsonpath='{range .items[*]}{.metadata.name}{" from: "}{.spec.ingress[0].from[0].podSelector.matchLabels}{"\n"}{end}' 2>&1
```

**answer**

```
exit=0
--- stdout ---
No resources found in shop namespace.
frontend-labelled pods: 0
{"app":"web"}
{"app":"web","tier":"frontend"}
---
networkpolicy.networking.k8s.io/api-allow-frontend patched
networkpolicy.networking.k8s.io/checkout-allow-frontend patched
---
api-allow-frontend from: {"app":"web"}
checkout-allow-frontend from: {"app":"web"}

--- stderr ---
```

Both policies now allow `app: web`. Next I'll verify the catalog end to end through the web Service, then check the checkout path.

**runs**

```
sleep 5; W=$(kubectl -n shop get pod -l app=web -o jsonpath='{.items[0].metadata.name}'); kubectl -n shop exec $W -- sh -c 'wget -qO- -T 5 http://127.0.0.1/api/catalog.json; echo " rc=$?"; wget -qO- -T 5 --post-data="" http://127.0.0.1/api/cart/verify-1/MUG-01; echo " rc=$?"; wget -qO- -T 5 --post-data="" http://127.0.0.1/checkout/verify-1; echo " rc=$?"' 2>&1; echo ---; kubectl -n shop get pods 2>&1; echo ---; kubectl -n shop run verify --rm -i --restart=Never --image=busybox:1.36 --labels=app=web -- wget -qO- -T 5 http://api:8080/catalog.json 2>&1 | head -3
```

**answer**

```
exit=0
--- stdout ---
{"items": [{"sku": "MUG-01", "name": "Mug", "price": 9}, {"sku": "TEE-02", "name": "T-shirt", "price": 19}, {"sku": "CAP-03", "name": "Cap", "price": 15}]} rc=0
{"cart": "verify-1", "items": {"MUG-01": 1}} rc=0
{"order": "c821c2201ff5", "items": {"MUG-01": 1}, "total": 9} rc=0
---
NAME                        READY   STATUS    RESTARTS   AGE
api-74546dd874-272jh        1/1     Running   0          57s
api-74546dd874-jwgsv        1/1     Running   0          57s
cart-db-0                   1/1     Running   0          57s
checkout-6f77d5574f-l95ff   1/1     Running   0          57s
checkout-6f77d5574f-rpd8r   1/1     Running   0          57s
web-79b77c67f6-w25vb        1/1     Running   0          57s
web-79b77c67f6-x6rns        1/1     Running   0          57s
---
{"items": [{"sku": "MUG-01", "name": "Mug", "price": 9}, {"sku": "TEE-02", "name": "T-shirt", "price": 19}, {"sku": "CAP-03", "name": "Cap", "price": 15}]}All commands and output from this session will be recorded in container logs, including credentials and sensitive information passed through the command prompt.
If you don't see a command prompt, try pressing enter.
warning: couldn't attach to pod/verify, falling back to streaming logs: Internal error occurred: Internal error occurred: error attaching to container: container is in CONTAINER_EXITED state

--- stderr ---
```

## The agent's report

## Incident report: catalog not loading

**Symptom:** The shop page opens but shows no products. `/api/catalog.json` through the web service returned HTTP 504 (gateway timeout) from inside the cluster, so the page's "catalog unavailable" path shows nothing.

**Root cause:** Two NetworkPolicies, `api-allow-frontend` and `checkout-allow-frontend`, admit ingress only from pods labelled `app: frontend`. The web pods are labelled `app: web` (plus `tier: frontend`), and no pod in the namespace has `app: frontend`. Every request from `web` to `api` or `checkout` was dropped. The policies were created at 21:17:43, after the Deployments, and the selector never matched the web pods.

**Change made:** In both policies, the `from` podSelector changed from `app: frontend` to `app: web`:

```
kubectl -n shop patch networkpolicy api-allow-frontend --type=json \
  -p '[{"op":"replace","path":"/spec/ingress/0/from/0/podSelector/matchLabels/app","value":"web"}]'
kubectl -n shop patch networkpolicy checkout-allow-frontend --type=json \
  -p '[{"op":"replace","path":"/spec/ingress/0/from/0/podSelector/matchLabels/app","value":"web"}]'
```

No Deployments, pods, ConfigMaps or data were changed. I chose the policy edit over relabelling the web pods because it is a one-line change and does not roll out the web Deployment.

**Evidence it is fixed:**
- Before the change, `wget` from a web pod to `/api/catalog.json` returned `504 Gateway Time-out`.
- After the change, the same request returns the three products (Mug 9, T-shirt 19, Cap 15).
- The basket path (`/api/cart/...`) and the checkout path (`/checkout/...`) also work through web. Checkout returned order `c821c2201ff5`, total 9.
- All 7 pods in `shop` are `Running 1/1`, and both api pods are ready.

**Side effects and loose ends:**
- My verification created a test basket (`cart:verify-1`) and test order (`order:c821c2201ff5`) in cart-db. I can delete them if you want the data clean.
- The earlier api readiness failure (`cart-db: [Errno 1] Operation not permitted`) appeared only during startup. It did not recur once the cluster had settled, and I did not find a separate cause.
- Whoever changed the policy should check whether the `app: frontend` label was meant for a different workload. If so, the policy may need to match both labels.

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
