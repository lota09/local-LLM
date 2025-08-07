from langchain_ollama.llms import OllamaLLM
from langchain.agents import AgentExecutor, create_tool_calling_agent
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_community.tools import ReadFileTool
import os

# 1. 사용할 LLM 설정 (mistral:7b)
# 이 모델이 도구 사용(Tool Calling)을 지원한다고 가정합니다.
llm = OllamaLLM(model="deepseek-r1:14b")

# 2. 사용 가능한 도구 목록 정의
# LLM이 파일 시스템에 접근할 수 있도록 ReadFileTool을 제공합니다.
# 도구의 이름(name)과 설명(description)을 보고 LLM이 언제 사용해야 할지 판단합니다.
tools = [ReadFileTool()]

# 3. 프롬프트 템플릿 생성
# LLM에게 역할을 부여하고, 사용자의 요청과 중간 작업 내역을 전달합니다.
# ReAct 패턴 대신, 도구 사용에 최적화된 'create_tool_calling_agent'와 함께 사용합니다.
prompt = ChatPromptTemplate.from_messages([
    ("system", "당신은 주어진 도구를 활용하여 사용자의 요청을 처리하는 유능한 AI 어시스턴트입니다."),
    ("user", "{input}"),
    # agent_scratchpad는 에이전트의 중간 생각과 도구 사용 과정을 기록하는 공간입니다.
    MessagesPlaceholder(variable_name="agent_scratchpad"),
])

# 4. 에이전트 생성
# LLM, 도구, 프롬프트를 연결하여 도구 사용 에이전트를 생성합니다.
# 'create_tool_calling_agent'는 ReAct가 아닌, 모델의 네이티브 도구 호출 기능을 사용하도록 설계되었습니다.
agent = create_tool_calling_agent(llm, tools, prompt)

# 5. AgentExecutor 생성
# 에이전트를 실행하고, 중간 과정을 로깅하며, 오류를 처리합니다.
agent_executor = AgentExecutor(
    agent=agent,
    tools=tools,
    verbose=True,
    handle_parsing_errors=True
)

# 6. 에이전트 실행
# 요약할 파일 경로를 지정하고, 사용자 요청을 명확하게 구성합니다.
# 파일 경로는 슬래시(/)를 사용하여 경로 문제를 방지합니다.
file_to_summarize = "C:/Users/lota/Documents/SourceCodes/vscode/LLM/how_llm_works.md"
user_request = f"'{file_to_summarize}' 파일의 내용을 읽고, 그 핵심 내용을 한국어로 요약해주세요."

print(f"에이전트에게 요청: {user_request}")

try:
    # 에이전트를 실행하고 결과를 받습니다.
    result = agent_executor.invoke({"input": user_request})
    print("\n--- 에이전트 요약 결과 ---")
    print(result["output"])
except Exception as e:
    print(f"에이전트 실행 중 오류 발생: {e}")
