# 코딩테스트 하루 한 문제

전체 계획(12주 커리큘럼, 기업 기출 분석)은 STUDY_PLAN.md에 있습니다.

## 하루 30분 순서 (많아도 1시간)
1. `python run.py`를 실행해 오늘 풀 문제를 확인합니다. 날짜가 아니라 순서대로 알려 주니, 며칠 밀려도 그냥 이어서 풀면 됩니다.
2. 그날 폴더의 problem.md를 읽고, 20분 타이머를 켠 뒤 solution.py를 씁니다.
3. `python run.py 일차번호`로 채점합니다. 전부 통과하면 progress.csv에 기록되고, 연속 일수가 1 올라갑니다. 일요일은 쉬는 날이라, 일요일에 안 풀어도 연속 기록이 끊기지 않습니다.
4. 20분이 지나도 막히면 학습 페이지에서 힌트 1, 2, 3, 풀이 순서로 봅니다.
5. 풀이를 본 문제는 다음 날 빈 파일에서 다시 풉니다.
6. 통과하면 solution.py 맨 아래에 "# 바꾼 곳: ..." 한 줄을 적습니다. 뼈대에서 무엇을 바꿨는지 적으면 그 유형의 핵심이 남습니다.

시간이 나는 날에는 학습 페이지 "12주 로드맵" 탭의 "이번 주 +2"(같은 유형 프로그래머스 문제)를 하나 더 풉니다. 바쁜 날에는 다시 풀 문제 하나만 풀어도 기록이 이어집니다.

## 프로그래머스에서 푼 문제 (이번 주 +2 등)
1. 학습 페이지 "12주 로드맵" 탭의 +2 문제를 프로그래머스에서 풉니다. 막히면 같은 탭의 "이번 주 +2 힌트"를 하나씩 엽니다.
2. 통과하면 `python run.py pg 문제번호`(예: `python run.py pg 12906`)를 실행합니다. 기록과 잔디가 남고, 다시 풀 날짜를 알려 줍니다.
3. 틀렸거나 막히면 문제 링크와 내 코드를 Claude에게 보냅니다. 틀린 이유와 고친 코드를 오답노트.md에 적어 줍니다.

## 오답노트 (오답노트.md)
- 맨 위 "기억할 규칙"은 틀린 이유를 한 줄로 줄인 것입니다. 복습할 때 이것부터 읽습니다.
- 아래에는 문제마다 내 코드, 틀린 이유, 고친 코드, "뼈대로 보면"이 있습니다.

## SQL (화요일, 목요일)
1. sql 폴더 안 그 번호 폴더의 problem.md를 읽습니다.
2. answer.sql에 쿼리를 씁니다.
3. `python run.py sql 번호`로 채점합니다.

연습용 DB는 자전거 대여 데이터입니다(sql/data.sql). 파이썬에 기본으로 들어 있는 SQLite를 쓰므로 따로 설치할 것이 없습니다. 프로그래머스는 MySQL이라 날짜 함수 이름만 조금 다릅니다.

## 지킬 것
- Copilot 같은 자동완성은 끄고 풉니다. 시험장에는 없습니다.
- 답을 봐도 괜찮습니다. 대신 왜 그렇게 푸는지 한 줄로 적어 둡니다.
- 7일차는 그 주에 배운 유형을 섞은 보스 문제입니다.

## 폴더 안내
| 파일 | 내용 |
| --- | --- |
| week01/dayNN_.../problem.md | 문제 |
| week01/dayNN_.../solution.py | 내 풀이 (여기에 씁니다) |
| week01/dayNN_.../cases.py | 채점용 입력과 정답 |
| sql/qNN_.../answer.sql | 내 SQL 풀이 |
| run.py | 채점기 |
| progress.csv | 푼 기록 (처음 통과하면 자동으로 생깁니다) |

## 복습 (같은 문제 다시 풀기)
처음 통과하면 채점기가 "힌트나 풀이를 봤나요? (y/n)"라고 묻습니다. 답에 따라 다시 풀 날짜가 정해집니다.
- 봤으면(y): 1일, 3일, 7일, 30일 뒤에 다시 풉니다.
- 혼자 풀었으면(n): 7일, 30일 뒤에 다시 풉니다.

`python run.py`를 실행하면 오늘 다시 풀 문제를 알려 줍니다. 목록만 보려면 `python run.py review`를 씁니다.

다시 풀 때는 `python run.py reset 3`을 실행합니다. 지난 풀이는 solution_1회차.py로 따로 보관되고, solution.py는 빈 파일이 됩니다. SQL은 `python run.py reset sql 3`입니다.

## VS Code에서 채점하기
1. VS Code의 "파일 > 폴더 열기"로 **coding_test_practice 폴더 자체**를 엽니다. 위 폴더(coding_skill_practice)를 열면 아래 단축키가 동작하지 않습니다. VS Code는 연 폴더 바로 아래의 .vscode만 읽기 때문입니다.
2. `Ctrl+Shift+B`를 누르고 일차 번호를 입력하면 채점됩니다.
3. SQL 채점과 오늘 현황은 "터미널 > 작업 실행"에서 고릅니다.

## GitHub 자동 푸시
채점에서 전부 통과하면 run.py가 알아서 `git add → commit → push`까지 합니다. 커밋 메시지는 "3일차 완주하지 못한 라이더 (1회차)"처럼 붙습니다. 끄고 싶으면 run.py 맨 위의 `AUTO_PUSH = True`를 `False`로 바꿉니다.

### 처음 한 번만: 계정 확인과 연결
**1. 지금 등록된 계정을 확인합니다.**
```
git config --global user.name
git config --global user.email
```

**2. 이메일이 GitHub 계정(EunhoRoh)에 등록된 이메일인지 봅니다.** GitHub 웹의 Settings > Emails에 있는 이메일이어야 합니다. 커밋에 적힌 이메일이 이 목록에 없으면, 푸시는 되어도 **잔디가 칠해지지 않습니다.**

**3. 저장소를 만들고 연결합니다.** coding_test_practice 폴더에서 실행합니다.
```
git init
git add .
git commit -m "코테 연습 시작"
git branch -M main
git remote add origin https://github.com/EunhoRoh/coding-test-practice.git
git push -u origin main
```

2번에서 이메일이 EunhoRoh 것이 아니었다면(예: 회사 계정), `git init` 바로 다음에 아래 두 줄을 실행합니다. `--global`이 없어서 **이 폴더에만** 적용되고, 다른 프로젝트 설정은 그대로입니다.
```
git config user.name "EunhoRoh"
git config user.email "GitHub에 등록된 이메일"
```

**4. 푸시할 때 로그인 창이 뜨면 EunhoRoh 계정으로 로그인합니다.** 다른 GitHub 계정이 컴퓨터에 저장되어 있으면 "Permission denied" 또는 403 오류가 날 수 있습니다. 그때는 Windows 검색에서 "자격 증명 관리자"를 열고, Windows 자격 증명 목록의 `git:https://github.com`을 지운 뒤 다시 `git push`를 하면 로그인 창이 다시 뜹니다.

### 기출 문제 파일은 올리지 않습니다
"삼성전자 기출모음", "현대 기출모음" 폴더는 .gitignore에 넣어 GitHub에 올라가지 않게 했습니다. 코드트리 문제 원문이라 공개 저장소에 올리면 안 됩니다. 내가 쓴 풀이 코드만 올라갑니다.
