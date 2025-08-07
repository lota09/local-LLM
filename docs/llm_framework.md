
---

## 📚 참고할만한 로컬 에이전트 프레임워크

- [LangChain Agents](https://python.langchain.com/docs/modules/agents/)
- [AutoGen (Microsoft)](https://github.com/microsoft/autogen)
- [GPT-Engineer](https://github.com/AntonOsika/gpt-engineer)
- [Open Interpreter](https://github.com/KillianLucas/open-interpreter): 로컬에서 bash/python 실행
- [AgentLLaMA](https://github.com/juncongmoo/AgentLLaMA): 로컬용 멀티도구 LLM 프레임워크

---

## ✅ 결론

> 로컬에서 LLM이 도구를 사용하는 시스템을 만들려면,

1. **도구 호출 형식**을 LLM에게 명확히 훈련하거나 프롬프트로 제공하고  
2. **출력을 파싱하여 실제 도구 실행**하는 외부 시스템을 작성해야 합니다.  
3. 학습 기반 도구 사용이 필요하다면, **function-calling을 지원하는 LLM 모델을 선택**하거나 이를 학습시켜야 합니다.


