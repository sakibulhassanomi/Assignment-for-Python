import os
import psycopg2
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from openai import OpenAI
from dotenv import load_dotenv


load_dotenv()

app = FastAPI()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


class QueryRequest(BaseModel):
    question: str


def get_db_connection():
    return psycopg2.connect(
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT")
    )


def get_specs_from_db(query_text):
    conn = get_db_connection()
    cur = conn.cursor()
    

    models = ["S23 Ultra", "S22 Ultra", "A54", "S24"]
    found_specs = []
    
    for model in models:
        if model.lower() in query_text.lower():
            cur.execute("SELECT model_name, display, battery, camera, price FROM phones WHERE model_name ILIKE %s", (f"%{model}%",))
            row = cur.fetchone()
            if row:
                found_specs.append({
                    "name": row[0], "display": row[1], "battery": row[2], "camera": row[3], "price": row[4]
                })
    
    cur.close()
    conn.close()
    return found_specs


def generate_review(specs, question):
    if not specs:
        return "Sorry, I couldn't find specifications for those models in my database."

    context = "Available Phone Specs:\n" + "\n".join([str(s) for s in specs])
    
    prompt = f"""
    You are a Samsung Expert Advisor. Using the data below, answer the user's question with a natural language review and comparison.
    
    {context}
    
    User Question: {question}
    """
    
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[{"role": "system", "content": "You are a helpful tech assistant."},
                  {"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content


@app.post("/ask")
async def ask_advisor(request: QueryRequest):
    try:
        specs = get_specs_from_db(request.question)
        answer = generate_review(specs, request.question)
        return {"answer": answer}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)