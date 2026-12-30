## Architecture used to learn server drivern UI development and local agentic dev (if applicable)

- Frontend: React + TypeScript + Vite
- Backend: Python + FastAPI + Strawberry GraphQL
- Database: PostgreSQL (planned)
- Containerization: Docker (planned)
EOF


### STEPS FOR SETUP
``` 
Need:
  node
  npm

Steps:
  Frontend:
    npm create vite@latest frontend -- --template react-ts
    cd frontend
    npm install
    npm install @apollo/client graphql
    Start: npm run dev
  Backend:
    cd Backend
    python3 -m venv .venv
    source .venv/bin/activate
    pip install fastapi "strawberry-graphql[fastapi]" uvicorn
    uvicorn main:app --reload
```

