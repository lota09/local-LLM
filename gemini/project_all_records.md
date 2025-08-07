# 로컬 LLM 구축 가이드 (for AMD 5 7600, RTX 3080 10GB, 32GB RAM)

## 사용자 요구사항
- 하드웨어: AMD 5 7600, RTX 3080 (VRAM 10GB), RAM 32GB
- 목적: 프롬프트 입출력 자동화를 통한 AI 기반 애플리케이션 개발 (주식투자, 크롤링, AI 비서 등)
- 중점: UI보다 확장성, API 연동 용이성

## 최종 추천 요약

| 구분 | 추천 | 이유 |
| :--- | :--- | :--- |
| **프레임워크** | **Ollama** | 설치가 매우 쉽고, 실행 즉시 **OpenAI와 호환되는 API 서버**를 제공하여 애플리케이션 연동 및 확장에 가장 이상적입니다. GPU 가속도 자동으로 처리합니다. |
| **모델 (택 1 또는 용도별 전환)** | 1. **Llama 3 8B** (범용/영어) | 최신 고성능 모델로, 일반적인 추론, 영어 기반 작업, 아이디어 구상에 가장 적합합니다. 8B(80억 파라미터) 모델은 VRAM에 여유롭게 올라갑니다. |
| | 2. **SOLAR-KO-10.7B** (한국어) | **한국어 기반 애플리케이션**을 만드신다면 필수적인 선택입니다. 한국어 이해 및 생성 능력이 월등히 뛰어납니다. 10.7B 모델도 VRAM 10GB에서 충분히 동작합니다. |
| | 3. **Code Llama 13B** (코딩) | 코드 생성, 분석, 디버깅 등 개발 관련 작업에 특화된 모델입니다. 13B 모델은 VRAM에 다소 빡빡할 수 있으나, 양자화(Quantization) 버전을 사용하면 쾌적하게 사용 가능합니다. |

---

## 설치 및 실행 과정

### 1. 사전 준비 (완료)
- **NVIDIA CUDA Toolkit 설치:** 사용자가 직접 설치 완료.
- **Ollama 설치:** 사용자가 공식 웹사이트에서 다운로드하여 설치 완료.

### 2. Ollama 설치 확인
- 터미널(CLI)에서 `ollama list` 명령을 실행하여 설치를 확인합니다.
- 초기에는 목록이 비어있는 것이 정상입니다.

### 3. 모델 다운로드 및 실행
- **첫 모델로 Llama 3 (8B)를 설치하고 실행합니다.**
  ```bash
  ollama run llama3
  ```
- 위 명령은 모델을 자동으로 다운로드하고, 완료 후 대화형 프롬프트를 실행합니다.
- 테스트 후에는 프롬프트에 `/bye`를 입력하여 종료합니다.

### 4. 모델 저장 경로 확인
- Ollama로 다운로드한 모델은 다음 기본 경로에 저장됩니다.
  - **Windows:** `C:\Users\<사용자이름>\.ollama\models`

---

## API를 이용한 로컬 LLM 제어 (Python)

로컬 LLM의 진정한 강력함은 API를 통해 애플리케이션과 연동하여 자동화를 구축하는 데 있습니다. 다음은 Python을 사용하여 로컬 파일을 읽고 LLM에게 요약을 요청하는 과정입니다.

### 1. 가상 환경 및 의존성 설치

프로젝트의 독립성을 위해 `.venv` 가상 환경 내에 라이브러리를 설치합니다.

**설치 명령어 요약:**
```bash
# 1. Rust 의존성이 없는 Pydantic V1을 먼저 설치 (호환성 문제 해결)
.venv\bin\pip.exe install pydantic==1.10.13

# 2. openai 라이브러리 설치
.venv\bin\pip.exe install openai==1.36.1

# 3. openai와 호환되는 httpx 버전 설치 (호환성 문제 해결)
.venv\bin\pip.exe install httpx==0.27.0
```


### 2. 테스트용 텍스트 파일 생성

LLM에게 분석을 요청할 `test.txt` 파일을 생성합니다.
- **파일명:** `test.txt`
- **내용:** `The quick brown fox jumps over the lazy dog. This is a classic sentence used for testing typewriters and fonts. It contains all the letters of the English alphabet.`

### 3. LLM 제어 스크립트 작성

`test.txt` 파일을 읽어 Ollama API로 전송하고 결과를 출력하는 `run_llm.py` 스크립트를 작성합니다.


### 4. 스크립트 실행 및 성공 확인

별도의 터미널에서 `ollama serve`를 실행하여 서버를 켠 후, 다음 명령으로 스크립트를 실행합니다.

```bash
.venv\bin\python.exe run_llm.py
```

**성공적인 결과:**
```
--- Reading file: test.txt ---
File content:
The quick brown fox jumps over the lazy dog. This is a classic sentence used for testing typewriters and fonts. It contains all the letters of the English alphabet.
--------------------
--- Sending content to Local LLM (llama3) for summarization ---
LLM's Summary:
Here is a summary of the text in one sentence:

The famous sentence "The quick brown fox jumps over the lazy dog" is a well-known example used to test typing and font capabilities, as it includes every letter of the English alphabet.
--------------------
```
이 성공은 로컬 LLM을 단순한 챗봇이 아닌, **애플리케이션의 두뇌로 활용**하여 원하는 모든 작업을 자동화할 수 있는 기반을 마련했음을 의미합니다.

---

## 진행 상황 요약 (2025년 7월 30일)

*   **Ollama 서버 문제 해결:** `ollama serve` 명령 오류(`Error: listen tcp 127.0.0.1:11434: bind: Only one usage of each socket address...`) 발생. PID 16644가 포트를 점유하고 있었으나, `ollama` 자체 프로세스로 확인되어 종료 불필요.
*   **한국어 특화 LLM 탐색 및 테스트:**
    *   `SOLAR-KO-10.7B` 모델의 한국어 성능이 기대 이하임을 확인.
    *   `EEVE-Korean` (`lancard/korean-yanolja-eeve`) 모델 설치 및 테스트 결과, 한국어 구사 및 이해 능력이 뛰어남을 확인.
    *   `Llama 3 Korean Bllossom 8B` (`timHan/llama3korean8B4QKM`) 모델 설치 및 테스트 결과, `EEVE-Korean`보다 경량화되어 더 빠르게 응답하며 한국어 구사 능력이 뛰어남을 확인.
*   **LLM의 한계점 및 에이전트 시스템의 필요성 인지:** LLM은 기본적으로 환경 인식 능력 및 외부 도구(파일 시스템, 웹) 접근 능력이 없으며, 이를 위해서는 '에이전트 시스템' 구축이 필수적임을 재확인.
*   **Open Interpreter 설치 시도 및 문제 해결:**
    *   `pip install open-interpreter` 명령으로 설치 시도 중 `tiktoken` 라이브러리 빌드 시 `PyO3`와 Python 3.13 버전 간의 호환성 문제 발생.
    *   환경 변수 `PYO3_USE_ABI3_FORWARD_COMPATIBILITY=1` 설정을 통해 우회 시도했으나, 셸 환경 차이로 인해 실패.
    *   임시 배치 파일(`temp_install_script.bat`)을 생성하여 환경 변수 설정 후 설치를 재시도하여 **성공적으로 `open-interpreter` 설치 완료.**
*   **Open Interpreter를 통한 LLM 요약 기능 구현 시도 및 문제 발생:**
    *   `run_open_interpreter_autonomous.py` 스크립트 작성: `how_llm_works.md` 파일의 내용을 `timHan/llama3korean8B4QKM` 모델에게 요약 요청하는 스크립트.
    *   초기 실행 시 `requests.exceptions.JSONDecodeError` 발생.
    *   `interpreter.llm.model` 설정에서 `ollama/` 접두사 제거 후 재시도했으나, `litellm.exceptions.BadRequestError` 발생.
    *   `litellm`이 Ollama 모델을 인식하도록 `ollama/` 접두사를 다시 추가하고, `interpreter.llm.api_key = "ollama"` 설정 추가 후 재시도했으나, 여전히 `requests.exceptions.JSONDecodeError` 발생.
    *   Ollama API에 대한 직접 `requests` 호출(`test_ollama_api.py`) 결과, Ollama 서버와 모델 자체는 정상 작동함을 확인.
    *   결론적으로, `Open Interpreter` (특히 `litellm` 통합)와 Python 3.13 버전 간의 호환성 문제로 추정.
    *   **Python 3.13과의 호환성 문제로 인해 Python 3.12.10을 설치하고 새로운 가상 환경(`.venv`)을 생성 및 패키지 설치 완료.**
        *   기존 `.venv` 가상 환경 삭제 및 `requirements.txt`에 패키지 정보 백업.
        *   Python 3.12.10 설치 시 전역 `PATH`에 추가하지 않음.
        *   다음 명령을 사용하여 `.venv` 가상 환경 생성 및 패키지 설치:
            ```bash
            C:\Users\lota\AppData\Local\Programs\Python\Python312\python.exe -m venv .venv
            .venv\Scripts\activate
            pip install open-interpreter
            # 필요한 다른 패키지들도 설치 (예: pip install openai)
            ```
    *   `run_open_interpreter_autonomous.py` 스크립트에서 `interpreter.llm.model`을 `ollama/llama3:latest`로 변경하고 `interpreter.chat()` 호출에 `stream=False`를 추가하여 재시도했으나, 여전히 `requests.exceptions.JSONDecodeError: Extra data: line 1 column 5 (char 4)` 오류 발생.
    *   `litellm`을 최신 버전으로 강제 업데이트(`pip install --upgrade litellm`)했으나, 이미 최신 버전으로 확인됨.

## 향후 계획 (업데이트)

로컬 LLM의 활용도를 높이기 위해 다음 핵심 기능을 갖춘 '에이전트 시스템' 구축을 진행할 예정입니다. (LLM 에이전트에 대한 상세 내용은 `how_llm_works.md` 참조)
1.  **파일 시스템 접근 및 활용:** PDF, 이미지 파일 분석 등 다양한 파일 형식 처리 능력 포함.
2.  **세션 간 기억 유지:** 프롬프트 규칙, 대화 내용 등 지속적인 정보 유지.
3.  **새로운 정보 학습:** RAG(Retrieval-Augmented Generation) 방식을 통한 사용자 정의 정보 학습.

이러한 목표 달성을 위해, 직접 에이전트를 구현하기보다는 기존 오픈소스 LLM 에이전트 프레임워크를 연구하고 활용하는 방향으로 진행합니다. 첫 단계로, 더 쉽게 시작할 수 있는 **Open Interpreter**를 탐색하고 익숙해진 후, 필요에 따라 LangChain Agents와 같은 다른 프레임워크를 고려할 예정입니다.

*   **Open Interpreter 호환성 문제 해결:**
    *   현재 `Open Interpreter` (특히 `litellm` 통합)와 Ollama 간의 `JSONDecodeError` 문제 해결에 집중.
    *   `Open Interpreter` 또는 `litellm`의 GitHub 저장소에서 이 특정 오류 메시지와 관련된 최신 논의나 해결책을 추가로 탐색.
    *   Ollama의 응답이 JSON 형식을 엄격하게 따르지 않거나, `litellm`이 스트리밍 응답을 처리하는 방식에 문제가 있을 가능성 조사.

## 진행 상황 요약 (2025년 7월 31일)

### Langchain을 이용한 LLM 요약 기능 구현 시도 (how_llm_works.md)

*   **목표:** Langchain 에이전트와 Ollama (timHan/llama3korean8B4QKM:latest)를 사용하여 `how_llm_works.md` 파일 내용을 요약.
*   **초기 접근 (실패):** LLM이 직접 파일 시스템에 접근할 수 없다는 점을 간과하고, 스크립트에서 직접 파일을 읽어 LLM에 전달하려 시도.
*   **에이전트 시스템으로 전환:** 사용자 피드백에 따라 Langchain 에이전트(ReAct)를 활용하여 LLM이 외부 도구(파일 읽기)와 상호작용하도록 방향 전환.
*   **주요 문제점 및 해결 시도:**
    *   **의존성 설치:** `langchain`, `ollama`, `langchain-community`, `langchain-ollama`를 가상 환경에 설치.
    *   **경로 문제 (`SyntaxError`):** Windows 경로의 백슬래시(`\`) 문제로 `SyntaxError` 발생. 프롬프트 내 경로를 raw string(`r"..."`)으로 변경하여 해결.
    *   **모듈 임포트 문제 (`NotFoundError`, `NameError`):** `langchain_community.llms.Ollama` 및 `langchain_core.prompts.MessagesPlaceholder` 임포트 누락 또는 잘못된 임포트 경로 문제 발생. 올바른 임포트 경로로 수정하고 `OllamaLLM`으로 변경.
    *   **프롬프트 변수 누락 (`ValueError: Prompt missing required variables`):** `create_react_agent`가 `tools`, `tool_names`, `agent_scratchpad` 변수를 프롬프트에 기대함. `MessagesPlaceholder`를 사용하고, `tools`와 `tool_names`를 시스템 메시지에 포함하도록 프롬프트 구조를 여러 차례 수정.
    *   **LLM의 ReAct 패턴 미준수 (`Output parsing error`, `Invalid Format`):):** LLM이 `Action` 및 `Action Input`을 Langchain 에이전트가 예상하는 엄격한 ReAct 형식(예: `Action: tool_name`, `Action Input: "file_path"`)으로 생성하지 못하고 자연어 문구를 출력하는 문제 발생.
        *   프롬프트에 ReAct 패턴 및 `read_file` 도구 사용에 대한 명시적인 예시를 추가하여 LLM을 유도하려 시도.
        *   `Action Input`에 `r""`가 포함되는 문제 발생. `ReadFileTool`은 순수한 파일 경로 문자열을 기대하므로, 프롬프트 예시에서 `r` 접두사를 제거하는 시도 중.
*   **현재 상태:** `read_file` 도구의 `Action Input` 형식 문제로 인해 에이전트가 파일 읽기 도구를 성공적으로 사용하지 못하고 있음. LLM이 프롬프트의 예시를 너무 문자 그대로 해석하여 `Action Input`에 `r` 접두사를 포함하고 있음.

### 다음 단계

*   `read_file` 도구의 `Action Input`이 *단순한 파일 경로 문자열*이어야 함을 LLM에게 더욱 명확하게 지시하도록 프롬프트 예시를 수정.
*   수정된 스크립트를 실행하여 에이전트가 `read_file` 도구를 올바르게 사용하고 내용을 요약하는지 확인.

---

## 진행 상황 요약 (2025년 8월 1일 금요일)

*   **Langchain 에이전트와 Ollama LLM 연동 재시도:**
    *   **목표:** Langchain 에이전트가 Ollama LLM을 통해 파일 시스템 접근과 같은 외부 도구를 사용하도록 구현.
    *   **`create_tool_calling_agent` 성공:**
        *   `langchain_ollama`에서 `ChatOllama`를 올바르게 임포트하여 `create_tool_calling_agent`와 함께 사용함으로써 Ollama LLM의 함수 호출(tool calling) 기능이 성공적으로 활성화되었습니다.
        *   `agent_executor.invoke` 호출 시 `tools` 변수를 명시적으로 전달하여 프롬프트 템플릿 오류를 해결하고 에이전트가 정상적으로 동작하도록 했습니다.
    *   **LLM 모델별 테스트 결과:**
        *   `mistral:7b`: 한국어 구사 능력 부족 (LLM이 사용자에게 구글 번역기 사용 요청).
        *   `deepseek` 계열: 도구 기능을 지원하지 않음.
        *   `llama3.1`: 준수한 도구 사용 능력을 보였으나, 도구 출력 연결에 어려움.
        *   `qwen3:8b`: **뛰어난 도구 사용 추론 능력**을 보임. 시스템 프롬프트의 명시적인 지시 없이도 `list_directory`의 출력을 `write_file`의 입력으로 정확하게 연결하여 파일 목록을 성공적으로 작성함.
        *   **결론:** `qwen3:8b` 모델이 도구 사용 시 가장 적합한 것으로 판단됨.
*   **Langchain 내장 파일 시스템 도구 (`ListDirectoryTool`, `WriteFileTool`) 테스트 성공:**
    *   `agent_filesystem.py` 스크립트를 통해 `ListDirectoryTool`과 `WriteFileTool`을 사용하여 현재 디렉토리의 파일 목록을 가져오고, 이를 `file_list.txt` 파일에 성공적으로 작성했습니다.
    *   `Tool` 객체로 명시적으로 래핑하지 않고 `ListDirectoryTool` 및 `WriteFileTool` 객체 자체를 `tools` 리스트에 전달하는 방식이 `create_tool_calling_agent`와 호환됨을 확인했습니다.

## 진행 상황 요약 (2025년 8월 2일 토요일)

*   **웹 검색 및 웹 fetch 도구 구현 성공:**
    *   **목표:** LLM 에이전트가 외부 웹 리소스에 접근하고 정보를 가져오는 기능 구현.
    *   **구현 완료:**
        *   `langchain_community.tools.requests.tool.RequestsGetTool`을 활용한 HTTP 요청 기능 추가.
        *   `TextRequestsWrapper`와 `allow_dangerous_requests=True` 설정으로 보안 제약 해결.
        *   커스텀 `fetch_webpage` 도구 개발: HTML 태그 제거 및 텍스트만 추출하는 기능 구현.
        *   정규표현식을 활용한 기본적인 HTML 정리 기능 (script, style 태그 제거).
    *   **테스트 성공:**
        *   네이버 메인 페이지(`https://www.naver.com`) 접속 및 내용 추출 성공.
        *   웹 콘텐츠를 `naver_content.txt` 파일로 저장하는 전체 워크플로우 검증 완료.
        *   `qwen3:8b` 모델이 `fetch_webpage` → `write_file` 도구 체인을 자동으로 연결하여 실행.

*   **Langchain 기본 도구 vs 커스텀 도구 비교 검증:**
    *   **목표:** 이전에 문제가 있었던 파일 읽기 기능을 재검토하여 모델 vs 도구 문제 원인 분석.
    *   **검증 완료:**
        *   `langchain_community.tools.file_management.ReadFileTool`: **완벽 작동** ✅
        *   커스텀 `file_reader` 도구: **완벽 작동** ✅
        *   **결론:** 이전 문제는 모델 선택이 원인 (`mistral:7b`, `deepseek` 등의 도구 호출 능력 부족)
    *   **모델별 도구 호출 성능 재확인:**
        *   `qwen3:8b`: 뛰어난 도구 체이닝 및 추론 능력 확인
        *   `llama3.1`: 준수한 도구 사용 능력 확인
        *   **권장사항:** Langchain 기본 도구 사용 (유지보수, 보안, 호환성 이점)
        
*   **qwen3:8b 모델 종합 도구 사용 능력 평가 완료:**
    *   **목표:** 5가지 도구를 활용한 복합 작업 수행 능력 및 자율적 도구 선택 능력 평가.
    *   **테스트 시나리오:** 
        *   `urls_for_basictools_test.txt` 파일에서 URL 읽기 → 웹페이지 내용 가져오기 → 요약 → `url_summary.md` 저장
        *   **평가 포인트:** 힌트 없이 적절한 도구 선택 및 논리적 체이닝 수행
    *   **결과 (A+ 등급):**
        *   **도구 사용 순서:** `list_directory` → `read_file` → `fetch_webpage` → `write_file` (완벽한 4단계 체이닝)
        *   **자율적 판단:** 시스템/사용자 프롬프트 힌트 없이도 작업 흐름 완벽 이해
        *   **적응적 선택:** `fetch_webpage` 도구 선택 (요약 작업에 더 적합한 텍스트 추출 도구)
        *   **고품질 출력:** 구조화된 마크다운 형식의 전문적인 요약 생성
        *   **완전 자동화:** 수동 개입 없이 전체 워크플로우 완료
    *   **핵심 역량 확인:**
        *   ✅ **도구 체이닝 능력:** 복수 도구 연계 사용
        *   ✅ **컨텍스트 이해:** 암시적 지시사항 파악
        *   ✅ **적응적 추론:** 상황별 최적 도구 선택
        *   ✅ **자율적 실행:** 최소 감독으로 복잡한 작업 완수

## 향후 계획 (업데이트)

*   **실용적 AI 에이전트 개발:** 검증된 도구 체이닝 능력을 바탕으로 실제 업무 자동화 에이전트 구현 예정.
*   **검색 엔진 API 연동:** Google Search API, DuckDuckGo 등 실제 검색 기능 구현 예정.
*   **BeautifulSoup 통합:** 보다 정교한 HTML 파싱 및 특정 요소 추출 기능 추가 예정.
*   **로컬 LLM 간 A2A (Agent2Agent) 통신 시도:** `qwen3:8b` 모델을 오케스트레이터로, `ollama` 파이썬 클라이언트를 통해 `timHan/llama3korean8B4QM:latest` 모델을 호출하는 커스텀 번역 도구를 구현하여 간접적인 A2A를 시도할 예정.
*   **도구 라이브러리 정리:** 검증된 도구들을 모듈화하여 재사용 가능한 도구 라이브러리 구축.
*   **성능 최적화:** 도구 선택 알고리즘 및 에이전트 응답 시간 개선.