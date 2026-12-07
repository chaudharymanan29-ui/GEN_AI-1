from dotenv import load_dotenv
from pydantic import BaseModel
from typing import List, Optional
from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.prompts import ChatPromptTemplate
load_dotenv()

from langchain.chat_models import init_chat_model


class Movie(BaseModel):
    title : str
    release_year : Optional[int]
    genre : List[str]
    director : Optional[str]
    cast : List[str]
    rating : Optional[float]
    summary : str

parser = PydanticOutputParser(pydantic_object=Movie)

prompt = ChatPromptTemplate.from_messages(
    [('system',"""Extract movie information from the paragraph{format_instructions}"""),
    ("human", "{paragraph}")]
)

llm = init_chat_model(
     model = "qwen2.5:1.5b",
    model_provider = "ollama",
)


para = input("Give your paragraph")

final_prompt = prompt.invoke(
    {"paragraph" : para,
    "format_instructions" : parser.get_format_instructions()
    }
)

response = llm.invoke(final_prompt)
movie_data = parser.parse(response.content)
print(movie_data.model_dump())