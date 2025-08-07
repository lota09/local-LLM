import os
import requests
from langchain_ollama import ChatOllama
from langchain.agents import AgentExecutor, create_tool_calling_agent
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_community.tools.file_management import ListDirectoryTool, WriteFileTool
from langchain_community.tools.requests.tool import RequestsGetTool
from langchain_community.utilities.requests import TextRequestsWrapper
from langchain.tools import Tool

# 1. LLM 설정
llm = ChatOllama(model="qwen3:8b", temperature=0)

# 2. 도구 설정
# 기본 도구들은 상대 경로에서 실행될 수 있으므로, 작업 디렉토리를 명확히 해주는 것이 좋습니다.
working_directory = os.getcwd()

# 파일 시스템 도구
list_tool = ListDirectoryTool(root_dir=working_directory)
write_tool = WriteFileTool(root_dir=working_directory)

# 웹 요청 도구
requests_wrapper = TextRequestsWrapper()
requests_get_tool = RequestsGetTool(requests_wrapper=requests_wrapper, allow_dangerous_requests=True)

# 커스텀 웹 페이지 내용 추출 도구
def fetch_webpage_content(url: str) -> str:
    """웹 페이지의 내용을 가져오고 텍스트만 추출합니다."""
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        
        # 간단한 HTML 태그 제거 (BeautifulSoup 없이)
        content = response.text
        # 기본적인 HTML 태그들 제거
        import re
        content = re.sub(r'<script.*?</script>', '', content, flags=re.DOTALL)
        content = re.sub(r'<style.*?</style>', '', content, flags=re.DOTALL)
        content = re.sub(r'<[^>]+>', '', content)
        content = re.sub(r'\s+', ' ', content).strip()
        
        return f"웹페이지 내용 (URL: {url}):\n{content[:2000]}..."  # 처음 2000자만
    except Exception as e:
        return f"웹페이지 가져오기 실패: {str(e)}"

# Tool 객체로 래핑
fetch_webpage_tool = Tool(
    name="fetch_webpage",
    description=" HTML 태그들을 제거한 웹 페이지의 내용을 가져옵니다. URL을 입력하면 해당 페이지의 텍스트 내용을 반환합니다.",
    func=fetch_webpage_content
)

tools = [list_tool, write_tool, requests_get_tool, fetch_webpage_tool]

# 3. 프롬프트 설정
prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a helpful AI assistant that can interact with the file system and web. You have access to the following tools: {tools}. Use them to answer the user's request. You can fetch web pages, list directories, and write files."),
        MessagesPlaceholder(variable_name="chat_history"),
        ("human", "{input}"),
        MessagesPlaceholder(variable_name="agent_scratchpad"),
    ]
)

# 4. 에이전트 생성
agent = create_tool_calling_agent(llm, tools, prompt)

# 5. AgentExecutor 생성
agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True)

# 6. 에이전트 실행 - 웹 fetch 테스트
#user_request = "네이버 메인 페이지(https://www.naver.com)의 내용을 가져와서 'naver_content.txt' 파일에 저장해줘."
user_request = "https://dacon.io/competitions/official/236527/overview/description 의 내용을 가져와서 요약한 뒤 'dacon_summary.txt' 파일에 저장해줘."
print(f"에이전트에게 요청: {user_request}")

try:
    result = agent_executor.invoke({"input": user_request, "chat_history": [], "tools": tools})
    print("\n--- 에이전트 실행 결과 ---")
    print(result["output"])
except Exception as e:
    print(f"에이전트 실행 중 오류 발생: {e}")
