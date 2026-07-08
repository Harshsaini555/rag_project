from dotenv import load_dotenv
from langchain_community.document_loaders import TextLoader
from langchain_mistralai import ChatMistralAI
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

data = TextLoader("notes.txt")
docs = data.load()

template = ChatPromptTemplate(
    [("system", "You are a Ai that summarizes the text"),
     ("human", "{text_data}")]
)

model = ChatMistralAI(model = "mistral-small-2506")

prompt = template.format_message(text_data = docs[0].page_content)

result = model.invoke(prompt)

print(result.content)