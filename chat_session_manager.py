"""
멀티 대화 플랫폼을 위한 세션 관리 시스템

상용 LLM 서비스처럼 여러 대화 세션을 관리하는 방법:
1. 각 대화에 고유 session_id 할당
2. 대화 히스토리를 데이터베이스에 저장
3. 요청 시 session_id로 컨텍스트 로드
"""

import json
import sqlite3
import uuid
from datetime import datetime
from typing import List, Dict, Optional

class ChatSessionManager:
    def __init__(self, db_path: str = "chat_sessions.db"):
        self.db_path = db_path
        self.init_database()
    
    def init_database(self):
        """데이터베이스 테이블 초기화"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS chat_sessions (
                session_id TEXT PRIMARY KEY,
                user_id TEXT,
                title TEXT,
                created_at TIMESTAMP,
                updated_at TIMESTAMP,
                metadata TEXT
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS chat_messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                session_id TEXT,
                role TEXT,  -- 'human', 'assistant', 'system'
                content TEXT,
                timestamp TIMESTAMP,
                metadata TEXT,
                FOREIGN KEY (session_id) REFERENCES chat_sessions (session_id)
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def create_session(self, user_id: str, title: str = None) -> str:
        """새 대화 세션 생성"""
        session_id = str(uuid.uuid4())
        now = datetime.now()
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO chat_sessions (session_id, user_id, title, created_at, updated_at)
            VALUES (?, ?, ?, ?, ?)
        ''', (session_id, user_id, title or f"대화 {session_id[:8]}", now, now))
        
        conn.commit()
        conn.close()
        
        return session_id
    
    def add_message(self, session_id: str, role: str, content: str, metadata: Dict = None):
        """메시지 추가"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO chat_messages (session_id, role, content, timestamp, metadata)
            VALUES (?, ?, ?, ?, ?)
        ''', (session_id, role, content, datetime.now(), json.dumps(metadata or {})))
        
        # 세션 업데이트 시간 갱신
        cursor.execute('''
            UPDATE chat_sessions SET updated_at = ? WHERE session_id = ?
        ''', (datetime.now(), session_id))
        
        conn.commit()
        conn.close()
    
    def get_chat_history(self, session_id: str, limit: int = 50) -> List[Dict]:
        """대화 히스토리 조회"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT role, content, timestamp, metadata 
            FROM chat_messages 
            WHERE session_id = ? 
            ORDER BY timestamp DESC 
            LIMIT ?
        ''', (session_id, limit))
        
        messages = []
        for row in cursor.fetchall():
            messages.append({
                'role': row[0],
                'content': row[1],
                'timestamp': row[2],
                'metadata': json.loads(row[3]) if row[3] else {}
            })
        
        conn.close()
        return list(reversed(messages))  # 시간순 정렬
    
    def get_user_sessions(self, user_id: str) -> List[Dict]:
        """사용자의 모든 세션 조회"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT session_id, title, created_at, updated_at
            FROM chat_sessions 
            WHERE user_id = ? 
            ORDER BY updated_at DESC
        ''', (user_id,))
        
        sessions = []
        for row in cursor.fetchall():
            sessions.append({
                'session_id': row[0],
                'title': row[1],
                'created_at': row[2],
                'updated_at': row[3]
            })
        
        conn.close()
        return sessions

# 사용 예시
if __name__ == "__main__":
    # 세션 매니저 초기화
    session_manager = ChatSessionManager()
    
    # 새 대화 세션 생성
    session_id = session_manager.create_session("user123", "AI 에이전트 개발 상담")
    print(f"새 세션 생성: {session_id}")
    
    # 메시지 추가
    session_manager.add_message(session_id, "human", "안녕하세요. AI 에이전트 개발에 대해 문의드립니다.")
    session_manager.add_message(session_id, "assistant", "안녕하세요! AI 에이전트 개발에 대해 도움을 드리겠습니다. 어떤 부분이 궁금하신가요?")
    
    # 대화 히스토리 조회
    history = session_manager.get_chat_history(session_id)
    for msg in history:
        print(f"[{msg['role']}] {msg['content']}")
