from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from typing import List, Dict, Any
import os
import json
from dotenv import load_dotenv
from langchain_anthropic import ChatAnthropic
from langchain_core.prompts import PromptTemplate
from response_schema import Schema

load_dotenv()

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def load_architecture_principles():
    with open("architecture_principles.md", "r") as f:
        return f.read()
    
def load_adr_checks():
    with open("adr_checks.md", "r") as f:
        return f.read()

def load_prompt_template():
    with open("prompt_template.txt", "r") as f:
        return f.read()

def log(text):
    print(text)

llm = ChatAnthropic(
    model="claude-3-7-sonnet-20250219",
    temperature=0.1,
    anthropic_api_key=os.getenv("ANTHROPIC_API_KEY")
)

@app.post("/check-adr")
async def check_adr(file: UploadFile = File(...)):
    try:
        content = await file.read()
        adr_text = content.decode('utf-8')
        log("file uploaded")
        principles = load_architecture_principles()
        adr_checks = load_adr_checks()
        template_content = load_prompt_template()
        
        prompt_template = PromptTemplate(
            input_variables=["adr_content", "principles","adr_checks"],
            template=template_content
        )
        
        prompt = prompt_template.format(adr_content=adr_text, principles=principles, adr_checks=adr_checks)
        log(prompt)
        # llm_with_structured_output = llm.with_structured_output(Schema)
        response = llm.invoke(prompt)
        log(response.content)
        return response.content
            
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing ADR: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000, log_level="trace")