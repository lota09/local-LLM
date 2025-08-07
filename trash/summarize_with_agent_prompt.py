from langchain_ollama.llms import OllamaLLM
from langchain.agents import AgentExecutor, create_react_agent
from langchain_core.prompts import PromptTemplate
from langchain.tools import Tool
import os

# 1. LLM 설정: ReAct 패턴을 가장 잘 따랐던 deepseek-r1:14b 사용
#llm = OllamaLLM(model="timHan/llama3korean8B4QKM:latest")
llm = OllamaLLM(model="deepseek-r1:8b")

# 2. 커스텀 도구 정의
# 내장 ReadFileTool 대신, 경로 처리를 완벽하게 제어하는 자체 함수를 만듭니다.
def read_file_content(file_path: str) -> str:
    """파일 경로를 입력받아 파일 내용을 문자열로 반환합니다."""
    print(f"--- 커스텀 도구 실행: {file_path} 읽기 시도 ---")
    # LLM이 경로에 추가할 수 있는 불필요한 따옴표나 공백을 제거합니다.
    clean_path = file_path.strip().strip("'\"")
    try:
        # 운영체제에 맞는 절대 경로로 변환하여 안정성을 높입니다.
        abs_path = os.path.abspath(clean_path)
        print(f"--- 커스텀 도구: 변환된 절대 경로는 {abs_path} 입니다 ---")
        with open(abs_path, 'r', encoding='utf-8') as f:
            return f.read()
    except Exception as e:
        # 파일 읽기 실패 시, 에러 메시지를 LLM에게 반환하여 원인을 파악하게 합니다.
        return f"파일 읽기 오류 발생: {e}"

# 3. Langchain Tool 객체로 커스텀 함수 포장
# 에이전트가 사용할 수 있도록 이름, 함수, 설명을 제공합니다.
tools = [
    Tool(
        name="file_reader",
        func=read_file_content,
        description="파일의 전체 내용을 읽기 위해 사용하는 도구입니다. 반드시 전체 파일 경로를 정확하게 입력해야 합니다."
    )
]

# 4. 프롬프트 설정: create_react_agent에 최적화된 프롬프트
prompt = PromptTemplate.from_template("""당신은 AI 어시스턴트입니다. 사용자의 질문에 답하기 위해 다음 도구를 사용할 수 있습니다.

{tools}

반드시 다음 형식을 사용해야 합니다:

Thought: 사용자의 요청을 처리하기 위해 무엇을 해야 할지 생각합니다.
Action: 사용해야 할 도구의 이름입니다. [{tool_names}] 중 하나여야 합니다.
Action Input: 도구에 전달할 입력값입니다. 파일 경로는 따옴표 없이 순수한 텍스트로 제공해야 합니다.
Observation: 도구 실행 결과입니다.
... (이 Thought/Action/Action Input/Observation 과정은 여러 번 반복될 수 있습니다)
                                      
Thought: 이제 최종 답변을 할 수 있습니다.
Final Answer: 사용자에 대한 최종 답변입니다.

사용자 요청:
{input}

중간 과정:
{agent_scratchpad}
""")

# 5. 에이전트 및 실행기 생성
agent = create_react_agent(llm, tools, prompt)
agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True, handle_parsing_errors=True)

# 6. 에이전트 실행
file_to_summarize = "data/inputfile_1.md" # 상대 경로로도 테스트
user_request = f"'{file_to_summarize}' 파일의 내용을 읽고, 그 핵심 내용을 한국어로 요약해주세요."

print(f"에이전트에게 요청: {user_request}")

try:
    result = agent_executor.invoke({"input": user_request})
    print("\n--- 에이전트 요약 결과 ---")
    print(result["output"])
except Exception as e:
    print(f"에이전트 실행 중 오류 발생: {e}")