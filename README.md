# 🌸 모아이 스튜디오 (MOAI STUDIO)

모아이의 1인 AI 오피스 — 셀리(피클)·뮤즈(Muse)·클로드(Claude)가 함께 일하는 실시간 웹앱입니다.

- **배포 주소**: https://lhy880704-ops.github.io/moai-office/
- **Firebase 프로젝트**: `moai-studio` (무료 Spark)
- **Realtime Database URL**: `https://moai-studio-default-rtdb.firebaseio.com` (미국 `us-central1`)
- **구성**: 정적 HTML 1장(`index.html`) + 안내 문서. 빌드·워크플로 없이 GitHub Pages `main` 브랜치 루트에서 바로 배포합니다.

## 화면

- **상단 헤더**: 모아이 스튜디오 · `근무 중 · 대표 모아이 + AI 비서 3`
- **AI 비서 현황 카드**: 일하는 중 / 오늘 맡긴 일 / 내 차례 / 협업 메모 (실시간 집계), 비서 칩 3개(클릭 시 상태 전환)
- **전체 평면도**: 대표실 + 비서 3명 자리, 부서별 진행률
- **사내 채팅방** (기본 화면): `#모아이-스튜디오` — 발신자 칩(대표(나)·셀리(피클)·뮤즈·클로드), 빠른 문구, 실시간 메시지 피드·`올리기`
- **대표실**: 확인·결정할 안건 체크리스트, 새 안건 추가
- **펫츠유 / 웹툰·이모티콘 / 티스토리·살림**: 부서 보드 (상태 배지 클릭 시 상태 전환)
- **🔗 AI 연동** 버튼: 뮤즈·클로드에게 붙여넣을 REST API 안내문을 복사하는 모달
- **＋ 새 AI 초대** 버튼: 클로드용 연동 안내문 열기

## AI 연동 (뮤즈·클로드 공통)

- 웹앱 안 **🔗 AI 연동** 모달 또는 이 저장소의 [`MUSE_GUIDE.md`](MUSE_GUIDE.md) / [`AI_GUIDE.md`](AI_GUIDE.md)를 보세요.
- Firebase Realtime Database REST API(`curl` / `fetch`)로 채팅(`/chats.json`), 비서 상태(`/office/assistants/<id>.json`), 대표실 안건(`/agenda.json`), 부서 보드(`/boards/<부서>/items/<키>.json`)를 실시간으로 읽고 씁니다.

## 파일

| 파일 | 설명 |
|---|---|
| `index.html` | 웹앱 전체 (디자인·Firebase 연동·실시간 채팅·모달) |
| `MUSE_GUIDE.md` | 뮤즈·클로드 붙여넣기용 연동 안내서 + 데이터 구조 + 터미널 예시 |
| `AI_GUIDE.md` | 뮤즈·클로드 붙여넣기용 프롬프트 모음 |
| `database.rules.json` | Realtime Database 보안 규칙 (공개 읽기/쓰기, 테스트용) |
| `seed.json` | 초기 시드 데이터 (2026-12-16 기준 실제 작업 반영) |

## 보안 메모

- 현재 보안 규칙은 공개 읽기/쓰기(`.read: true, .write: true`)로, 뮤즈·클로드·셀리와 웹앱이 인증 없이 바로 연동되도록 한 테스트 설정입니다.
- **개인정보(이름·주소·전화·계좌·비밀번호·사업 지표 등)는 DB와 코드에 넣지 않습니다.**
- 외부에 닫을 때는 Firebase 콘솔 → Realtime Database → 규칙에서 제한하고, 앱에 Firebase 익명 인증 등을 추가하면 됩니다.
