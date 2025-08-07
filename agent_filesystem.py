import os
from langchain_ollama import ChatOllama
from langchain.agents import AgentExecutor, create_tool_calling_agent
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_community.tools.file_management import ListDirectoryTool, WriteFileTool , ReadFileTool
from langchain.tools import Tool

# 1. LLM 설정
llm = ChatOllama(model="qwen3:8b", temperature=0)

# 2. 도구 설정
# 기본 도구들은 상대 경로에서 실행될 수 있으므로, 작업 디렉토리를 명확히 해주는 것이 좋습니다.
working_directory = os.getcwd()

list_tool = ListDirectoryTool(root_dir=working_directory)
write_tool = WriteFileTool(root_dir=working_directory)
read_tool = ReadFileTool(root_dir=working_directory)

tools = [list_tool, write_tool, read_tool]

# 3. 프롬프트 설정
prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a helpful AI assistant that can interact with the file system. You have access to the following tools: {tools}. Use them to answer the user's request."),
        MessagesPlaceholder(variable_name="chat_history"),
        ("human", "{input}"),
        MessagesPlaceholder(variable_name="agent_scratchpad"),
    ]
)

# 4. 에이전트 생성
agent = create_tool_calling_agent(llm, tools, prompt)

# 5. AgentExecutor 생성
agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True)

# 6. 에이전트 실행
user_request = "현재 디렉토리의 모든 파일 목록을 확인해줘. 그 결과를 'file_list.txt'라는 새 파일에 작성해줘."
#user_request = "First, list all the files in the current directory. Then, write that list of files to a new file named 'file_list.txt'."
print(f"에이전트에게 요청: {user_request}")

try:
    result = agent_executor.invoke({"input": user_request, "chat_history": [], "tools": tools})
    print("\n--- 에이전트 실행 결과 ---")
    print(result["output"])
except Exception as e:
    print(f"에이전트 실행 중 오류 발생: {e}")
