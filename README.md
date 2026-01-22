http://16.112.116.66:8000/
output of this project






README.md (Summary)
What the app does
A simple FastAPI service exposing / and /health, configured via ConfigMap and deployed on Kubernetes.
How to deploy (5–6 commands)
kubectl apply -f k8s/configmap.yaml
kubectl apply -f k8s/deployment.yaml
kubectl apply -f k8s/service.yaml
kubectl apply -f k8s/ingress.yaml
kubectl get pods
kubectl get svc
How to scale
kubectl scale deployment app --replicas=4
How Kubernetes handles failures
If a pod crashes or is deleted, the Deployment controller automatically recreates it to maintain the desired replica count.


<img width="1366" height="768" alt="Screenshot (66)" src="https://github.com/user-attachments/assets/55fc6abb-f409-4a4c-b093-0b262e62e536" />
