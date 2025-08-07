import os
from langchain_ollama import ChatOllama
from langchain.agents import AgentExecutor, create_tool_calling_agent
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_community.tools.file_management import ReadFileTool

# 1. LLM 설정: ChatOllama 사용 (create_tool_calling_agent는 ChatModel을 기대합니다)
llm = ChatOllama(model="qwen3:8b", temperature=0)

# 2. 도구 설정 - Langchain 기본 ReadFileTool vs 커스텀 도구 비교
working_directory = os.getcwd()

# Langchain 기본 ReadFileTool
read_file_tool = ReadFileTool(root_dir=working_directory)

# 3. 도구 목록 정의 - Langchain ReadFileTool 권장
tools = [read_file_tool]  # Langchain ReadFileTool (권장)

# 4. 프롬프트 설정: create_tool_calling_agent에 최적화된 프롬프트
prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a helpful AI assistant. You have access to the following tools: {tools}. Use them to answer the user's request."),
        MessagesPlaceholder(variable_name="chat_history"),
        ("human", "{input}"),
        MessagesPlaceholder(variable_name="agent_scratchpad"),
    ]
)

# 5. 에이전트 생성
agent = create_tool_calling_agent(llm, tools, prompt)

# 6. AgentExecutor 생성
# handle_parsing_errors는 create_tool_calling_agent에서 일반적으로 필요하지 않습니다.
agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True)

# 7. 에이전트 실행 - Langchain ReadFileTool 테스트
file_to_summarize = "data/inputfile_1.md" 
user_request = f"'{file_to_summarize}' 파일의 내용을 읽고, 그 핵심 내용을 한국어로 요약해주세요."

print(f"=== 커스텀 file_reader 도구 테스트 ===")
print(f"에이전트에게 요청: {user_request}")

try:
    result = agent_executor.invoke({"input": user_request, "chat_history": [], "tools": tools})
    print("\n--- 에이전트 요약 결과 ---")
    print(result["output"])
except Exception as e:
    print(f"에이전트 실행 중 오류 발생: {e}")
