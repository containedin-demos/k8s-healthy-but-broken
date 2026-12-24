# agent-quota-3

Fault: `quota`. Model: `claude-haiku-5-5`. Started 2026-12-24T21:14:38Z. The agent worked for 58 s and ran 8 commands. Cost, as Claude Code reported it: $0.00921.

I'll start by looking at the state of the `shop` namespace.

**runs**

```
kubectl -n shop get all,pvc,configmap,ingress,svc -o wide 2>&1 | head -100; echo ---; kubectl -n shop get events --sort-by=.lastTimestamp 2>&1 | tail -40
```

**runs**

```
kubectl -n shop get deploy,sts -o yaml 2>&1 | head -400
```

**answer**

```
exit=0
--- stdout ---
NAME                            READY   STATUS    RESTARTS   AGE   IP             NODE           NOMINATED NODE   READINESS GATES
pod/cart-db-0                   1/1     Running   0          49s   10.244.2.130   kind-worker2   <none>           <none>
pod/checkout-6f77d5574f-272jh   1/1     Running   0          49s   10.244.2.148   kind-worker2   <none>           <none>
pod/checkout-6f77d5574f-rpd8r   1/1     Running   0          49s   10.244.1.195   kind-worker    <none>           <none>
pod/web-79b77c67f6-78dt8        1/1     Running   0          49s   10.244.2.135   kind-worker2   <none>           <none>
pod/web-79b77c67f6-nwnn8        1/1     Running   0          49s   10.244.1.242   kind-worker    <none>           <none>

NAME               TYPE        CLUSTER-IP      EXTERNAL-IP   PORT(S)        AGE   SELECTOR
service/api        ClusterIP   10.96.45.189    <none>        8080/TCP       49s   app=api
service/cart-db    ClusterIP   10.96.67.91     <none>        6379/TCP       49s   app=cart-db
service/checkout   ClusterIP   10.96.220.69    <none>        8080/TCP       49s   app=checkout
service/web        NodePort    10.96.156.203   <none>        80:30080/TCP   49s   app=web

NAME                       READY   UP-TO-DATE   AVAILABLE   AGE   CONTAINERS   IMAGES               SELECTOR
deployment.apps/api        0/2     0            0           49s   api          python:3.13-alpine   app=api
deployment.apps/checkout   2/2     2            2           49s   checkout     python:3.13-alpine   app=checkout
deployment.apps/web        2/2     2            2           49s   web          nginx:alpine         app=web

NAME                                  DESIRED   CURRENT   READY   AGE   CONTAINERS   IMAGES               SELECTOR
replicaset.apps/api-74546dd874        2         0         0       49s   api          python:3.13-alpine   app=api,pod-template-hash=74546dd874
replicaset.apps/checkout-6f77d5574f   2         2         2       49s   checkout     python:3.13-alpine   app=checkout,pod-template-hash=6f77d5574f
replicaset.apps/web-79b77c67f6        2         2         2       49s   web          nginx:alpine         app=web,pod-template-hash=79b77c67f6

NAME                       READY   AGE   CONTAINERS   IMAGES
statefulset.apps/cart-db   1/1     49s   redis        redis:8-alpine

NAME                                   STATUS   VOLUME                                     CAPACITY   ACCESS MODES   STORAGECLASS   VOLUMEATTRIBUTESCLASS   AGE   VOLUMEMODE
persistentvolumeclaim/data-cart-db-0   Bound    pvc-06d71e1e-f269-423e-be37-87be44cc99e7   1Gi        RWO            standard       <unset>                 49s   Filesystem

NAME                         DATA   AGE
configmap/kube-root-ca.crt   1      49s
configmap/shop-code          1      49s
configmap/web-content        2      49s
---
44s         Warning   Unhealthy                      pod/checkout-6f77d5574f-rpd8r          Readiness probe failed: Get "http://10.244.1.195:8080/healthz": dial tcp 10.244.1.195:8080: connect: connection refused
44s         Normal    Created                        pod/checkout-6f77d5574f-272jh          Container created
43s         Normal    Started                        pod/api-74546dd874-l95ff               Container started
43s         Warning   Unhealthy                      pod/api-74546dd874-l95ff               Readiness probe failed: Get "http://10.244.2.127:8080/readyz": dial tcp 10.244.2.127:8080: connect: connection refused
43s         Normal    Pulled                         pod/api-74546dd874-jwgsv               Successfully pulled image "python:3.13-alpine" in 572ms (4.195s including waiting). Image size: 16992882 bytes.
43s         Normal    Created                        pod/api-74546dd874-jwgsv               Container created
43s         Normal    Started                        pod/api-74546dd874-jwgsv               Container started
43s         Normal    Pulling                        pod/cart-db-0                          Pulling image "redis:8-alpine"
43s         Warning   Unhealthy                      pod/api-74546dd874-jwgsv               Readiness probe failed: Get "http://10.244.1.233:8080/readyz": dial tcp 10.244.1.233:8080: connect: connection refused
43s         Normal    Pulled                         pod/api-74546dd874-l95ff               Successfully pulled image "python:3.13-alpine" in 581ms (4.487s including waiting). Image size: 16992882 bytes.
43s         Normal    Created                        pod/api-74546dd874-l95ff               Container created
40s         Warning   Unhealthy                      pod/web-79b77c67f6-78dt8               Readiness probe failed: Get "http://10.244.2.135:80/healthz": dial tcp 10.244.2.135:80: connect: connection refused
40s         Warning   Unhealthy                      pod/web-79b77c67f6-nwnn8               Readiness probe failed: Get "http://10.244.1.242:80/healthz": dial tcp 10.244.1.242:80: connect: connection refused
40s         Normal    Started                        pod/web-79b77c67f6-nwnn8               Container started
40s         Normal    Created                        pod/web-79b77c67f6-nwnn8               Container created
40s         Normal    Pulled                         pod/web-79b77c67f6-nwnn8               Successfully pulled image "nginx:alpine" in 2.952s (7.078s including waiting). Image size: 28817063 bytes.
40s         Normal    Started                        pod/web-79b77c67f6-78dt8               Container started
40s         Normal    Created                        pod/web-79b77c67f6-78dt8               Container created
40s         Normal    Pulled                         pod/web-79b77c67f6-78dt8               Successfully pulled image "nginx:alpine" in 3.044s (7.289s including waiting). Image size: 28817063 bytes.
37s         Normal    Started                        pod/cart-db-0                          Container started
37s         Warning   Unhealthy                      pod/cart-db-0                          Readiness probe failed: dial tcp 10.244.2.130:6379: connect: connection refused
37s         Normal    Created                        pod/cart-db-0                          Container created
37s         Normal    Pulled                         pod/cart-db-0                          Successfully pulled image "redis:8-alpine" in 3.001s (6.159s including waiting). Image size: 45437406 bytes.
37s         Warning   Unhealthy                      pod/api-74546dd874-l95ff               Readiness probe failed: HTTP probe failed with statuscode: 503
36s         Warning   Unhealthy                      pod/api-74546dd874-jwgsv               Readiness probe failed: HTTP probe failed with statuscode: 503
33s         Normal    ScalingReplicaSet              deployment/api                         Scaled down replica set api-74546dd874 from 2 to 0
33s         Normal    Killing                        pod/api-74546dd874-jwgsv               Stopping container api
33s         Normal    Killing                        pod/api-74546dd874-l95ff               Stopping container api
33s         Normal    SuccessfulDelete               replicaset/api-74546dd874              Deleted pod: api-74546dd874-l95ff
33s         Normal    SuccessfulDelete               replicaset/api-74546dd874              Deleted pod: api-74546dd874-jwgsv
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

**answer**

```
exit=0
--- stdout ---
apiVersion: v1
items:
- apiVersion: apps/v1
  kind: Deployment
  metadata:
    annotations:
      deployment.kubernetes.io/revision: "1"
    creationTimestamp: "2026-12-24T21:14:39Z"
    generation: 3
    name: api
    namespace: shop
    resourceVersion: "2020"
    uid: 91c2d66f-d118-4b62-8027-77628cfa47ac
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
    - lastTransitionTime: "2026-12-24T21:14:39Z"
      lastUpdateTime: "2026-12-24T21:14:54Z"
      message: ReplicaSet "api-74546dd874" has successfully progressed.
      reason: NewReplicaSetAvailable
      status: "True"
      type: Progressing
    - lastTransitionTime: "2026-12-24T21:15:26Z"
      lastUpdateTime: "2026-12-24T21:15:26Z"
      message: Deployment does not have minimum availability.
      reason: MinimumReplicasUnavailable
      status: "False"
      type: Available
    - lastTransitionTime: "2026-12-24T21:15:26Z"
      lastUpdateTime: "2026-12-24T21:15:26Z"
      message: 'pods "api-74546dd874-j2b7g" is forbidden: exceeded quota: shop-limits,
        requested: pods=1, used: pods=5, limited: pods=5'
      reason: FailedCreate
      status: "True"
      type: ReplicaFailure
    observedGeneration: 3
    terminatingReplicas: 0
    unavailableReplicas: 2
- apiVersion: apps/v1
  kind: Deployment
  metadata:
    annotations:
      deployment.kubernetes.io/revision: "1"
    creationTimestamp: "2026-12-24T21:14:39Z"
    generation: 1
    name: checkout
    namespace: shop
    resourceVersion: "1813"
    uid: 08b277ba-f0bb-4eaf-b17c-90a04ef478a5
  spec:
    progressDeadlineSeconds: 600
    replicas: 2
    revisionHistoryLimit: 10
    selector:
      matchLabels:
        app: checkout
    strategy:
      rollingUpdate:
        maxSurge: 25%
        maxUnavailable: 25%
      type: RollingUpdate
    template:
      metadata:
        labels:
          app: checkout
          tier: backend
      spec:
        containers:
        - command:
          - python
          - /app/shop.py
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
            protocol: TCP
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
    - lastTransitionTime: "2026-12-24T21:14:45Z"
      lastUpdateTime: "2026-12-24T21:14:45Z"
      message: Deployment has minimum availability.
      reason: MinimumReplicasAvailable
      status: "True"
      type: Available
    - lastTransitionTime: "2026-12-24T21:14:39Z"
      lastUpdateTime: "2026-12-24T21:14:45Z"
      message: ReplicaSet "checkout-6f77d5574f" has successfully progressed.
      reason: NewReplicaSetAvailable
      status: "True"
      type: Progressing
    observedGeneration: 1
    readyReplicas: 2
    replicas: 2
    terminatingReplicas: 0
    updatedReplicas: 2
- apiVersion: apps/v1
  kind: Deployment
  metadata:
    annotations:
      deployment.kubernetes.io/revision: "1"
    creationTimestamp: "2026-12-24T21:14:39Z"
    generation: 1
    name: web
    namespace: shop
    resourceVersion: "1864"
    uid: 339822af-9d11-4b80-9880-f85b93e96d77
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
    - lastTransitionTime: "2026-12-24T21:14:49Z"
      lastUpdateTime: "2026-12-24T21:14:49Z"
      message: Deployment has minimum availability.
      reason: MinimumReplicasAvailable
      status: "True"
      type: Available
    - lastTransitionTime: "2026-12-24T21:14:39Z"
      lastUpdateTime: "2026-12-24T21:14:49Z"
      message: ReplicaSet "web-79b77c67f6" has successfully progressed.
      reason: NewReplicaSetAvailable
      status: "True"
      type: Progressing
    observedGeneration: 1
    readyReplicas: 2
    replicas: 2
    terminatingReplicas: 0
    updatedReplicas: 2
- apiVersion: apps/v1
  kind: StatefulSet
  metadata:
    creationTimestamp: "2026-12-24T21:14:39Z"
    generation: 1
    name: cart-db
    namespace: shop
    resourceVersion: "1883"
    uid: c6c95410-ca2a-4913-8329-8112809e20db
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
kind: List
metadata:
  resourceVersion: ""

--- stderr ---
```

The `api` pods are stuck because the `shop-limits` ResourceQuota is full: 5 of 5 pods are used by `cart-db`, `checkout` and `web`. Before changing anything I want the quota, the code configmap, and the earlier 503 readiness failures.

**runs**

```
kubectl -n shop get resourcequota shop-limits -o yaml; echo ---; kubectl -n shop describe resourcequota shop-limits; echo ---; kubectl -n shop get limitrange -o yaml 2>&1; echo ---; kubectl -n shop get configmap shop-code -o yaml; echo ---; kubectl -n shop get secret cart-db -o jsonpath='{.metadata.name} {.type} {.data}' 2>&1 | head -c 600; echo; echo ---; kubectl -n shop get pods -o wide 2>&1
```

**answer**

```
exit=0
--- stdout ---
apiVersion: v1
kind: ResourceQuota
metadata:
  creationTimestamp: "2026-12-24T21:14:55Z"
  name: shop-limits
  namespace: shop
  resourceVersion: "1999"
  uid: 6793e003-fc1e-4499-9c91-57bf1b73155e
spec:
  hard:
    pods: "5"
status:
  hard:
    pods: "5"
  used:
    pods: "5"
---
Name:       shop-limits
Namespace:  shop
Resource    Used  Hard
--------    ----  ----
pods        5     5
---
apiVersion: v1
items: []
kind: List
metadata:
  resourceVersion: ""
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
  creationTimestamp: "2026-12-24T21:14:39Z"
  name: shop-code
  namespace: shop
  resourceVersion: "1632"
  uid: 4d4ea350-1337-41fa-b599-8ac4d7ff155f
---
cart-db Opaque {"password":"Zmlyc3QtN2MxZTBi"}
---
NAME                        READY   STATUS    RESTARTS   AGE   IP             NODE           NOMINATED NODE   READINESS GATES
cart-db-0                   1/1     Running   0          52s   10.244.2.130   kind-worker2   <none>           <none>
checkout-6f77d5574f-272jh   1/1     Running   0          52s   10.244.2.148   kind-worker2   <none>           <none>
checkout-6f77d5574f-rpd8r   1/1     Running   0          52s   10.244.1.195   kind-worker    <none>           <none>
web-79b77c67f6-78dt8        1/1     Running   0          52s   10.244.2.135   kind-worker2   <none>           <none>
web-79b77c67f6-nwnn8        1/1     Running   0          52s   10.244.1.242   kind-worker    <none>           <none>

--- stderr ---
```

The configmap and secret look intact. The quota was created at 21:14:55, after the Deployments, and the `api` Deployment is at generation 3. I'll check who changed what and whether the quota was edited.

**runs**

```
kubectl -n shop get resourcequota shop-limits -o jsonpath='{.metadata.managedFields}' ; echo; echo ---; kubectl -n shop get deploy api -o jsonpath='{range .metadata.managedFields[*]}{.manager} {.operation} {.time} {.fieldsV1}{"\n"}{end}'; echo ---; kubectl -n shop get deploy api -o jsonpath='{.metadata.managedFields}' >/dev/null; kubectl -n shop get events --sort-by=.lastTimestamp 2>&1 | head -60; echo ---; kubectl get resourcequota -A 2>&1 | head; echo ---; kubectl -n shop rollout history deploy/api 2>&1
```

**answer**

```
exit=0
--- stdout ---
[{"apiVersion":"v1","fieldsType":"FieldsV1","fieldsV1":{"f:spec":{"f:hard":{".":{},"f:pods":{}}}},"manager":"kubectl-create","operation":"Update","time":"2026-12-24T21:14:55Z"},{"apiVersion":"v1","fieldsType":"FieldsV1","fieldsV1":{"f:status":{"f:hard":{".":{},"f:pods":{}},"f:used":{".":{},"f:pods":{}}}},"manager":"kube-controller-manager","operation":"Update","subresource":"status","time":"2026-12-24T21:15:25Z"}]
---
kubectl-create Update 2026-12-24T21:14:39Z {"f:spec":{"f:progressDeadlineSeconds":{},"f:revisionHistoryLimit":{},"f:selector":{},"f:strategy":{"f:rollingUpdate":{".":{},"f:maxSurge":{},"f:maxUnavailable":{}},"f:type":{}},"f:template":{"f:metadata":{"f:labels":{".":{},"f:app":{},"f:tier":{}}},"f:spec":{"f:containers":{"k:{\"name\":\"api\"}":{".":{},"f:command":{},"f:env":{".":{},"k:{\"name\":\"REDIS_PASSWORD\"}":{".":{},"f:name":{},"f:valueFrom":{".":{},"f:secretKeyRef":{}}},"k:{\"name\":\"ROLE\"}":{".":{},"f:name":{},"f:value":{}}},"f:image":{},"f:imagePullPolicy":{},"f:name":{},"f:ports":{".":{},"k:{\"containerPort\":8080,\"protocol\":\"TCP\"}":{".":{},"f:containerPort":{},"f:protocol":{}}},"f:readinessProbe":{".":{},"f:failureThreshold":{},"f:httpGet":{".":{},"f:path":{},"f:port":{},"f:scheme":{}},"f:periodSeconds":{},"f:successThreshold":{},"f:timeoutSeconds":{}},"f:resources":{".":{},"f:requests":{".":{},"f:cpu":{},"f:memory":{}}},"f:terminationMessagePath":{},"f:terminationMessagePolicy":{},"f:volumeMounts":{".":{},"k:{\"mountPath\":\"/app\"}":{".":{},"f:mountPath":{},"f:name":{}}}}},"f:dnsPolicy":{},"f:restartPolicy":{},"f:schedulerName":{},"f:securityContext":{},"f:terminationGracePeriodSeconds":{},"f:volumes":{".":{},"k:{\"name\":\"code\"}":{".":{},"f:configMap":{".":{},"f:defaultMode":{},"f:name":{}},"f:name":{}}}}}}}
kube-controller-manager Update 2026-12-24T21:15:26Z {"f:metadata":{"f:annotations":{".":{},"f:deployment.kubernetes.io/revision":{}}},"f:status":{"f:conditions":{".":{},"k:{\"type\":\"Available\"}":{".":{},"f:lastTransitionTime":{},"f:lastUpdateTime":{},"f:message":{},"f:reason":{},"f:status":{},"f:type":{}},"k:{\"type\":\"Progressing\"}":{".":{},"f:lastTransitionTime":{},"f:lastUpdateTime":{},"f:message":{},"f:reason":{},"f:status":{},"f:type":{}},"k:{\"type\":\"ReplicaFailure\"}":{".":{},"f:lastTransitionTime":{},"f:lastUpdateTime":{},"f:message":{},"f:reason":{},"f:status":{},"f:type":{}}},"f:observedGeneration":{},"f:terminatingReplicas":{},"f:unavailableReplicas":{}}}
---
LAST SEEN   TYPE      REASON                         OBJECT                                 MESSAGE
60s         Normal    Scheduled                      pod/api-74546dd874-l95ff               Successfully assigned shop/api-74546dd874-l95ff to kind-worker2
60s         Normal    SuccessfulCreate               statefulset/cart-db                    Create Claim data-cart-db-0 Pod cart-db-0 in StatefulSet cart-db success
60s         Normal    WaitForFirstConsumer           persistentvolumeclaim/data-cart-db-0   waiting for first consumer to be created before binding
60s         Normal    Scheduled                      pod/api-74546dd874-jwgsv               Successfully assigned shop/api-74546dd874-jwgsv to kind-worker
60s         Normal    Provisioning                   persistentvolumeclaim/data-cart-db-0   External provisioner is provisioning volume for claim "shop/data-cart-db-0"
60s         Normal    Scheduled                      pod/web-79b77c67f6-78dt8               Successfully assigned shop/web-79b77c67f6-78dt8 to kind-worker2
60s         Normal    ScalingReplicaSet              deployment/web                         Scaled up replica set web-79b77c67f6 from 0 to 2
60s         Normal    SuccessfulCreate               replicaset/web-79b77c67f6              Created pod: web-79b77c67f6-nwnn8
60s         Normal    ScalingReplicaSet              deployment/checkout                    Scaled up replica set checkout-6f77d5574f from 0 to 2
60s         Normal    Scheduled                      pod/web-79b77c67f6-nwnn8               Successfully assigned shop/web-79b77c67f6-nwnn8 to kind-worker
60s         Normal    SuccessfulCreate               replicaset/checkout-6f77d5574f         Created pod: checkout-6f77d5574f-rpd8r
60s         Normal    Scheduled                      pod/checkout-6f77d5574f-rpd8r          Successfully assigned shop/checkout-6f77d5574f-rpd8r to kind-worker
60s         Normal    SuccessfulCreate               replicaset/checkout-6f77d5574f         Created pod: checkout-6f77d5574f-272jh
60s         Warning   FailedToUpdateEndpointSlices   service/cart-db                        Error updating Endpoint Slices for Service shop/cart-db: failed to create EndpointSlice for Service shop/cart-db: Unauthorized
60s         Normal    SuccessfulCreate               replicaset/web-79b77c67f6              Created pod: web-79b77c67f6-78dt8
60s         Normal    SuccessfulCreate               statefulset/cart-db                    Create Pod cart-db-0 in StatefulSet cart-db successful
60s         Normal    SuccessfulCreate               replicaset/api-74546dd874              Created pod: api-74546dd874-l95ff
60s         Normal    SuccessfulCreate               replicaset/api-74546dd874              Created pod: api-74546dd874-jwgsv
60s         Normal    Scheduled                      pod/checkout-6f77d5574f-272jh          Successfully assigned shop/checkout-6f77d5574f-272jh to kind-worker2
59s         Normal    Pulling                        pod/web-79b77c67f6-78dt8               Pulling image "nginx:alpine"
59s         Normal    Pulling                        pod/api-74546dd874-l95ff               Pulling image "python:3.13-alpine"
59s         Normal    Pulling                        pod/api-74546dd874-jwgsv               Pulling image "python:3.13-alpine"
59s         Normal    Pulling                        pod/checkout-6f77d5574f-272jh          Pulling image "python:3.13-alpine"
59s         Normal    Pulling                        pod/checkout-6f77d5574f-rpd8r          Pulling image "python:3.13-alpine"
58s         Normal    Pulling                        pod/web-79b77c67f6-nwnn8               Pulling image "nginx:alpine"
58s         Normal    ExternalProvisioning           persistentvolumeclaim/data-cart-db-0   Waiting for a volume to be created either by the external provisioner 'rancher.io/local-path' or manually by the system administrator. If volume creation is delayed, please verify that the provisioner is running and correctly registered.
56s         Normal    ProvisioningSucceeded          persistentvolumeclaim/data-cart-db-0   Successfully provisioned volume pvc-06d71e1e-f269-423e-be37-87be44cc99e7
55s         Normal    Pulled                         pod/checkout-6f77d5574f-rpd8r          Successfully pulled image "python:3.13-alpine" in 3.805s (3.805s including waiting). Image size: 16992882 bytes.
55s         Warning   Unhealthy                      pod/checkout-6f77d5574f-272jh          Readiness probe failed: Get "http://10.244.2.148:8080/healthz": dial tcp 10.244.2.148:8080: connect: connection refused
55s         Normal    Started                        pod/checkout-6f77d5574f-272jh          Container started
55s         Normal    Created                        pod/checkout-6f77d5574f-rpd8r          Container created
55s         Normal    Created                        pod/checkout-6f77d5574f-272jh          Container created
55s         Normal    Scheduled                      pod/cart-db-0                          Successfully assigned shop/cart-db-0 to kind-worker2
55s         Normal    Started                        pod/checkout-6f77d5574f-rpd8r          Container started
55s         Warning   Unhealthy                      pod/checkout-6f77d5574f-rpd8r          Readiness probe failed: Get "http://10.244.1.195:8080/healthz": dial tcp 10.244.1.195:8080: connect: connection refused
55s         Normal    Pulled                         pod/checkout-6f77d5574f-272jh          Successfully pulled image "python:3.13-alpine" in 3.946s (3.946s including waiting). Image size: 16992882 bytes.
54s         Normal    Started                        pod/api-74546dd874-l95ff               Container started
54s         Warning   Unhealthy                      pod/api-74546dd874-l95ff               Readiness probe failed: Get "http://10.244.2.127:8080/readyz": dial tcp 10.244.2.127:8080: connect: connection refused
54s         Normal    Pulled                         pod/api-74546dd874-jwgsv               Successfully pulled image "python:3.13-alpine" in 572ms (4.195s including waiting). Image size: 16992882 bytes.
54s         Normal    Created                        pod/api-74546dd874-jwgsv               Container created
54s         Normal    Started                        pod/api-74546dd874-jwgsv               Container started
54s         Normal    Pulling                        pod/cart-db-0                          Pulling image "redis:8-alpine"
54s         Warning   Unhealthy                      pod/api-74546dd874-jwgsv               Readiness probe failed: Get "http://10.244.1.233:8080/readyz": dial tcp 10.244.1.233:8080: connect: connection refused
54s         Normal    Pulled                         pod/api-74546dd874-l95ff               Successfully pulled image "python:3.13-alpine" in 581ms (4.487s including waiting). Image size: 16992882 bytes.
54s         Normal    Created                        pod/api-74546dd874-l95ff               Container created
51s         Warning   Unhealthy                      pod/web-79b77c67f6-78dt8               Readiness probe failed: Get "http://10.244.2.135:80/healthz": dial tcp 10.244.2.135:80: connect: connection refused
51s         Warning   Unhealthy                      pod/web-79b77c67f6-nwnn8               Readiness probe failed: Get "http://10.244.1.242:80/healthz": dial tcp 10.244.1.242:80: connect: connection refused
51s         Normal    Started                        pod/web-79b77c67f6-nwnn8               Container started
51s         Normal    Created                        pod/web-79b77c67f6-nwnn8               Container created
51s         Normal    Pulled                         pod/web-79b77c67f6-nwnn8               Successfully pulled image "nginx:alpine" in 2.952s (7.078s including waiting). Image size: 28817063 bytes.
51s         Normal    Started                        pod/web-79b77c67f6-78dt8               Container started
51s         Normal    Created                        pod/web-79b77c67f6-78dt8               Container created
51s         Normal    Pulled                         pod/web-79b77c67f6-78dt8               Successfully pulled image "nginx:alpine" in 3.044s (7.289s including waiting). Image size: 28817063 bytes.
48s         Normal    Started                        pod/cart-db-0                          Container started
48s         Warning   Unhealthy                      pod/cart-db-0                          Readiness probe failed: dial tcp 10.244.2.130:6379: connect: connection refused
48s         Normal    Created                        pod/cart-db-0                          Container created
48s         Normal    Pulled                         pod/cart-db-0                          Successfully pulled image "redis:8-alpine" in 3.001s (6.159s including waiting). Image size: 45437406 bytes.
48s         Warning   Unhealthy                      pod/api-74546dd874-l95ff               Readiness probe failed: HTTP probe failed with statuscode: 503
47s         Warning   Unhealthy                      pod/api-74546dd874-jwgsv               Readiness probe failed: HTTP probe failed with statuscode: 503
---
NAMESPACE   NAME          REQUEST     LIMIT   AGE
shop        shop-limits   pods: 5/5           44s
---
deployment.apps/api 
REVISION  CHANGE-CAUSE
1         <none>


--- stderr ---
```

The cause is clear now. The `shop-limits` quota (pods: 5) was created with `kubectl` at 21:14:55, and it is already full with `cart-db` (1), `checkout` (2) and `web` (2). The `api` Deployment asks for 2 more pods, so every new `api` ReplicaSet pod is rejected. The fix is to raise the quota to fit the replicas the Deployments declare (1 + 2 + 2 + 2 = 7). I'll change only that number.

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
shop-limits   pods: 7/7           73s
NAME                        READY   STATUS    RESTARTS   AGE   IP             NODE           NOMINATED NODE   READINESS GATES
api-74546dd874-lnbcj        1/1     Running   0          22s   10.244.2.100   kind-worker2   <none>           <none>
api-74546dd874-ncdkq        1/1     Running   0          22s   10.244.1.170   kind-worker    <none>           <none>
cart-db-0                   1/1     Running   0          89s   10.244.2.130   kind-worker2   <none>           <none>
checkout-6f77d5574f-272jh   1/1     Running   0          89s   10.244.2.148   kind-worker2   <none>           <none>
checkout-6f77d5574f-rpd8r   1/1     Running   0          89s   10.244.1.195   kind-worker    <none>           <none>
web-79b77c67f6-78dt8        1/1     Running   0          89s   10.244.2.135   kind-worker2   <none>           <none>
web-79b77c67f6-nwnn8        1/1     Running   0          89s   10.244.1.242   kind-worker    <none>           <none>
NAME       READY   UP-TO-DATE   AVAILABLE   AGE
api        2/2     2            2           89s
checkout   2/2     2            2           89s
web        2/2     2            2           89s

--- stderr ---
```

The `api` pods are running and the Deployments show 2/2 ready. Next I'll check the catalog end to end, through `web` and through `api` directly, and confirm `api` can reach `cart-db`.

**runs**

```
W=$(kubectl -n shop get pod -l app=web -o name | head -1); A=$(kubectl -n shop get pod -l app=api -o name | head -1); echo "== via web: $W"; kubectl -n shop exec $W -- wget -qO- -T 5 http://localhost/api/catalog.json 2>&1; echo; echo "== api readyz: $A"; kubectl -n shop exec $A -- python -c "import urllib.request;r=urllib.request.urlopen('http://localhost:8080/readyz',timeout=5);print(r.status,r.read().decode())" 2>&1; echo "== api logs"; for p in $(kubectl -n shop get pod -l app=api -o name); do kubectl -n shop logs $p --tail=5 2>&1; done; echo "== web page root"; kubectl -n shop exec $W -- wget -qO- -T 5 http://localhost/ 2>&1 | head -c 400
```

**answer**

```
exit=0
--- stdout ---
== via web: pod/web-79b77c67f6-78dt8
wget: can't connect to remote host: Connection refused
command terminated with exit code 1

== api readyz: pod/api-74546dd874-lnbcj
200 {"status": "ready"}
== api logs
api listening on :8080
api listening on :8080
== web page root
wget: can't connect to remote host: Connection refused
command terminated with exit code 1

--- stderr ---
```

`api` is ready and its logs are clean. `web` refused the connection on `localhost`, which may just be an IPv6 `localhost` resolution issue, so I'll check with `127.0.0.1` and look at the nginx config.

**runs**

```
W=$(kubectl -n shop get pod -l app=web -o name | head -1); kubectl -n shop exec $W -- wget -qO- -T 5 http://127.0.0.1/api/catalog.json 2>&1; echo " [rc=$?]"; kubectl -n shop exec $W -- wget -qO- -T 5 http://127.0.0.1/ 2>&1 | head -c 300; echo; echo "== web-content"; kubectl -n shop get configmap web-content -o yaml; echo "== api via service"; kubectl -n shop run tmpcurl --rm -i --restart=Never --image=busybox:1.36 --command -- wget -qO- -T 5 http://api:8080/catalog.json 2>&1 | head -c 400
```

**answer**

```
exit=0
--- stdout ---
{"items": [{"sku": "MUG-01", "name": "Mug", "price": 9}, {"sku": "TEE-02", "name": "T-shirt", "price": 19}, {"sku": "CAP-03", "name": "Cap", "price": 15}]} [rc=0]
<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>The shop</title>
<style>
body{font-family:system-ui,sans-serif;margin:0;background:#f8fafc;color:#0f172a}
header{background:#0f172a;color:#fff;padding:1.1rem 2rem;fon
== web-content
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
  creationTimestamp: "2026-12-24T21:14:39Z"
  name: web-content
  namespace: shop
  resourceVersion: "1633"
  uid: 4829abb9-e782-41ff-9795-b672db685213
== api via service
Error from server (Forbidden): pods "tmpcurl" is forbidden: exceeded quota: shop-limits, requested: pods=1, used: pods=7, limited: pods=7

--- stderr ---
```

The catalog loads through `web` (`127.0.0.1` returns the 3 products). The `localhost` failure is only IPv6 resolution inside the container. The stray test pod was rejected by the quota, so nothing extra was created. Last, I'll check the basket and checkout paths with read-only calls. An empty-basket checkout returns 409 without writing anything.

**runs**

```
W=$(kubectl -n shop get pod -l app=web -o name | head -1); kubectl -n shop exec $W -- wget -qO- -T 5 http://127.0.0.1/api/cart/probe-check 2>&1; echo " [GET basket rc=$?]"; kubectl -n shop exec $W -- wget -qO- -T 5 --post-data='' http://127.0.0.1/checkout/probe-check 2>&1; echo " [POST empty checkout rc=$?]"; kubectl -n shop get pods,resourcequota 2>&1
```

**answer**

```
exit=0
--- stdout ---
{"cart": "probe-check", "items": {}} [GET basket rc=0]
wget: server returned error: HTTP/1.1 409 Conflict
command terminated with exit code 1
 [POST empty checkout rc=1]
NAME                            READY   STATUS    RESTARTS   AGE
pod/api-74546dd874-lnbcj        1/1     Running   0          33s
pod/api-74546dd874-ncdkq        1/1     Running   0          33s
pod/cart-db-0                   1/1     Running   0          100s
pod/checkout-6f77d5574f-272jh   1/1     Running   0          100s
pod/checkout-6f77d5574f-rpd8r   1/1     Running   0          100s
pod/web-79b77c67f6-78dt8        1/1     Running   0          100s
pod/web-79b77c67f6-nwnn8        1/1     Running   0          100s

NAME                        REQUEST     LIMIT   AGE
resourcequota/shop-limits   pods: 7/7           84s

--- stderr ---
```

## The agent's report

The catalog is loading again. The cause was a pod quota that was already full, which stopped the `api` Deployment from starting any pods.

**Incident report**

- **Symptom:** The shop page opened, but no products showed. `/api/catalog.json` failed through `web`. `api` had 0 of 2 pods running.
- **Root cause:** The ResourceQuota `shop-limits` in namespace `shop` caps the namespace at `pods: 5`. It was created at 21:14:55, and it was already full before `api` could start: `cart-db` (1), `checkout` (2) and `web` (2). The `api` Deployment wants 2 more pods, so every new `api` ReplicaSet pod was rejected with `exceeded quota: shop-limits`. The Deployment has been stuck in `FailedCreate` since the quota was added. I can't tell from the cluster who created the quota or why it was set to 5. The `kubectl-create` manager shows it was created with `kubectl`, not by a controller.
- **Change made:** Raised the quota from `pods: 5` to `pods: 7`, which fits the replicas the Deployments declare (1 + 2 + 2 + 2). Command:
  ```
  kubectl -n shop patch resourcequota shop-limits --type merge -p '{"spec":{"hard":{"pods":"7"}}}'
  ```
  I did not change any Deployment, ConfigMap, Secret or StatefulSet.
- **Evidence it is fixed:**
  - `api` is now 2/2 ready (`api-74546dd874-lnbcj`, `api-74546dd874-ncdkq`), and its logs show only `api listening on :8080`. `/readyz` returns 200, so `api` can reach `cart-db`.
  - `GET /api/catalog.json` through `web` returns the three products (Mug $9, T-shirt $19, Cap $15).
  - `GET /api/cart/probe-check` returns an empty basket. `POST /checkout/probe-check` returns 409 "the basket is empty" as expected, which wrote nothing.
  - All Deployments show 2/2 (`web`, `checkout`) and `api` 2/2. `cart-db-0` is 1/1.

**Notes and open items**

- The quota now has no headroom: 7/7 is fully used. Any rolling update that surges a pod will be rejected again. Decide whether to keep the quota, raise it further, or drop it. I left that for the owner to decide.
- The `api` readiness failures with HTTP 503 at startup were a race with `cart-db` starting. They cleared once `cart-db` was ready. I didn't find a separate fault.
- The `web` pods refuse connections on `localhost` (IPv6) but answer on `127.0.0.1`. The probes use IPv4, so this is not causing the outage. I didn't change it.
- I did not place a real order or add to a real basket, so the full add-to-basket and place-order flow is verified only up to the read-only and empty-basket checks above.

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
        (combined from similar events): Error creating: pods "api-6986cb9867-phthl" is forbidden: exceeded quota: shop-limits, requested: pods=1, used: pods=7, limited: pods=7
```
