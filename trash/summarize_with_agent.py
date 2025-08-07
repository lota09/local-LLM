from langchain_ollama import OllamaLLM
from langchain.agents import AgentExecutor, create_react_agent
from langchain_core.prompts import PromptTemplate
from langchain_community.tools import ReadFileTool
import os

# Ollama 모델 설정
llm = OllamaLLM(model="mistral:7b")

# Langchain 내장 ReadFileTool 사용
tools = [
    ReadFileTool()
]

# 프롬프트 템플릿 정의
prompt = PromptTemplate.from_template(
r"""당신은 유용한 AI 어시스턴트입니다. 다음은 당신이 수행해야 할 작업입니다. 먼저, 'read_file' 도구를 사용하여 파일 내용을 읽어온 후, 그 내용을 바탕으로 사용자 요청을 처리하세요. 당신은 항상 'Thought', 'Action', 'Action Input', 'Observation' 패턴을 따라야 합니다.

사용 가능한 도구:
{tools}

사용 가능한 도구 이름:
{tool_names}

{input}

{agent_scratchpad}

Thought: 나는 사용자의 요청을 처리하기 위해 파일을 읽어야 한다.
Action: read_file
Action Input: "C:\Users\lota\Documents\SourceCodes\vscode\LLM\how_llm_works.md"
Observation: 파일 내용

"""
)

# ReAct 에이전트 생성
agent = create_react_agent(llm, tools, prompt)

# AgentExecutor 생성
agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True, handle_parsing_errors=True)


# 에이전트 실행
file_to_summarize = r"C:\Users\lota\Documents\SourceCodes\vscode\LLM\how_llm_works.md"
user_request = f"'{file_to_summarize}' 파일의 내용을 한국어로 요약해주세요."

print(f"에이전트에게 요청: {user_request}")

try:
    result = agent_executor.invoke({"input": user_request})
    print("\n--- 에이전트 요약 결과 ---\n")
    print(result["output"])
except Exception as e:
    print(f"에이전트 실행 중 오류 발생: {e}")
