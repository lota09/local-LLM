from interpreter import interpreter
import os

# Open Interpreter 설정
# 모델을 timHan/llama3korean8B4QKM 로 지정합니다.
# Ollama를 사용하고 있으므로 api_base를 Ollama의 기본 API 주소로 설정합니다.
interpreter.llm.model = "ollama/llama3:latest"
interpreter.llm.api_base = "http://localhost:11434/v1" # Ollama 기본 API 주소
interpreter.llm.api_key = "ollama"
interpreter.llm.response_format = {"type": "json_object"}

# Open Interpreter가 파일 시스템에 접근할 수 있도록 작업 디렉토리를 설정합니다.
# 현재 스크립트가 실행되는 디렉토리를 기준으로 합니다.
# 이 설정이 없으면 Open Interpreter는 기본적으로 제한된 환경에서 작동합니다.
# os.getcwd()는 현재 작업 디렉토리를 반환합니다.
interpreter.working_directory = os.getcwd()

# LLM에게 전달할 자연어 프롬프트 (상대 경로 포함)
# Open Interpreter가 이 프롬프트를 해석하여 read_file 도구를 사용하도록 유도합니다.
user_prompt = "how_llm_works.md 의 내용을 요약해줘"

print(f"Sending prompt to Open Interpreter: \"{user_prompt}\"")
print(f"Using LLM: {interpreter.llm.model}")
print(f"Working directory for Open Interpreter: {interpreter.working_directory}\n")

# Open Interpreter를 통해 LLM에게 요청
# LLM이 스스로 도구를 사용하여 파일 내용을 읽고 요약하도록 합니다.
response = interpreter.chat(user_prompt, stream=False)

print("\n--- LLM's Summary (via Open Interpreter) ---")
print(response)
print("------------------------------------------")
