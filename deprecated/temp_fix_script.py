import asyncio
from openai import AsyncOpenAI

client = AsyncOpenAI(
    base_url='http://localhost:11434/v1',
    api_key='ollama',
)

async def main():
    with open(r'C:\Users\lota\Documents\SourceCodes\vscode\LLM\brick_breaker.py', 'r', encoding='utf-8') as f:
        code_content = f.read()
    
    prompt = f'''다음 파이썬 벽돌깨기 게임 코드에는 문제가 있습니다. 게임이 시작되자마자 공이 패들을 지나쳐 게임이 종료됩니다. 이 문제를 해결하고 수정된 파이썬 코드만 반환해주세요. 설명이나 추가 텍스트 없이 코드만 제공해주세요.\n\n```python\n{code_content}\n```\n'''
    chat_completion = await client.chat.completions.create(
        messages=[
            {'role': 'system', 'content': '당신은 파이썬 코드 수정 전문가 AI 어시스턴트입니다. 문제가 있는 파이썬 코드를 받으면, 추가 설명 없이 수정된 파이썬 코드만 반환해야 합니다.'},
            {'role': 'user', 'content': prompt}
        ],
        model='solar:10.7b',
        temperature=0.0,
    )
    corrected_code = chat_completion.choices[0].message.content
    print(corrected_code)

if __name__ == '__main__':
    asyncio.run(main())