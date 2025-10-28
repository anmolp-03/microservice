▶️ How to Run

In root folder:

docker compose up --build


Check running containers:

docker compose ps

✅ Test the Microservices
1. Check stock (Python service)
http://localhost:8001/inventory/book

2. Create order (Node.js service)
curl -X POST http://localhost:8002/order \
  -H "Content-Type: application/json" \
  -d '{"item": "book", "qty": 2}'


You should get:

{
  "message": "Order created",
  "item": "book",
  "qty": 2,
  "inventory": 8
}

🛑 Stop Everything
docker compose down

🎯 What You Can Explain in Viva

Cross-language microservices (Python ↔ Node.js)

Internal HTTP calls via Docker DNS (inventory-service)

Stateless microservice design

Ports exposed for external access

Docker build + run workflow

In-memory DB for demo purposes

decoupled responsibilities