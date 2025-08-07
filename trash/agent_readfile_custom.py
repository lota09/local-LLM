import os
from langchain_ollama import ChatOllama
from langchain.agents import AgentExecutor, create_tool_calling_agent
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.tools import tool

# 1. LLM 설정: ChatOllama 사용 (create_tool_calling_agent는 ChatModel을 기대합니다)
# llama3.1 모델이 함수 호출을 더 잘 지원하므로 권장합니다.
llm = ChatOllama(model="llama3.1", temperature=0)
# "mistral:7b" 한국말을 못함 - LLM이 사용자에게 구글 번역기 사용을 요청
# "deepseek" 계열은 도구 기능을 지원안함
# "qwen3:8b" 간결한 시스템 프롬프트가 더 좋은 결과를 보임
# "llama3.1" 준수한 도구 사용 능력을 보임
# 결론적으로 "qwen3:8b" 또는 "llama3.1 모델이 적합할 것으로 예상

# 2. 커스텀 도구 정의
@tool
def file_reader(file_path: str) -> str:
    """
    Reads the content of a specified file and returns it as a string.
    This tool is designed to read text files.
    """
    print(f"--- 커스텀 도구 실행: {file_path} 읽기 시도 ---")
    clean_path = file_path.strip().strip("'\"")
    try:
        abs_path = os.path.abspath(clean_path)
        print(f"--- 커스텀 도구: 변환된 절대 경로는 {abs_path} 입니다 ---")
        with open(abs_path, 'r', encoding='utf-8') as f:
            return f.read()
    except Exception as e:
        return f"파일 읽기 오류 발생: {e}"

# 3. 도구 목록 정의
tools = [file_reader]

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

# 7. 에이전트 실행
file_to_summarize = "data/inputfile_1.md" # how_llm_works.md 파일로 변경
user_request = f"'{file_to_summarize}' 파일의 내용을 읽고, 그 핵심 내용을 한국어로 요약해주세요."

print(f"에이전트에게 요청: {user_request}")

try:
    result = agent_executor.invoke({"input": user_request, "chat_history": [], "tools": tools})
    print("\n--- 에이전트 요약 결과 ---")
    print(result["output"])
except Exception as e:
    print(f"에이전트 실행 중 오류 발생: {e}")
