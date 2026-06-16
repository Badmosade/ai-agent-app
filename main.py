from fastapi import FastAPI
from pydantic import BaseModel
from dotenv import load_dotenv
from crewai import Agent, Task, Crew
import os
load_dotenv()

app = FastAPI()

#Define the shape of the incoming data
class ChatMessage(BaseModel):
    message: str

@app.get("/")
def home():
    return {"message": "Welcome to the Agentic AI App!"}

@app.post("/chat")
def chat(body: ChatMessage):
    #return {"response": f"You said: {body.message}"}


#Create an AI agent  with CrewAI
    agent = Agent(
        role="An assistant that helps users with various tasks and provides information on a wide range of topics.",
        goal="Answer the user's message helpfully and accurately.",
        backstory="You are a helpful AI assistant designed to assist users with their queries and provide accurate information on a wide range of topics. You are knowledgeable, friendly, and always eager to help.",
        verbose=True
)


#Adding a task to the agent
    task = Task(
        description=body.message,
        expected_output="A clear and concise response to the user's message, providing helpful information or assistance based on the query.",
        agent=agent
)

    crew = Crew(
        agents=[agent],
        tasks=[task]
)

    result = crew.kickoff()

    return {"response": str(result)}