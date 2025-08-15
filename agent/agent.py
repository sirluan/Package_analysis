from Package_analysis.chat_models.chat_model import ChatModel
from .tools_for_agent import tools
from langchain.memory import ConversationBufferMemory
from langchain.chains import LLMChain
from langchain.agents import AgentExecutor, initialize_agent
from langchain_core.output_parsers.string import StrOutputParser


class Agent:
    def __init__(self, chat_model: ChatModel):
        memory = ConversationBufferMemory(k=5)
        self.agent = initialize_agent(
            tools=tools,
            llm=chat_model.model,
            agent_type="zero-shot-react-description",
            memory=memory,
            verbose=True,)

    def __call_tools(self, model_output):
        tools_map = {tool.name.lower(): tool for tool in tools}
        tools_reponse = {}
        for tool in model_output.tool_calls:
            tool_name = tool['name']
            tool_args = tool['args']
            tool_instance = tools_map[tool_name]
            tool_response = tool_instance.invoke(*tool_args.values())
            tools_reponse[tool_name] = tool_response
        return tools_reponse
    def chat(self, message: str):
        """Send a message to the agent and get a response."""
        
        return self.agent.invoke(message)
    
    def stream(self, message: str):
        """Stream a response from the agent."""
        return self.agent.stream(message)
