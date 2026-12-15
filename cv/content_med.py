# -*- coding: utf-8 -*-
"""Korean medical-AI edition for job applications (MED_KO). Not linked from the site.

    python -B cv/build_cv.py <outdir> MED_KO

Built only when named, so `build_cv.py assets` never writes it into the published assets.
Application rules it follows: no email, phone, address, photo or salary; links only to
public papers and code; no details of unpublished internal projects. Facts come from
content.py / content_ai.py; do not add claims that are not recorded there.
Wording guard: LoRA/PEFT was on proteomic foundation models, and the LLM tool calls
commercial LLM APIs; nothing here should read as text-LLM fine-tuning or large GPU clusters.
"""
from content import SCHOLAR

ORDER = ["exp", "pubs", "proj", "awards", "edu", "skills", "service"]

# (title, venue, extra) in the same shape as content.PUBS; build_cv.py uses "pubs" when present.
PUBS_MED = [
    ("Assessing the risk of recurrence in early-stage breast cancer through H&amp;E stained whole slide images.",
     "Scientific Reports 15, 35069, 2025.",
     "제1저자 · 2개 병원 125례 · doi.org/10.1038/s41598-025-16679-x"),
    ("G2L: From Giga-Scale to Cancer-Specific Large-Scale Pathology Foundation Models via Knowledge Distillation.",
     "AAAI 2026 Workshop (W3PHIAI).",
     "공저자 · pathology foundation model knowledge distillation · arXiv:2510.11176"),
    ("MoSPR: Histology-to-Gene Expression Prediction with Morpho-Spatial Macrostates and Low-Rank Molecular Programs.",
     "Preprint, 2026 · under review.",
     "공동 제1저자 · 비교 실험 설계 · arXiv:2609.34280 · 코드 github.com/Radisen-Panthera/MoSPR"),
    ("KPIs 2024 challenge: Advancing glomerular segmentation from patch- to slide-level.",
     "Medical Image Analysis 114, 104234, 2026.",
     "챌린지 결과 논문 · 공저자 · 전체 슬라이드 트랙 2위 팀 · doi.org/10.1016/j.media.2026.104234"),
    ("Supervised Contrastive Embedding for Medical Image Segmentation.",
     "IEEE Access 9, 138403–138414, 2021.",
     "공저자 · 석사 과정 연구 · doi.org/10.1109/ACCESS.2021.3118694"),
]

MED_KO = {
    "lang": "ko",
    "name": "이건규",
    "native": "Geongyu Lee",
    "role": "의료 AI 리서처 · 병리 영상 모델 학습·검증 · LLM 기반 연구 도구 개발",
    "scholar": SCHOLAR + "&hl=ko",
    "contact": [
        ("github.com/Geongyu", "https://github.com/Geongyu"),
        ("Google Scholar", SCHOLAR + "&hl=ko"),
    ],
    "summary": (
        "의료 AI 기업 두 곳에서 5년 넘게 의료 영상 모델을 직접 학습하고 검증해 온 리서처입니다. 딥바이오에서는 "
        "PyTorch DDP/FSDP로 병리 WSI 모델을 분산 학습하고, WSI 500장 이상을 처리하는 파이프라인을 만들었으며, "
        "식약처(MFDS)에 인허가를 신청한 제품의 모델 검증에 참여했습니다. H&amp;E 슬라이드만으로 Oncotype DX 재발 위험군을 "
        "예측한 2개 병원 125례 연구의 제1저자입니다. 현재 오믹스에이아이에서는 단백체 파운데이션 모델을 LoRA/PEFT로 "
        "미세조정하고, 이와 별개로 상용 LLM API를 쓰는 단백체 분석 도구를 만들어 사내에서 약 9개월 운영했습니다."),
    "order": ORDER,
    "pubs": PUBS_MED,
    "h_pubs": "대표 연구",
    "scholar_note": "전체 목록은 Google Scholar · 인용 62회 · h-index 5 · 2026년 11월 기준",
    "h_exp": "경력",
    "h_proj": "의료 영상 프로젝트",
    "h_edu": "학력",
    "h_skills": "기술 스택",
    "h_awards": "수상 · 국가 과제",
    "h_service": "학회 발표 · 학술 활동",
    "jobs": [
        ("오믹스에이아이(OMIXAI, 구 래디센)", "2025.02 – 현재", "AI 리서처 · 서울", [
            "단백체 파운데이션 모델을 LoRA/PEFT로 미세조정해 약물 반응 예측 모델 개발. 프로테오믹스·RNA·H&amp;E를 통합한 "
            "멀티오믹스 R&amp;D의 기술 리드(8인 팀: 단백체 분석 4명·AI 4명), 독립 외부 코호트로 모델 검증",
            "LLM 기반 단백체 분석 도구 설계·구현(FastAPI·Next.js·LangChain, GPT-4o/Gemini API 활용, Enrichr·STRING 분석, "
            "PDF 리포트, 결과 질의응답). 사내 서버에 배포해 약 9개월 운영",
            "H&amp;E 기반 유전자 발현 예측 모델 MoSPR 공동 제1저자(프리프린트, 코드 공개): CPNN을 참고해 검증 방법과 "
            "비교 모델을 직접 설계·선정하고, 베이스라인을 포함한 실험의 절반 수행",
        ]),
        ("딥바이오(Deep Bio)", "2021.03 – 2025.01", "AI 리서처 · 서울", [
            "PyTorch DDP/FSDP 분산 학습으로 병리 WSI 모델 학습, Docker 기반 학습 서버 자동화 도구 개발",
            "WSI 500장 이상을 처리하는 다기관 데이터 파이프라인 구축",
            "식약처(MFDS)에 인허가를 신청한 의료 AI 제품의 출시 전 모델 검증과 인허가 문서 작성 참여",
            "Oncotype DX 재발 점수 위험군 예측 연구 제1저자(연구 설계·논문 작성): H&amp;E 슬라이드만으로 2개 병원 125례를 저·중·고위험군으로 "
            "분류(민감도 0.86 / 0.75 / 0.53, Scientific Reports 2025)",
            "림프절 전이 검출 모델 개발, 팀원들과 KPIs 2024 챌린지 사구체 분할 모델 개발(MICCAI 2024, 전체 슬라이드 트랙 2위)",
        ]),
        ("누리콘", "2021", "인턴 · 판교", [
            "주차장 화재 감지 영상 AI 시스템 개발",
        ]),
    ],
    "projects": [
        ("CT 뇌출혈 검출", "서울과기대 × SK / 아주대병원 · 2019",
         "뇌출혈 분할(U-Net, Dice&nbsp;0.66, 테스트 50명)과 슬라이스 분류(정확도&nbsp;0.90, 테스트 143명). 외부 RSNA "
         "데이터에서도 순위 성능이 유지됐고, class-activation map으로 모델이 출혈 부위를 보고 판단하는지 점검"),
    ],
    "education": [
        ("서울과학기술대학교 · 데이터사이언스 석사", "2019 – 2021",
         "지도교수: 황상흠 · 석사 논문: 「영역분할 모델 성능향상을 위한 대조적 손실함수의 활용」"),
        ("대전대학교 · 정보보안학과 학사", "2012 – 2019", ""),
    ],
    "skills": [
        ("학습", "PyTorch, DDP / FSDP, HuggingFace, PEFT / LoRA, Accelerate"),
        ("의료 영상", "병리 WSI(OpenSlide, QuPath, WSI 타일링), CLAM / 약지도 MIL, UNI · CONCH · Virchow, CT 분할(U-Net)"),
        ("검증", "기관 분리·외부 코호트 검증, 사전 지정 프로토콜, 교란 변수 점검, SHAP, class-activation map"),
        ("시스템", "Python, Docker, Slurm, MLflow, W&amp;B, FastAPI, Next.js, LangChain(LLM API), SQL, Git"),
    ],
    "awards": [
        ("KPIs 2024 챌린지(MICCAI 2024) · 전체 슬라이드 트랙", "2위 · 사구체 분할 · 딥바이오 팀"),
        ("NVIDIA Agentic AI 해커톤 2026", "1위 · FlyGate(신약 탐색·약물 안전성 감시 에이전트) · 5인 팀"),
        ("국가 R&amp;D 과제", "참여연구원 3건(국립암센터, IPET, 딥바이오 주관) · 2021 – 2030"),
    ],
    "service": [
        ("AACR 2022·2023, USCAP 2022 포스터 발표", "유방암 병리 AI 연구 제1저자 3편"),
        ("BIOINFO/GIW ISCB-Asia 2026 포스터 발표", "H&amp;E 기반 분자 예측의 대체 가능성 평가 · 공동 제1저자·교신저자"),
        ("ML4H 2026(Machine Learning for Health)", "리뷰어 · Findings 논문 채택(공저자·발표자)"),
        ("코드잇 AI 커리어·프로젝트 멘토", "2025 – 현재 · 1:1 멘토링 30명 이상 · 프로젝트 팀 8개 이상"),
    ],
}

EDITIONS_MED = {"MED_KO": MED_KO}
