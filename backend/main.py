# from fastapi import FastAPI
# from pydantic import BaseModel
# from fastapi.middleware.cors import CORSMiddleware
# from project import rag_system
# from langchain_core.messages import HumanMessage, AIMessage

# app = FastAPI()

# # Allow frontend (React) to talk to backend
# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["*"],  # Vite default
#     allow_credentials=True,
#     allow_methods=["*"],
#     allow_headers=["*"],
# )

# chain = rag_system()
# chat_history = []

# class ChatRequest(BaseModel):
#     message: str

# @app.post("/chat")
# def chat(req: ChatRequest):
#     response = chain.invoke({
#         "input": req.message,
#         "chat_history": chat_history
#     })

#     # update memory
#     chat_history.extend([
#         HumanMessage(content=req.message),
#         AIMessage(content=response["answer"])
#     ])

#     return {"answer": response["answer"]}



from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from project import rag_system
from langchain_core.messages import HumanMessage, AIMessage

app = FastAPI(title="Oluwaseyi RAG API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

chain = None
chat_history = []

class ChatRequest(BaseModel):
    message: str

@app.on_event("startup")
def load_rag():
    global chain
    chain = rag_system()

@app.post("/chat")
def chat(req: ChatRequest):
    response = chain.invoke({
        "input": req.message,
        "chat_history": chat_history
    })

    chat_history.extend([
        HumanMessage(content=req.message),
        AIMessage(content=response["answer"])
    ])

    return {"answer": response["answer"]}
