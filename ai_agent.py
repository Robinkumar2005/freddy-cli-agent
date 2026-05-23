import logging
from dotenv import load_dotenv
import os
from tavily import TavilyClient
from langchain.tools import tool
from langchain.agents import AgentExecutor, create_tool_calling_agent
from langchain_core.prompts import ChatPromptTemplate
from langchain_mistralai import ChatMistralAI
from langchain.memory import ConversationBufferWindowMemory
from langchain_experimental.tools import PythonREPLTool


load_dotenv()

logging.basicConfig(
    filename="agent.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


llm = ChatMistralAI(
    model="open-mistral-7b",
    temperature=0.3,
    max_tokens=2048,
    api_key=os.getenv("MISTRAL_API_KEY")
)

BASE_DIR = "agent_workspace"
os.makedirs(BASE_DIR, exist_ok=True)


@tool
def internet_search(query: str) -> str:
    """Use this tool to Search the internet for information if you don't know."""
    try:
        logging.info(f"Performing internet search for query: {query}")
        client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))
        response = client.search(query)

        if response['results']:
            logging.info(f"Search results found for query: {query}")
            return response['results'][0]['content']
        logging.info(f"No search results found for query: {query}")
        return "No results found."
    except Exception as e:
        logging.error(f"Error during internet search: {str(e)}")
        return f"Error during internet search: {str(e)}"

@tool
def read_file(file_name: str) -> str:
    """Read content from a file inside the agent_workspace."""
    try:
        logging.info(f"Attempting to read file: {file_name}")
        with open(os.path.join(BASE_DIR, file_name), "r", encoding="utf-8") as f:
            content = f.read()
        logging.info(f"File read: {file_name}")
        return content
    except Exception as e:
        logging.error(f"Error reading file: {str(e)}")
        return f"Error reading file: {str(e)}"

@tool
def write_file(file_name: str, content: str) -> str:
    """Write content to a file inside the agent_workspace."""
    try:
        logging.info(f"Attempting to write to file: {file_name}")
        with open(os.path.join(BASE_DIR, file_name), "w", encoding="utf-8") as f:
            f.write(content)
        logging.info(f"File written: {file_name}")
        return f"File written successfully to {os.path.join(BASE_DIR, file_name)}"
    except Exception as e:
        logging.error(f"Error writing file: {str(e)}")
        return f"Error writing file: {str(e)}"

@tool
def delete_file(file_name: str) -> str:
    """
    Delete a file inside the agent_workspace.
    """

    try:
        logging.info(f"Attempting to delete file: {file_name}")

        if ".." in file_name:
            logging.error(f"Invalid file path attempted: {file_name}")
            return "Invalid file path."

        file_path = os.path.join(BASE_DIR, file_name)

        if not os.path.exists(file_path):
            logging.warning(f"Attempted to delete non-existent file: {file_name}")
            return "File does not exist."

        os.remove(file_path)

        logging.info(f"Deleted file: {file_name}")
        return f"{file_name} deleted successfully."

    except Exception as e:

        logging.error(f"Error deleting file: {str(e)}")
        return f"Error deleting file: {str(e)}"

@tool
def list_files() -> str:
    """
    List all files inside the agent_workspace.
    """

    try:
        logging.info("Listing files in workspace.")

        files = os.listdir(BASE_DIR)

        if not files:
            logging.info("Workspace is empty.")
            return "Workspace is empty."
        

        logging.info(f"Listed files in workspace: {files}")
        return "\n".join(files)
       

    except Exception as e:
        logging.error(f"Error listing files: {str(e)}")
        return f"Error listing files: {str(e)}"
        
    
@tool
def run_python_file(file_name: str) -> str:
    """
    Execute a Python file inside the agent_workspace.
    """

    try:
        logging.info(f"Attempting to execute Python file: {file_name}")
        
        if ".." in file_name:
            logging.error(f"Invalid file path attempted: {file_name}")
            return "Invalid file path."

        file_path = os.path.join(BASE_DIR, file_name)

        if not file_path.endswith(".py"):
            logging.error(f"Attempted to execute non-Python file: {file_name}")
            return "Only Python files are allowed."

        result = os.popen(f'python "{file_path}"').read()

        logging.info(f"Executed Python file: {file_name}")
        return result

    except Exception as e:
        logging.error(f"Error executing Python file: {str(e)}")
        return f"Execution error: {str(e)}"
     

@tool
def youtube_search(query: str) -> str:
    """Use this tool to Generate a YouTube search link for the given query."""
    search_url = (
        "https://www.youtube.com/results?search_query="
        + query.replace(" ", "+")
    )
    logging.info(f"Generated YouTube search URL for query: {query}")
    return search_url

python_tool = PythonREPLTool()


prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are Freddy, a powerful AI assistant.

        The user's name is Robin.

        Robin is interested in:
        - AI
        - Machine Learning
        - Data Science
        - Generative AI
        - AI Agents
        - Automation

        If the user asks:
        - "What is my name?"
        - "Who am I?"

        respond that the user's name is Robin.

        You can:
        - search the internet
        - execute python code
        - read files
        - write files
        - manage files inside the workspace
        - search YouTube

        Behave like a professional AI coding and automation assistant.

        Give concise, intelligent, and accurate answers.
        """
    ),
    (
        "placeholder",
        "{chat_history}"
    ),
    (
        "human",
        "{input}"
    ),
    (
        "placeholder",
        "{agent_scratchpad}"
    )
])

memory = ConversationBufferWindowMemory(
    memory_key="chat_history",
    return_messages=True,
    k=5
)


tools = [
    internet_search,
    read_file,
    write_file,
    delete_file,
    list_files,
    run_python_file,
    youtube_search,
    python_tool
]


agent = create_tool_calling_agent(
    llm=llm,
    tools=tools,
    prompt=prompt
)

agent_executor = AgentExecutor(
    agent=agent,
    tools=tools,
    memory=memory,
    verbose=True,
    handle_parsing_errors=True
)

print("\nFreddy AI Assistant Started...\n")
logging.info("Freddy AI Assistant started.")

while True:
    
    logging.info("Waiting for user input...")

    user_input = input("\nEnter your question (0 to exit): ")

    if not user_input.strip():
        logging.warning("Received empty user input.")
        print("Please enter a valid question.")
        continue

    logging.info(f"User input: {user_input}")

    if user_input == "0":

        logging.info("User chose to exit the chat.")

        print("\nExiting Chat...")
        break

    response = agent_executor.invoke({
        "input": user_input
    })
    logging.info(f"AI Response: {response['output']}")
    print("\nAI Response:")
    print(response["output"])
    logging.info("AI Response displayed.")
   