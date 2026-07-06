from langchain_community.llms import Ollama
from langchain.memory import ConversationBufferMemory
from langchain.agents import initialize_agent,Tool ,AgentType

from database import (

    query_database,
    get_order_status,
    get_sales_by_date_range,
    get_sales_summary,
    get_sales_by_product
)

llm=Ollama(model="gemma4:e4b-it-qat",
    base_url="http://host.docker.internal:11434")

memory=ConversationBufferMemory(memory_key="chat_history",
                                
                                return_messages=True
                                )
tools=[
    Tool(
        name="SalesSummary",
        func=lambda x: get_sales_summary(),
        description="sale summery"
    ),
    Tool(

        name="orderstatus",
        func=lambda x:get_order_status(x),
        description="order status"
    ),

    
    Tool(
        name="SalesByProduct",
        func=lambda x: get_sales_by_product(x),
        description="sale base on product type"
    ),
    Tool(

        name="customerQuery",
        func=lambda x:query_database(x),
        description="run your sql query"
    )   



]

agent=initialize_agent(
    tools=tools,
    llm=llm,
    agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,memory=memory,verbose=True,
    agent_executor_kwargs={
        "handle_parsing_errors": True
    }


)


def run_agent(question:str):
    return agent.run(question)