"""
웹 기반 멀티 세션 AI 에이전트 인터페이스
"""

from flask import Flask, render_template, request, jsonify, session
import uuid
from multi_session_agent import SessionBasedAgent

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'  # 실제 운영에서는 안전한 키 사용

# 글로벌 에이전트 인스턴스 (실제로는 싱글톤 패턴 권장)
ai_agent = SessionBasedAgent()

@app.route('/')
def index():
    """메인 페이지"""
    if 'user_id' not in session:
        session['user_id'] = str(uuid.uuid4())
    
    return render_template('chat.html')

@app.route('/api/new_chat', methods=['POST'])
def new_chat():
    """새 대화 시작"""
    user_id = session.get('user_id')
    title = request.json.get('title', '새 대화')
    
    session_id = ai_agent.create_new_conversation(user_id, title)
    
    return jsonify({
        'success': True,
        'session_id': session_id,
        'title': title
    })

@app.route('/api/chat', methods=['POST'])
def chat():
    """메시지 전송"""
    data = request.json
    session_id = data.get('session_id')
    message = data.get('message')
    
    if not session_id or not message:
        return jsonify({'success': False, 'error': '세션 ID와 메시지가 필요합니다.'})
    
    try:
        response = ai_agent.chat(session_id, message)
        return jsonify({
            'success': True,
            'response': response
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        })

@app.route('/api/conversations')
def get_conversations():
    """사용자의 대화 목록 조회"""
    user_id = session.get('user_id')
    conversations = ai_agent.get_user_conversations(user_id)
    
    return jsonify({
        'success': True,
        'conversations': conversations
    })

@app.route('/api/history/<session_id>')
def get_history(session_id):
    """특정 대화의 히스토리 조회"""
    history = ai_agent.get_conversation_history(session_id)
    
    return jsonify({
        'success': True,
        'history': history
    })

# HTML 템플릿 (templates/chat.html)
CHAT_HTML = '''
<!DOCTYPE html>
<html>
<head>
    <title>AI 에이전트 채팅</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 0; padding: 20px; }
        .container { max-width: 800px; margin: 0 auto; }
        .chat-area { border: 1px solid #ddd; height: 400px; overflow-y: auto; padding: 10px; margin-bottom: 10px; }
        .message { margin-bottom: 10px; }
        .user { text-align: right; color: blue; }
        .ai { text-align: left; color: green; }
        .input-area { display: flex; }
        .input-area input { flex: 1; padding: 10px; }
        .input-area button { padding: 10px 20px; }
        .sessions { margin-bottom: 20px; }
        .session-item { display: inline-block; margin: 5px; padding: 5px 10px; background: #f0f0f0; cursor: pointer; }
        .session-item.active { background: #007bff; color: white; }
    </style>
</head>
<body>
    <div class="container">
        <h1>AI 에이전트 멀티 세션 채팅</h1>
        
        <div class="sessions">
            <button onclick="newChat()">새 대화</button>
            <div id="session-list"></div>
        </div>
        
        <div id="chat-area" class="chat-area"></div>
        
        <div class="input-area">
            <input type="text" id="message-input" placeholder="메시지를 입력하세요..." onkeypress="if(event.key==='Enter') sendMessage()">
            <button onclick="sendMessage()">전송</button>
        </div>
    </div>

    <script>
        let currentSessionId = null;
        
        function newChat() {
            fetch('/api/new_chat', {
                method: 'POST',
                headers: {'Content-Type': 'application/json'},
                body: JSON.stringify({title: `대화 ${new Date().toLocaleTimeString()}`})
            })
            .then(response => response.json())
            .then(data => {
                if (data.success) {
                    currentSessionId = data.session_id;
                    loadConversations();
                    clearChatArea();
                }
            });
        }
        
        function sendMessage() {
            const input = document.getElementById('message-input');
            const message = input.value.trim();
            
            if (!message || !currentSessionId) {
                alert('먼저 새 대화를 시작하거나 기존 대화를 선택하세요.');
                return;
            }
            
            addMessage('user', message);
            input.value = '';
            
            fetch('/api/chat', {
                method: 'POST',
                headers: {'Content-Type': 'application/json'},
                body: JSON.stringify({session_id: currentSessionId, message: message})
            })
            .then(response => response.json())
            .then(data => {
                if (data.success) {
                    addMessage('ai', data.response);
                } else {
                    addMessage('ai', 'Error: ' + data.error);
                }
            });
        }
        
        function addMessage(sender, text) {
            const chatArea = document.getElementById('chat-area');
            const messageDiv = document.createElement('div');
            messageDiv.className = `message ${sender}`;
            messageDiv.innerHTML = `<strong>${sender === 'user' ? '나' : 'AI'}:</strong> ${text}`;
            chatArea.appendChild(messageDiv);
            chatArea.scrollTop = chatArea.scrollHeight;
        }
        
        function clearChatArea() {
            document.getElementById('chat-area').innerHTML = '';
        }
        
        function loadConversations() {
            fetch('/api/conversations')
            .then(response => response.json())
            .then(data => {
                const sessionList = document.getElementById('session-list');
                sessionList.innerHTML = '';
                
                data.conversations.forEach(conv => {
                    const sessionDiv = document.createElement('div');
                    sessionDiv.className = 'session-item';
                    sessionDiv.textContent = conv.title;
                    sessionDiv.onclick = () => selectSession(conv.session_id);
                    sessionList.appendChild(sessionDiv);
                });
            });
        }
        
        function selectSession(sessionId) {
            currentSessionId = sessionId;
            loadHistory(sessionId);
            
            // 활성 세션 표시
            document.querySelectorAll('.session-item').forEach(item => {
                item.classList.remove('active');
            });
            event.target.classList.add('active');
        }
        
        function loadHistory(sessionId) {
            fetch(`/api/history/${sessionId}`)
            .then(response => response.json())
            .then(data => {
                clearChatArea();
                data.history.forEach(msg => {
                    addMessage(msg.role === 'human' ? 'user' : 'ai', msg.content);
                });
            });
        }
        
        // 페이지 로드 시 대화 목록 로드
        window.onload = loadConversations;
    </script>
</body>
</html>
'''

# templates 디렉토리 생성 및 템플릿 파일 생성
import os
templates_dir = 'templates'
if not os.path.exists(templates_dir):
    os.makedirs(templates_dir)

with open(os.path.join(templates_dir, 'chat.html'), 'w', encoding='utf-8') as f:
    f.write(CHAT_HTML)

if __name__ == '__main__':
    print("웹 서버 시작: http://localhost:5000")
    print("여러 브라우저 탭에서 동시에 접속하여 멀티 세션 테스트 가능")
    app.run(debug=True, host='0.0.0.0', port=5000)
