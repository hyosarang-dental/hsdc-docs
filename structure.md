# hsdc-docs Structure

이 문서는 현재 문서 구조와 스타일 레이어의 기준을 정리합니다. `handoff.md`가 작업 이력과 인수인계 메모라면, 이 문서는 실제 파일을 수정할 때 보는 구조표입니다.

## 1. 사이트 구성

```text
hsdc-docs/
├─ mkdocs.yml
├─ requirements.txt
├─ handoff.md
├─ structure.md
├─ .github/workflows/pages.yml
├─ hooks/
│  └─ fee_list.py          # CSV → 점선 가격 목록 렌더링
├─ overrides/              # Material 테마 오버라이드
│  ├─ main.html            # 틸 띠(band), 사이드바 제거
│  └─ partials/
│     ├─ header.html       # 로고 + 상단 메뉴 + 검색
│     └─ footer.html
└─ docs/
   ├─ index.md
   ├─ certificates.md
   ├─ certificate-fees.md
   ├─ non-covered-fees.md
   ├─ assets/logo.png
   ├─ data/
   │  ├─ Certificated-*.csv
   │  └─ Noninsured-*.csv
   └─ stylesheets/
      ├─ tokens.css
      ├─ base.css
      ├─ components.css
      ├─ home.css
      ├─ fees.css
      └─ certificates.css
```

디자인 기준: 원내 서식과 같은 브랜드 컬러(틸 `#0E5B57`, 민트 `#CFE3DF`, 잉크 `#1A1A1A`, 회색 `#555`)와 나눔명조(제목·숫자), Noto Sans KR(본문)을 씁니다. 홈은 흰 바탕 첫 화면이고, 나머지 세 페이지는 상단에 틸 띠가 있습니다.

## 2. Markdown Pages

| 파일 | 역할 | 주요 CSS 스코프 |
|---|---|---|
| `docs/index.md` | 홈. 흰 바탕 첫 화면, 안내 카드 3개, 태그라인, 보는 순서 | `.page-home`, `.home-*` |
| `docs/certificates.md` | 치아보험 서류 발급 절차 3단계 | `.page-certificates`, `.cert-*` |
| `docs/certificate-fees.md` | 제증명서 발급 비용. CSV 4개 | `.page-fees`, `.fee-*` |
| `docs/non-covered-fees.md` | 비급여 수가표. CSV 8개 | `.page-fees`, `.fee-*` |

### 틸 띠 (front matter)

페이지 front matter에 `band_title`이 있으면 `overrides/main.html`이 본문 위에 틸 띠를 그립니다. 이때 본문에는 `# 제목`을 쓰지 않습니다.

```yaml
---
band_title: 제증명서 발급 비용
band_intro: 띠 안의 안내 문장
band_meta: 2026년 4월 15일 기준
---
```

## 3. Stylesheet Layers

| 파일 | 책임 |
|---|---|
| `tokens.css` | 폰트 import, 브랜드 색상 토큰, Material CSS 변수 |
| `base.css` | 전역 타이포그래피, 헤더·검색, 틸 띠, 푸터, 레이아웃 폭 |
| `components.css` | 분류 칩, 안내 박스(`.sg-note`), 버튼, 왼쪽 제목 + 오른쪽 본문 구획(`.sg-split`) |
| `home.css` | 홈 전용 |
| `fees.css` | 점선 가격 목록 |
| `certificates.css` | 발급 안내 전용 |

## 4. Fee List Contract

비용 페이지는 front matter에 분류와 CSV를 적고, 본문에 `{{ fee_sections }}`를 둡니다. `hooks/fee_list.py`가 빌드할 때 CSV를 읽어 점선 목록과 띠의 분류 칩(항목 수 포함)을 만듭니다.

```yaml
fee_note_style: tag        # tag: 비고를 작은 태그로, note: 비고를 이름 아래 한 줄로
fee_categories:
  - {id: implant, label: 임플란트, csv: Noninsured-Implant.csv}
  - {id: cosmetic, label: 미용, csv: Noninsured-Cosmetic-Taxable.csv, side: 부가세 10% 포함, hide_notes: true}
```

CSV 규칙:

- 열 순서는 `이름, 단위, 비용, 비고`입니다. 첫 줄은 머리글이라 건너뜁니다.
- 비용이 `원`으로 끝나면 숫자만 명조로 크게, `원`은 작게 표시합니다. `무료`처럼 숫자가 아니면 틸색 글자로 표시합니다.
- 비고가 비어 있거나 `-`, `—`이면 표시하지 않습니다.
- `side`는 분류 제목 아래 틸색 한 줄, `hide_notes: true`는 그 분류의 비고를 숨깁니다.

## 5. Data Files

운영 데이터는 `docs/data/Certificated-*.csv`와 `docs/data/Noninsured-*.csv`뿐입니다. 초기 단일 CSV 방식의 흔적(`build_fees.py`, `fees_hook.py`, `certificate-fees.csv`, `extra.css`)은 2026-12-13에 삭제했습니다.

## 6. Local Verification

Windows 원장 PC 기준입니다. PATH의 `python`은 3.7이라 반드시 `.venv`의 파이썬을 씁니다.

```powershell
.venv\Scripts\python.exe -m mkdocs build --strict
.venv\Scripts\python.exe -m mkdocs serve -a 127.0.0.1:8765
```

8000 포트는 3Shape 서비스가 쓰고 있어 8765를 씁니다.

## 7. GitHub Pages Deployment

배포는 `.github/workflows/pages.yml`에서 처리합니다.

- `main` 브랜치에 push하면 GitHub Actions가 실행됩니다.
- `requirements.txt`로 MkDocs 관련 의존성을 설치합니다.
- `mkdocs build --strict`로 `site/` 디렉터리를 생성합니다.
- 생성된 `site/` 디렉터리를 GitHub Pages artifact로 업로드하고 Pages에 배포합니다.

GitHub 저장소 설정에서 Pages source는 GitHub Actions로 지정되어 있어야 합니다.

## 8. Latest Handoff Notes

2026-07-05 기준 최신 상태:

- 운영 사이트는 `https://doc.hyosarang.org/`입니다.
- `github` remote는 `git@github.com:hyosarang-dental/hsdc-docs.git`입니다.
- `clinic` remote는 `git@gitea:head/hsdc-docs.git`입니다.
- GitHub Pages는 GitHub Actions workflow 방식으로 배포됩니다.
- 최근 배포 커밋은 `e8889e2 docs: CSV 파일명 체계 변경`입니다.
- 해당 커밋은 GitHub와 clinic 양쪽 원격에 push 완료되었습니다.
- GitHub Actions 배포 run id `28736770532`가 성공했습니다.

최근 변경:

- `docs/index.md` 안내 문구를 수정했습니다.
- CSV 파일명을 `세부내용-큰내용.csv`에서 `큰내용-세부내용.csv`로 바꿨습니다.
- 운영 CSV는 `Certificated-*.csv`, `Noninsured-*.csv` 패턴을 사용합니다.
- `docs/certificate-fees.md`, `docs/non-covered-fees.md`의 `read_csv()` 참조도 새 파일명으로 맞췄습니다.
- 사용자가 수정한 제증명 CSV 내용도 함께 배포되었습니다.

다음에 이어서 할 수 있는 작업:

- 원내 게시물 제작을 위해 Canva에 올릴 QR 이미지 세트를 만듭니다.
- 권장 QR 연결 대상:
  - 전체 안내: `https://doc.hyosarang.org/`
  - 치아보험 서류 안내: `https://doc.hyosarang.org/certificates/`
  - 제증명서 발급 비용: `https://doc.hyosarang.org/certificate-fees/`
  - 비급여 수가표: `https://doc.hyosarang.org/non-covered-fees/`
- 장기 유지보수를 위해 `/qr/fees/`, `/qr/certificates/` 같은 중간 주소 페이지를 만든 뒤 QR이 그 주소를 가리키게 할 수 있습니다.
- 포스터 문구 후보:
  - "비급여 진료비와 제증명서 발급 비용은 QR로 확인해 주세요."
  - "최신 비용 안내는 온라인 안내 페이지에서 확인하실 수 있습니다."
