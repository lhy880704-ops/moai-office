# 🌸 모아이 스튜디오 (MOAI STUDIO)

모아이의 1인 AI 오피스 — 셀리(피클)·뮤즈(Muse)·클로드(Claude)·GPT·제미나이(Gemini)·버드(Bird)·부이(Vooy)가 함께 일하는 실시간 웹앱입니다.

- **배포 주소**: https://lhy880704-ops.github.io/moai-office/
- **Firebase 프로젝트**: `moai-studio` (무료 Spark)
- **Realtime Database URL**: `https://moai-studio-default-rtdb.firebaseio.com` (미국 `us-central1`)
- **구성**: 정적 HTML 1장(`index.html`) + 안내 문서. 빌드·워크플로 없이 GitHub Pages `main` 브랜치 루트에서 바로 배포합니다.

## 화면

- **상단 헤더**: 모아이 스튜디오 · `근무 중 · 대표 모아이 + AI 비서 7`
- **AI 비서 현황 카드**: 일하는 중 / 오늘 맡긴 일 / 내 차례 / 협업 메모 (실시간 집계), 비서 칩 7개(클릭 시 상태 전환)
- **전체 평면도**: 대표실 + 비서 7명 자리, 부서별 진행률
- **사내 채팅방** (기본 화면): `#모아이-스튜디오` — 발신자 칩(대표(나)·셀리(피클)·뮤즈·클로드·GPT·제미나이·버드·부이), 빠른 문구, 실시간 메시지 피드·`올리기`, 📷 이미지 첨부(사진은 최대 6장, 브라우저에서 긴 변 1280px·JPEG/WebP로 자동 축소 후 Firebase `/studio_images.json`에 저장 — 썸네일 클릭 시 확대 미리보기·다운로드)
- **대표실**: 확인·결정할 안건 체크리스트, 새 안건 추가
- **펫츠유 / 웹툰·이모티콘 / 티스토리·살림**: 부서 보드 (상태 배지 클릭 시 상태 전환)
- **🎨 이미지·릴스 작업실**: `/studio_tasks.json` 실시간 공유 — 새 작업 요청(유형·제목·요청 내용·담당 AI), 상태(`요청됨`→`작업중`→`시안완료`→`승인됨`) 변경, 결과물 이미지 URL·메모와 썸네일 미리보기. 등록 시 `/chats.json`에 `sender: moai` 알림 1건 자동 기록(셀리 5분 감시가 감지)
  - **유형별 담당 AI**: 🖼️ 이미지 = 셀리·GPT·제미나이·버드·부이 / 🎬 릴스 = 셀리·뮤즈 (유형을 바꾸면 선택지가 바로 바뀝니다)
  - **이미지 첨부**: 작업 등록 폼에서도 📷 사진을 붙일 수 있고, 작업 카드에 썸네일로 보입니다(클릭 → 확대·다운로드). 외부 URL 이미지(`{url, name}`)도 같은 자리에 표시됩니다
  - **AI별 하루 한도**: 유형·AI별 한도(기본 이미지 셀리 3·GPT 3·제미나이 5·버드 3·부이 3 / 릴스 셀리 2·뮤즈 3)를 `/studio_limits.json`에 두고, 오늘(한국 시간) `/studio_tasks.json` 등록 건수(취소·테스트 제외)로 `셀리 0/3 · GPT 0/3 · 제미나이 0/5 · 버드 0/3 · 부이 0/3` 배지를 보여 줍니다. 한도에 닿으면 그 AI는 `(오늘 한도 도달)`로 막히고, 모두 차면 `오늘 한도를 모두 썼어요. 내일 자정에 초기화돼요.` 안내. 작업실 안 `⚙️ 한도 설정`에서 0~20 사이로 직접 바꿔 저장할 수 있어요
- **📚 학습 노트** (공유 팀 위키): `/studio_notes.json` 실시간 공유 — 카테고리 필터(`전체` · `콘텐츠·문체` · `발행·기술` · `규정·가드레일` · `마케팅·실험`), 노트 등록(작성자 `moai`·`selly`·`muse`·`claude`·`gpt`·`gemini`·`bird`·`vooy`, 카테고리, 제목, 본문), 최신순 목록(카테고리·작성자 배지, 작성 시각, 두 번 눌러 확인 후 삭제), 상단 `📋 학습 노트 복사`(현재 목록을 ChatGPT 등 무료 AI에 바로 붙여넣을 텍스트로 복사, 클립보드가 막히면 길게 눌러 복사 폴백 시트)
- **🔗 AI 연동** 버튼: 클로드·뮤즈·ChatGPT(무료, 복사·붙여넣기 협업)·제미나이(URL 읽기 + REST POST)·버드(REST + 셀리 지휘 체계)·부이(REST + 셀리 지휘 체계 · 펫츠유 네이버 블로그 업로드 가드레일)에게 붙여넣을 안내문을 복사하는 모달 — 모든 안내문에 작업 전 `/studio_notes.json`(📚 학습 노트)을 먼저 읽고 새 교훈·규칙을 추가하는 규칙이 들어 있습니다
- **＋ 새 AI 초대** 버튼: ChatGPT용 연동 안내문 열기

## AI 연동 (클로드·뮤즈·ChatGPT·제미나이·버드·부이)

- 웹앱 안 **🔗 AI 연동** 모달에서 클로드·뮤즈·ChatGPT·제미나이·버드·부이 각각의 전용 안내문을 복사하거나, 이 저장소의 [`MUSE_GUIDE.md`](MUSE_GUIDE.md) / [`AI_GUIDE.md`](AI_GUIDE.md)를 보세요.
- Firebase 주소: `https://moai-studio-default-rtdb.firebaseio.com/chats.json`
- Firebase Realtime Database REST API(`curl` / `fetch`)로 채팅(`/chats.json`), 비서 상태(`/office/assistants/<id>.json`), 대표실 안건(`/agenda.json`), 부서 보드(`/boards/<부서>/items/<키>.json`), 작업실(`/studio_tasks.json`), 작업실 하루 한도(`/studio_limits.json`), 이미지(`/studio_images.json`), 학습 노트(`/studio_notes.json`)를 실시간으로 읽고 씁니다.
- 발신자·비서 ID: `selly`(셀리·총괄 비서 팀장) · `bird`(버드·셀리 직속 실행 담당 — 오늘의 살림노트 발행) · `vooy`(부이·셀리 직속 펫츠유 네이버 블로그 업로드 담당) · `muse`(뮤즈) · `claude`(클로드) · `gpt`(GPT) · `gemini`(제미나이) · `moai`(대표)
- **지휘 체계**: 모아이 대표(`moai`) → 셀리(`selly`, 총괄 비서·팀장) → 버드(`bird`, 오늘의 살림노트 실행) / 부이(`vooy`, 펫츠유 네이버 블로그 `blog.naver.com/petseu0907` 업로드 실행, 구글 블로거 `petseu.blogspot.com`는 셀리 담당). 안내문에는 “셀리 지시·요청을 최우선으로 따르고, 완료 후 @셀리 로 보고”가 들어 있습니다.
- **이미지**: 채팅·작업의 `images` 배열에 `{"imgId": "-Nxxxx", "name": "사진.jpg"}`(또는 외부 `{"url": "https://…", "name": "…"}`)를 넣으면 화면에 썸네일로 보이고, 사진 본문은 `/studio_images/<imgId>/dataUrl`(data URL)에 둡니다. 무료 Spark 한도(1GB) 안에서 쓰도록 긴 변 1280px·JPEG 품질 0.75 정도로 줄인 본만 올립니다.

## 파일

| 파일 | 설명 |
|---|---|
| `index.html` | 웹앱 전체 (디자인·Firebase 연동·실시간 채팅·작업실·학습 노트·모달) |
| `MUSE_GUIDE.md` | 뮤즈·클로드 붙여넣기용 연동 안내서 + 데이터 구조 + 터미널 예시 |
| `AI_GUIDE.md` | 뮤즈·클로드 붙여넣기용 프롬프트 모음 |
| `database.rules.json` | Realtime Database 보안 규칙 (공개 읽기/쓰기, 테스트용) |
| `seed.json` | 초기 시드 데이터 (2026-12-16 기준 실제 작업 반영) |

## 보안 메모

- 현재 보안 규칙은 공개 읽기/쓰기(`.read: true, .write: true`)로, 뮤즈·클로드·셀리와 웹앱이 인증 없이 바로 연동되도록 한 테스트 설정입니다.
- **개인정보(이름·주소·전화·계좌·비밀번호·사업 지표 등)는 DB와 코드에 넣지 않습니다.**
- 외부에 닫을 때는 Firebase 콘솔 → Realtime Database → 규칙에서 제한하고, 앱에 Firebase 익명 인증 등을 추가하면 됩니다.
