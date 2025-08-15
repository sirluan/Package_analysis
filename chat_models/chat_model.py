from langchain_community.chat_models import ChatOpenAI
from langchain_core.output_parsers.string import StrOutputParser

class ChatModel:
    def __init__(self, model: str, 
                 api_key: str, 
                 base_url: str, 
                 temperature: float = 0.7,
                 streaming: bool = False):
        self.model_name = model
        self.api_key = api_key
        self.base_url = base_url
        self.temperature = temperature
        self.streaming = streaming
        self.model = self.get_model()

    def get_model(self):
        return ChatOpenAI(model_name=self.model_name, 
                          openai_api_key=self.api_key,
                          openai_api_base=self.base_url,
                          temperature=self.temperature,
                          streaming=self.streaming)
    
    def chat(self, messages):
        chain = self.model | StrOutputParser()
        return chain.invoke(messages)
    
    def stream(self, messages):
        chain = self.model | StrOutputParser()
        return chain.stream(messages)
    
    def bind_functions(self, functions):
        self.model = self.model.bind_functions(functions)
        return self.model