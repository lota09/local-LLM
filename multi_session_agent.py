"""
세션 기반 AI 에이전트 - Langchain과 세션 관리 통합
"""

import os
from typing import List, Dict
from langchain_ollama import ChatOllama
from langchain.agents import AgentExecutor, create_tool_calling_agent
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_community.tools.file_management import ListDirectoryTool, WriteFileTool, ReadFileTool
from langchain_core.messages import HumanMessage, AIMessage
from chat_session_manager import ChatSessionManager

class SessionBasedAgent:
    def __init__(self, model_name: str = "qwen3:8b"):
        self.llm = ChatOllama(model=model_name, temperature=0)
        self.session_manager = ChatSessionManager()
        self.setup_tools()
        self.setup_agent()
    
    def setup_tools(self):
        """도구 설정"""
        working_directory = os.getcwd()
        self.tools = [
            ListDirectoryTool(root_dir=working_directory),
            WriteFileTool(root_dir=working_directory),
            ReadFileTool(root_dir=working_directory)
        ]
    
    def setup_agent(self):
        """에이전트 설정"""
        self.prompt = ChatPromptTemplate.from_messages([
            ("system", """당신은 도움이 되는 AI 어시스턴트입니다. 
            
사용 가능한 도구: {tools}

이전 대화 내용을 참고하여 연속성 있는 대화를 진행하세요."""),
            MessagesPlaceholder(variable_name="chat_history"),
            ("human", "{input}"),
            MessagesPlaceholder(variable_name="agent_scratchpad"),
        ])
        
        agent = create_tool_calling_agent(self.llm, self.tools, self.prompt)
        self.agent_executor = AgentExecutor(agent=agent, tools=self.tools, verbose=True)
    
    def create_new_conversation(self, user_id: str, title: str = None) -> str:
        """새 대화 시작"""
        return self.session_manager.create_session(user_id, title)
    
    def chat(self, session_id: str, user_input: str) -> str:
        """세션 기반 대화"""
        # 1. 기존 대화 히스토리 로드
        chat_history = self._load_chat_history(session_id)
        
        # 2. 사용자 메시지 저장
        self.session_manager.add_message(session_id, "human", user_input)
        
        # 3. AI 응답 생성
        try:
            result = self.agent_executor.invoke({
                "input": user_input,
                "chat_history": chat_history,
                "tools": self.tools
            })
            response = result["output"]
            
            # 4. AI 응답 저장
            self.session_manager.add_message(session_id, "assistant", response)
            
            return response
            
        except Exception as e:
            error_msg = f"죄송합니다. 처리 중 오류가 발생했습니다: {str(e)}"
            self.session_manager.add_message(session_id, "assistant", error_msg)
            return error_msg
    
    def _load_chat_history(self, session_id: str) -> List:
        """세션의 대화 히스토리를 Langchain 형식으로 변환"""
        messages = self.session_manager.get_chat_history(session_id, limit=20)  # 최근 20개
        
        chat_history = []
        for msg in messages:
            if msg['role'] == 'human':
                chat_history.append(HumanMessage(content=msg['content']))
            elif msg['role'] == 'assistant':
                chat_history.append(AIMessage(content=msg['content']))
        
        return chat_history
    
    def get_user_conversations(self, user_id: str) -> List[Dict]:
        """사용자의 모든 대화 세션 조회"""
        return self.session_manager.get_user_sessions(user_id)
    
    def get_conversation_history(self, session_id: str) -> List[Dict]:
        """특정 대화의 히스토리 조회"""
        return self.session_manager.get_chat_history(session_id)


# 사용 예시 및 테스트
if __name__ == "__main__":
    # 에이전트 초기화
    agent = SessionBasedAgent()
    
    print("=== 멀티 세션 AI 에이전트 테스트 ===")
    
    # 사용자 1의 대화
    user1_id = "developer_kim"
    session1 = agent.create_new_conversation(user1_id, "파일 관리 도움")
    
    print(f"\n[세션 1] 사용자: {user1_id}")
    response1 = agent.chat(session1, "현재 디렉터리의 파일 목록을 보여주세요.")
    print(f"AI: {response1}")
    
    response2 = agent.chat(session1, "그 중에 .py 파일들만 따로 정리해주세요.")
    print(f"AI: {response2}")
    
    # 사용자 2의 대화 (다른 세션)
    user2_id = "manager_lee"  
    session2 = agent.create_new_conversation(user2_id, "프로젝트 문의")
    
    print(f"\n[세션 2] 사용자: {user2_id}")
    response3 = agent.chat(session2, "안녕하세요. 프로젝트 상황을 알고 싶습니다.")
    print(f"AI: {response3}")
    
    # 첫 번째 사용자가 다시 대화 (컨텍스트 유지 확인)
    print(f"\n[세션 1 재개] 사용자: {user1_id}")
    response4 = agent.chat(session1, "앞서 말한 파일들을 'python_files.txt'에 저장해주세요.")
    print(f"AI: {response4}")
    
    # 세션 목록 조회
    print(f"\n{user1_id}의 대화 세션들:")
    for session in agent.get_user_conversations(user1_id):
        print(f"- {session['title']} ({session['session_id'][:8]}...)")
