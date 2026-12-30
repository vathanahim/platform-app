import strawberry
from fastapi import FastAPI
from strawberry.fastapi import GraphQLRouter
from fastapi.middleware.cors import CORSMiddleware


# 1. Define the Patient data type
@strawberry.type
class Patient:
    id: str
    name: str
    email: str


# 2. Temporary in-memory data
patients = [
    Patient(
        id="1",
        name="John Smith",
        email="john@example.com"
    ),
    Patient(
        id="2",
        name="Jane Doe",
        email="jane@example.com"
    )
]


# 3. Define GraphQL queries
@strawberry.type
class Query:

    @strawberry.field
    def patients(self) -> list[Patient]:
        return patients

    @strawberry.field
    def patient(self, id: str) -> Patient | None:
        return next(
            (p for p in patients if p.id == id),
            None
        )


# 4. Define GraphQL mutations
@strawberry.type
class Mutation:

    @strawberry.mutation
    def add_patient(self, name: str, email: str) -> Patient:
        new_patient = Patient(
            id=str(len(patients) + 1),
            name=name,
            email=email
        )

        patients.append(new_patient)

        return new_patient


# 5. Create GraphQL schema
schema = strawberry.Schema(
    query=Query,
    mutation=Mutation
)


# 6. Initialize FastAPI
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
graphql_app = GraphQLRouter(schema)

app.include_router(
    graphql_app,
    prefix="/graphql"
)