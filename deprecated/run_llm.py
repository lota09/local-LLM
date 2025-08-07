

import asyncio
from openai import AsyncOpenAI

# Ollama API는 OpenAI API와 호환됩니다.
# 따라서 주소만 로컬로 지정해주면 openai 라이브러리를 그대로 사용할 수 있습니다.
client = AsyncOpenAI(
    base_url='http://localhost:11434/v1',
    api_key='ollama',  # Ollama는 키가 필요 없지만, 형식상 아무 문자열이나 넣어줍니다.
)

async def main():
    # 1. 로컬 파일 읽기 (LLM을 제어하는 애플리케이션의 역할)
    file_path = 'test.txt'
    print(f"--- Reading file: {file_path} ---")
    with open(file_path, 'r', encoding='utf-8') as f:
        file_content = f.read()
    print(f"File content:\n{file_content}")
    print("-" * 20)

    # 2. 읽은 파일 내용을 LLM에 전달하여 처리 요청
    print("--- Sending content to Local LLM (llama3) for summarization ---")
    
    # Ollama 서버가 백그라운드에서 실행 중이어야 합니다.
    # (이전에 `ollama run llama3`를 실행했다면 이미 실행 중입니다)
    try:
        chat_completion = await client.chat.completions.create(
            messages=[
                {
                    'role': 'system',
                    'content': 'You are a helpful assistant that summarizes text.',
                },
                {
                    'role': 'user',
                    'content': f"Please summarize the following text in one sentence:\n\n{file_content}",
                }
            ],
            model='llama3', # Ollama에서 실행할 모델 이름
            temperature=0.0, # 항상 동일한 결과를 얻기 위해 0으로 설정
        )
        
        summary = chat_completion.choices[0].message.content
        print(f"LLM's Summary:\n{summary}")

    except Exception as e:
        print(f"An error occurred: {e}")
        print("Please make sure the Ollama server is running.")
        print("You can run it by opening a new terminal and typing: ollama serve")

    print("-" * 20)

if __name__ == "__main__":
    asyncio.run(main())

