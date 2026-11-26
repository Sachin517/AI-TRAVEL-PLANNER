from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from src.config.config import GROQ_API_KEY

llm = ChatGroq(
    groq_api_key = GROQ_API_KEY,
    model_name = "openai/gpt-oss-120b",
    temperature=0.3
)

itenary_prompt = ChatPromptTemplate([
    ("system", "You are a helpful travel assistant. Create a day trip itenary for {city} based on user's interest : {interest}. Provide a brief, bulleted itenary"),
    ("human", " create a itenary for my day trip")  
])

def generate_itenery(city:str, interest:list[str]) -> str:
    response = llm.invoke(
        itenary_prompt.format_messages(city=city, interest=', '.join(interest))
    )

    return response.content