# 컴포즈커피 경찰병원점 — 가맹점 안내 페이지

경찰병원역 1번 출구·IT벤처타워 1층에 있는 **컴포즈커피 경찰병원점**의 위치·영업시간·이용 안내를 제공하는 가맹점 안내 페이지입니다. 공식 브랜드 홈페이지가 아닙니다.

- 라이브 주소: https://jungwon9563.github.io/compose-police-hospital/
- 블로그: https://jungwon9563.github.io/compose-police-hospital/blog/
- 첫 글: https://jungwon9563.github.io/compose-police-hospital/blog/police-hospital-station-morning-coffee-guide.html
- 둘째 글(시즌 소식): https://jungwon9563.github.io/compose-police-hospital/blog/yellow-holiday-december-2026.html

## 구조

```
index.html                     매장 안내 (메뉴·이용안내·사장님 인사·사진·영상·오시는길·블로그 최신 글·FAQ)
assets/style.css               홈 스타일 (레몬 옐로 햇살 카페 무드)
assets/shorts/                 쇼츠 영상 3편(morning·holiday·tour.mp4)과 포스터 3장(*-poster.jpg)
favicon.svg                    자체 제작 커피컵 아이콘
images/                        매장 사진 7장 (긴 변 1600px 웹용 JPEG)
blog/
  index.html                   블로그 목록 (posts.json 자동 연동 + 정적 폴백)
  blog.css                     블로그 공통 스타일
  posts.json                   글 목록 메타데이터 (홈·블로그 목록이 이 파일을 읽음)
  police-hospital-station-morning-coffee-guide.html   첫 글 (매장 이용 가이드)
  yellow-holiday-december-2026.html                    둘째 글 (옐로우 홀리데이 신메뉴·세트 할인)
sitemap.xml / robots.txt       검색엔진용
rss.xml                        RSS 2.0 피드 (scripts/build_rss.py가 blog/posts.json으로 생성)
```

## 매일 블로그 글 발행 방법

1. `blog/` 아래에 새 HTML 글을 추가합니다. (기존 글의 `<head>`·헤더·푸터를 복사해 사용)
2. `blog/posts.json`의 `posts` 배열 **맨 앞**에 새 글 항목을 추가하고 `updated` 날짜를 바꿉니다.
   - 필드: `slug`, `path`, `title`, `category`, `date`(YYYY-MM-DD), `excerpt`, `image`, `imageAlt`, `tags`
3. `sitemap.xml`에 새 글 URL을 추가하고, `compose-police-hospital` 폴더에서 `python3 scripts/build_rss.py`를 실행해 `rss.xml`(RSS 2.0 피드)을 갱신합니다.
4. `main` 브랜치에 커밋·푸시하면 GitHub Pages가 자동 배포합니다. 홈의 최신 글 섹션과 블로그 목록은 `posts.json`에서 가장 최신 `date` 글을 자동으로 보여 줍니다.

## 안내 사항

- 쇼츠 영상 3편은 홈의 `#shorts` 섹션(사진 갤러리 바로 아래)에 있습니다. `preload="none"`·`controls`·포스터 이미지로 걸려 있어 **자동재생하지 않으며**, 사용자가 재생 버튼을 눌러야 소리와 함께 재생됩니다. 한 영상을 재생하면 다른 영상은 자동으로 일시정지합니다.
- 매장 사진 `images/counter-menu.jpg`, `images/interior-wide.jpg`는 카운터의 개인 안내 스티커(무선 인터넷 접속 정보·계좌 정보) 영역을 모자이크 처리한 이미지입니다. 원본 사진을 다시 올리지 마세요.
- 알바생·직원 얼굴은 2026-12-24 모자이크 처리했습니다(`counter-menu.jpg` 왼쪽, `interior-wide.jpg` 왼쪽, `espresso-bar.jpg` 오른쪽 2명, `espresso-prep.jpg` 오른쪽 위). 사장님 얼굴(`owner-smile.jpg`, `counter-menu.jpg`·`interior-wide.jpg` 오른쪽)은 일부러 그대로 둔 것이니 얼굴 원본 사진으로 되돌리지 마세요.
- 본사 공식 로고·이미지는 사용하지 않았습니다. (자체 제작 아이콘과 실제 매장 사진만 사용)
- 카카오톡 오픈채팅 링크 `https://open.kakao.com/o/s8869O2i`(단체 주문·문의)가 홈 히어로 CTA·오시는 길·하단 CTA 띠·푸터·모바일 하단 바와 블로그 글 2편 하단 문의 영역에 연결되어 있습니다. 모든 링크는 새 창(`target="_blank" rel="noopener noreferrer"`)으로 엽니다.
- 푸터의 가맹점 안내 문구("본 사이트는 컴포즈커피 경찰병원점 매장의 위치·영업시간·이용 안내를 제공하는 가맹점 안내 페이지입니다. 공식 브랜드 홈페이지가 아닙니다.")는 유지해 주세요.
