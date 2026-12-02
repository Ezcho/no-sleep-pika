Source: https://no-sleep-pika.online/guide/ko/parallel-ai-agents-git-worktree/
Language: ko

MAC GUIDE · 2026-11-24

# AI 에이전트 둘이 같은 파일을 고치면? 작업 폴더부터 나누세요

AI에게 동시에 일을 맡길 때는 작업 폴더도 나누세요. Git worktree로 변경 사항이 섞이지 않게 작업하고, 결과를 검토한 뒤 합치는 방법을 설명합니다.

## 한 폴더에서 둘이 일하면 생기는 문제

한 AI에게 화면 수정을, 다른 AI에게 테스트 작성을 맡겼다고 해볼게요. 둘 다 같은 폴더를 쓰면 같은 파일을 보고 고칩니다. 브랜치 이름을 두 개 만드는 것만으로 그 폴더 속 파일까지 두 벌이 되지는 않습니다. 그곳에서 브랜치를 바꾸면 다른 AI가 작업 중인 파일도 바뀝니다.

브랜치는 변경을 쌓아 가는 작업 갈래입니다. Git worktree는 같은 저장소에 연결된 작업 폴더를 추가하는 기능입니다. 변경 이력은 공유하면서, 폴더마다 별도 브랜치와 파일을 둘 수 있습니다. 진행 중인 작업을 나누는 데 도움이 되지만, 나중에 합칠 때 충돌이 없다는 뜻은 아닙니다.

- 1 폴더 나누기

- 2 작업 맡기기

- 3 변경 검토하기

- 4 하나씩 합치기

## 먼저 출발점을 확인하세요

기존 Git 프로젝트 폴더에서 아래 명령부터 실행하세요. 커밋은 변경 내용을 Git에 기록한 것입니다. 이 예시는 커밋이 하나 이상 있어야 합니다. HEAD는 현재 커밋된 출발점을 가리킵니다. 결과가 비어 있으면 Git이 확인하는 변경 파일과 미추적 파일이 없다는 뜻입니다. Git에서 제외한 파일은 남아 있을 수 있습니다.

목록에 파일이 나오면 먼저 내용을 확인하세요. 필요한 변경만 검토해서 커밋하거나, 이미 커밋된 출발점을 선택해야 합니다. 폴더 전체를 무작정 추가하면 비밀키나 관련 없는 작업까지 섞일 수 있습니다. 새 작업 폴더에는 아직 커밋하지 않은 변경이 복사되지 않습니다. HEAD가 가리키는 커밋에서 시작합니다.

```
git status --short
```

## 작업 폴더를 두 개 만드세요

아래 두 명령을 원래 프로젝트 폴더에서 실행하면 ai-ui, ai-tests 브랜치와 작업 폴더가 생깁니다. 새 폴더는 현재 프로젝트 폴더의 옆에 만들어집니다. 브랜치 이름과 경로가 이미 사용 중이면 다른 이름을 고르세요. 기존 폴더를 덮어쓰거나 지울 필요는 없습니다.

변경 이력을 공유해도 설치한 라이브러리나 Git에서 제외한 .env 파일, 로컬 설정이 모두 복사되지는 않습니다. 프로젝트 안내에 따라 필요한 항목을 준비하고, 비밀키는 작업에 필요한 것만 제공하세요. 개발 서버를 두 개 띄운다면 포트도 나누세요. worktree는 보안 격리 공간이 아니므로, 권한이 있는 도구는 다른 폴더에도 접근할 수 있습니다.

```
git worktree add -b ai-ui ../project-ai-ui HEAD
git worktree add -b ai-tests ../project-ai-tests HEAD
```

## 에이전트마다 폴더와 담당 범위를 정하세요

한 에이전트는 project-ai-ui에서, 다른 에이전트는 project-ai-tests에서 시작하세요. 각각 정확한 절대 경로와 좁은 작업 범위를 알려주세요. 예를 들어 “화면 컴포넌트만 수정”과 “기존 동작의 테스트 추가, 앱 코드는 수정하지 않기”처럼 나눌 수 있습니다.

의존성 목록이나 잠금 파일처럼 함께 건드리기 쉬운 파일은 담당자를 정하세요. 같은 파일을 꼭 수정해야 한다면 순서대로 작업하는 편이 낫습니다. 완료 보고에는 바꾼 파일, 실행한 검사, 남은 일을 적게 하면 검토하기 쉽습니다.

## 각각 검토하고 하나씩 합치세요

각 작업 폴더에서 아래 세 명령을 실행하세요. status는 변경 파일과 새로 생긴 미추적 파일을 보여줍니다. git diff는 아직 커밋 대상으로 올리지 않은 기존 파일의 변경을, git diff --cached는 커밋 대상으로 올린 변경을 보여줍니다. 새 미추적 파일은 이 diff에 나오지 않으니 직접 열어 확인하세요.

프로젝트에 필요한 검사를 실행하고, 의도한 변경만 해당 폴더의 브랜치에 커밋하세요. 원래 프로젝트로 돌아온 뒤에는 합칠 대상 브랜치에서 결과를 하나씩 검토하고 반영합니다. worktree가 자동으로 합쳐주지는 않습니다. 겹친 수정은 직접 해결하고, 합쳐진 결과를 확인한 뒤 다음 브랜치를 반영하세요.

```
git status --short
git diff
git diff --cached
```

## 오래 걸리는 작업과 pika

pika는 세션 설정과 안전 보호 조건에 따라 로컬 AI가 일하는 동안 맥이 깨어 있도록 도울 수 있습니다. 작업 배분이나 브랜치 병합, 충돌 해결을 대신하지는 않습니다. pika 1.3의 QR 연결에서 확인하는 것은 맥 상태와 허용된 전원 제어이며, AI의 출력이나 정확한 완료율이 아닙니다. 완료 여부는 에이전트의 결과와 프로젝트 검사로 확인하세요.

[pika 다운로드](https://github.com/Ezcho/no-sleep-pika/releases/download/v1.3.0/pika-1.3.0.pkg) · [설치 도움말](https://no-sleep-pika.online/install/ko/)

공식 자료와 이 글의 범위

이 글은 no-sleep-pika 제작자가 Git 공식 자료를 바탕으로 작성한 일반적인 AI 작업 안내입니다. 특정 AI 도구의 기능이나 접근 권한을 전제로 하지 않습니다. 프로젝트의 기여 규칙과 비밀정보 관리 규칙도 함께 따르세요.

- [Git · git-worktree](https://git-scm.com/docs/git-worktree)

- [Git · git-status](https://git-scm.com/docs/git-status)

- [Git · git-diff](https://git-scm.com/docs/git-diff)

[“아까 말했잖아” — AI는 왜 이전 말을 놓칠까? →](https://no-sleep-pika.online/guide/ko/why-ai-forgets-long-chats/)

[AI가 “완료했습니다”라고 했는데, 왜 실행이 안 될까? →](https://no-sleep-pika.online/guide/ko/ai-says-done-but-not-working/)

no-sleep-pika 제작자가 작성한 자사 앱 포함 비교 안내입니다.

[Mac에서 맥을 잠들지 않게 하는 방법: 클램쉘·터미널·pika 비교 →](https://no-sleep-pika.online/guide/ko/keep-mac-awake/)[Markdown](https://no-sleep-pika.online/guide/ko/parallel-ai-agents-git-worktree/index.md)
