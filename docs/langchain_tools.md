# LangChain 내장 도구 (Tools) 및 툴킷 (Toolkits)

LangChain은 매우 광범위한 내장 도구(Tool)와 툴킷(Toolkit) 생태계를 가지고 있으며, 대부분 `langchain-community` 패키지를 통해 제공됩니다. 주요 카테고리별 도구는 다음과 같습니다.

### 1. 검색 (Search)
- **DuckDuckGoSearchRun**: 덕덕고(DuckDuckGo) 웹 검색을 실행합니다.
- **GoogleSearchRun**: 구글 검색을 실행합니다. (API 키 필요)
- **WikipediaQueryRun**: 위키피디아에서 특정 쿼리로 검색하고 결과를 요약합니다.
- **ArxivQueryRun**: ArXiv 논문 검색 사이트에서 정보를 가져옵니다.
- **PubMedQueryRun**: PubMed 의학 논문 데이터베이스를 검색합니다.

### 2. API 연동 (API Integration)
- **Requests Tools**: `requests` 라이브러리를 사용하여 GET, POST, PUT, DELETE 등 HTTP 요청을 보낼 수 있는 도구들입니다.
- **OpenWeatherMapQueryRun**: 특정 지역의 날씨 정보를 가져옵니다. (API 키 필요)
- **ZapierNLAWrapper**: Zapier의 Natural Language Actions API와 연동하여 수천 개의 다른 앱(Gmail, Slack, Google Calendar 등)을 제어할 수 있습니다.

### 3. 데이터베이스 (Databases)
- **SQLDatabaseToolkit**: SQLAlchemy와 호환되는 모든 종류의 SQL 데이터베이스(SQLite, PostgreSQL, MySQL, MSSQL 등)에 대해 자연어 쿼리를 실행하고, 스키마를 확인하고, 쿼리 문법을 검사하는 기능들을 포함하는 툴킷입니다.
- **VectorStoreQATool**: 특정 벡터 저장소(Vector Store)에 대해 질문-답변(QA)을 수행하는 도구입니다.

### 4. 코드 및 시스템 실행 (Code & System Execution)
- **PythonREPLTool**: Python 인터프리터(REPL) 환경에서 코드를 직접 실행하고 결과를 반환합니다. 매우 강력하지만 보안에 유의해야 합니다.
- **ShellTool** (또는 `BashProcess`): 운영 체제의 셸(bash, cmd) 명령어를 실행합니다. 파일 시스템 조작, 프로그램 실행 등 다양한 작업이 가능하지만 역시 보안 위험이 높습니다.
- **SceneXplainTool**: 이미지에 대한 상세한 텍스트 설명을 생성합니다.

### 5. 파일 시스템 (File System)
- **ReadFileTool**: 파일의 내용을 읽습니다.
- **WriteFileTool**: 파일에 내용을 씁니다.
- **ListDirectoryTool**: 특정 디렉터리의 파일 및 폴더 목록을 보여줍니다.

### 6. 생산성 및 기타 (Productivity & Others)
- **Google Drive Toolkit**: 구글 드라이브에서 파일을 검색하고, 문서를 생성하고, 요약하는 등의 작업을 수행합니다.
- **Office365 Toolkit**: Microsoft Office 365와 연동하여 이메일, 캘린더, 파일 등을 관리합니다.
- **HumanInputRun**: 에이전트가 작업을 수행하다가 스스로 해결할 수 없는 문제에 부딪혔을 때, 사람에게 직접 질문하고 입력을 기다리는 도구입니다.

이 외에도 GitHub, Jira, Wolfram Alpha 등 수많은 서비스와 연동할 수 있는 도구들이 계속해서 추가되고 있습니다.