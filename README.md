# Regional heath Database - project 4
## Local Minikube Setup (ubuntu Vm)
'''bash
# Start Minikube
minikube start --driver=docker

# Enable local storage
kubectl apply -f k8s/pv.yaml

# Deploy app
Kubectl apply -f k8s/

# port forward
kubectl port-format svc/health-db-service 8080:80