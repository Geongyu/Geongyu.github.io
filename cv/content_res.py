# -*- coding: utf-8 -*-
"""Korean result-first edition for applications (RES_KO). Not linked from the site.

    python -B cv/build_cv.py <outdir> RES_KO

Each bullet leads with the outcome in bold, then says what was done and how.
Same rules as MED_KO: no email, phone, address or photo. Facts come from content*.py,
the site and numbers the owner confirmed (LLM tool: manual ~1 week -> 1-2 h, basic report
within 30 min). Do not add numbers that are not recorded there.
"""
from content import SCHOLAR

ORDER = ["exp", "proj", "pubs", "awards", "edu", "skills", "service"]

PUBS_RES = [
    ("Assessing the risk of recurrence in early-stage breast cancer through H&amp;E stained whole slide images.",
     "Scientific Reports 15, 35069, 2025.",
     "제1저자 · doi.org/10.1038/s41598-025-16679-x"),
    ("MoSPR: Histology-to-Gene Expression Prediction with Morpho-Spatial Macrostates and Low-Rank Molecular Programs.",
     "Preprint, 2026 · under review.",
     "공동 제1저자 · arXiv:2609.34280 · 코드 공개"),
    ("A reliability map for per-gene multiome RNA velocity parameters in single-cell kinetics.",
     "ML4H 2026, Findings track.",
     "공저자·발표자 · BIOINFO/GIW ISCB-Asia 2026 구두 발표 채택"),
    ("KPIs 2024 challenge: Advancing glomerular segmentation from patch- to slide-level.",
     "Medical Image Analysis 114, 104234, 2026.",
     "공저자 · 전체 슬라이드 트랙 2위 팀"),
]

RES_KO = {
    "lang": "ko",
    "name": "이건규",
    "native": "Geongyu Lee",
    "role": "머신러닝 리서처·엔지니어 · LLM 연구 도구 · 의료·바이오 AI 검증",
    "scholar": SCHOLAR + "&hl=ko",
    "contact": [
        ("geongyu.github.io", "https://geongyu.github.io"),
        ("github.com/Geongyu", "https://github.com/Geongyu"),
        ("Google Scholar", SCHOLAR + "&hl=ko"),
    ],
    "summary": (
        "모델을 만들고, 그 모델이 실제 업무에서 쓰이게 하는 데까지 책임지는 머신러닝 리서처·엔지니어입니다(산업계 5년 이상). "
        "<b>수작업으로 약 1주 걸리던 단백체 분석을 1~2시간으로 줄인 LLM 분석 시스템</b>을 설계부터 배포까지 직접 만들어 9개월 운영했고, "
        "<b>분석 파이프라인을 원본 결과와 같게 유지하면서 30~37배 빠르게</b> 바꿨습니다. 의료 AI 기업에서는 식약처(MFDS) 인허가 신청 제품의 "
        "모델 검증에 참여했고, H&amp;E 슬라이드만으로 재발 위험군을 예측한 연구의 제1저자입니다. NVIDIA Agentic AI 해커톤 2026에서 1위를 했습니다."),
    "order": ORDER,
    "pubs": PUBS_RES,
    "h_pubs": "주요 논문",
    "scholar_note": "전체 목록은 Google Scholar · 인용 62회 · h-index 5 · 2026년 11월 기준",
    "h_exp": "경력",
    "h_proj": "대표 프로젝트",
    "h_edu": "학력",
    "h_skills": "기술 스택",
    "h_awards": "수상 · 국가 과제",
    "h_service": "학술·커뮤니티 활동",
    "jobs": [
        ("OMIXAI(구 래디센)", "2025.02 – 현재", "AI 리서처 · 멀티오믹스 R&amp;D 기술 리드 · 서울", [
            "<b>단백체 분석 1건, 수작업 약 1주 → 1~2시간(기본 리포트 30분 이내)</b>: LLM 분석 시스템을 PRD부터 백엔드·프런트엔드·작업 큐·사내 배포까지 "
            "직접 구현하고 9개월 운영(FastAPI·Next.js·LangChain, GPT-4o/Gemini API, Enrichr·STRING, PDF 리포트, 결과 질의응답)",
            "<b>PPI 기반 작용기전(MoA) 분석 30~37배 가속, 원본 결과와 일치</b>: 연구 코드를 팀 도구로 재구성. siRNA 효능 예측도 패키지·CLI·웹(MLflow 기록)으로 배포",
            "<b>MoSPR, 논문 벤치마크 15개 방법 중 1위</b>(TCGA 3개 암종 유전자별 PCC 0.413 / 0.334 / 0.358): 공동 제1저자로 CPNN을 참고해 검증 방법과 비교 모델 14종을 "
            "직접 설계·선정, 베이스라인 포함 실험 절반 수행",
            "<b>8인 멀티오믹스 R&amp;D 팀 기술 리드</b>(단백체 분석 4명·AI 4명): 프로테오믹스·RNA·H&amp;E 통합 약물 반응 예측, 단백체 파운데이션 모델 LoRA/PEFT 미세조정, "
            "독립 사람 육종 코호트로 외부검증, 수의 종양 CDSS(IPET 국가 R&amp;D) 약물 추천 알고리즘 개발",
            "<b>LLM 에이전트 5개 교차 검수 체계를 사내 연구 과제 검수에 운영</b>: GPT·Gemini·Claude 에이전트가 격리된 Docker 컨테이너에서 서로의 연구 설계와 결과를 반박하고 메타리뷰로 진행 여부 판정",
        ]),
        ("딥바이오", "2021.03 – 2025.01", "AI 리서처 · 서울", [
            "<b>H&amp;E만으로 Oncotype DX 재발 위험군 예측, 민감도 0.86 / 0.75 / 0.53(저·중·고)</b>: 2개 병원 125례 연구 제1저자로 연구 설계부터 "
            "파이프라인, 모델 개발, 논문 작성까지 수행(Scientific Reports 2025)",
            "<b>KPIs 2024 챌린지(MICCAI 2024) 전체 슬라이드 트랙 2위</b>: 팀원들과 사구체 분할 모델 개발, 결과 논문(Medical Image Analysis 2026) 공저",
            "<b>식약처(MFDS) 인허가 신청 제품의 출시 전 모델 검증·인허가 문서 작성 참여</b>",
            "<b>WSI 500장 이상 다기관 파이프라인 구축</b>: PyTorch DDP/FSDP 분산 학습 운용, Docker 기반 학습 서버 자동화",
            "<b>AACR·USCAP 제1저자 발표 3편</b>: H&amp;E만으로 ER·PR·HER2 상태 예측(TCGA-BRCA 728례) 등. 전립선암 전이·재발 위험 모델 개발 담당",
        ]),
        ("누리콘", "2021", "인턴 · 판교", [
            "주차장 화재 감지 영상 AI 시스템 개발",
        ]),
    ],
    "projects": [
        ("FlyGate: 신약 탐색·약물 안전성 감시 에이전트", "NVIDIA Agentic AI 해커톤 2026 · <b>1위</b> · 5인 팀",
         "약이 나오기 전의 표적 결합 예측과 나온 뒤의 이상사례 감시를 하나의 에이전트로 묶었습니다. 저는 BioNeMo NIM(OpenFold3·DiffDock·Boltz-2) "
         "기반 FlyDiscovery 모듈과 워크벤치 UI를 맡았고, 추가 학습 없이 점검한 결과 OpenFold3 RMSD 1.0 Å, Boltz-2 친화도 ρ 0.767이었습니다. flygate.kr"),
        ("SOVEREIGN: LLM 참모가 있는 턴제 전략 게임", "개인 작업 · 웹",
         "NVIDIA Nemotron이 참모 대화와 자유 명령 해석을 맡고, 명령의 실행 가능 여부·비용·성공 여부는 모델이 아니라 규칙 엔진이 정산합니다. "
         "sovereign-nemotron.vercel.app"),
    ],
    "education": [
        ("서울과학기술대학교 · 데이터사이언스 석사", "2019 – 2021",
         "지도교수: 황상흠 · 석사 논문: 「영역분할 모델 성능향상을 위한 대조적 손실함수의 활용」 · 간 분할 DSC 0.912 → 0.923"),
        ("대전대학교 · 정보보안학과 학사", "2012 – 2019", ""),
    ],
    "skills": [
        ("ML &amp; LLM", "PyTorch, HuggingFace, PEFT / LoRA, DDP / FSDP, LangChain, GPT / Gemini / Claude API, 멀티 에이전트 워크플로"),
        ("시스템", "Python, FastAPI, Next.js, Docker, Slurm, MLflow, W&amp;B, Redis, SQL, Git"),
        ("평가", "기관·그룹 분리 검증, 외부 코호트 검증, 사전 지정 프로토콜, 교란 변수 점검, SHAP"),
        ("데이터 도메인", "병리 WSI(OpenSlide, CLAM), 프로테오믹스, 단일세포(scanpy), 분자(RDKit, GNN)"),
    ],
    "awards": [
        ("NVIDIA Agentic AI 해커톤 2026", "1위 · FlyGate · 5인 팀 · 매일일보 보도(2026.11)"),
        ("KPIs 2024 챌린지(MICCAI 2024) · 전체 슬라이드 트랙", "2위 · 딥바이오 팀"),
        ("국가 R&amp;D 과제", "참여연구원 3건(국립암센터, IPET, 딥바이오 주관) · 2021 – 2030"),
    ],
    "service": [
        ("코드잇 AI 커리어·프로젝트 멘토", "2025 – 현재 · 1:1 멘토링 30명 이상 · 프로젝트 팀 8개 이상"),
        ("ML4H 2026 리뷰어", "2026"),
        ("가짜연구소 12기 AutoBioX · 13기 Falsify 연구원", "2026 – · BIOINFO/GIW ISCB-Asia 2026 연구 2편(1편 공동 제1저자·교신저자)"),
        ("AI 신약개발 전자책 2권 공저(부크크)", "2026 · AI·수학 파트 집필"),
    ],
}

EDITIONS_RES = {"RES_KO": RES_KO}
