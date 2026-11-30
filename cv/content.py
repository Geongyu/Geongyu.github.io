# -*- coding: utf-8 -*-
"""Geongyu Lee: CV content, three languages.
Publication titles are verbatim as published (DOI / arXiv page) and stay in English in
every edition; talk titles stay in their original language in every edition (the KIIE
talk is Korean). Only surrounding labels and prose are localised (PUBS extras are
per-language dicts: {"en": ..., "ko": ..., "ja": ...}).
"""

# Each edition links to Scholar in its own interface language ("scholar" key below).
SCHOLAR = "https://scholar.google.com/citations?user=43BuluYAAAAJ"

# Shared across languages: (title, venue, extra); extra is localised per edition.
# Order: first / co-first author first, then the rest newest first.
PUBS = [
    ("Assessing the risk of recurrence in early-stage breast cancer through H&amp;E stained whole slide images.",
     "Scientific Reports 15, 35069, 2025.",
     {"en": "First author · doi.org/10.1038/s41598-025-16679-x",
      "ko": "제1저자 · doi.org/10.1038/s41598-025-16679-x",
      "ja": "筆頭著者 · doi.org/10.1038/s41598-025-16679-x"}),
    ("MoSPR: Histology-to-Gene Expression Prediction with Morpho-Spatial Macrostates and Low-Rank Molecular Programs.",
     "Preprint, 2026 · under review.",
     {"en": "Co-first author · arXiv:2609.34280 · code released",
      "ko": "공동 제1저자 · arXiv:2609.34280 · 코드 공개",
      "ja": "共同筆頭著者 · arXiv:2609.34280 · コード公開"}),
    ("Artificial intelligence–driven digital pathology in urological cancers: current trends and future directions.",
     "Prostate International 13(4), 181–190, 2025.",
     {"en": "Review · co-first author · doi.org/10.1016/j.prnil.2025.02.002",
      "ko": "리뷰 논문 · 공동 제1저자 · doi.org/10.1016/j.prnil.2025.02.002",
      "ja": "総説 · 共同筆頭著者 · doi.org/10.1016/j.prnil.2025.02.002"}),
    ("A reliability map for per-gene multiome RNA velocity parameters in single-cell kinetics.",
     "ML4H 2026, Findings track.",
     {"en": "Accepted paper · poster presentation · co-author, presenter · also oral at BIOINFO/GIW ISCB-Asia 2026",
      "ko": "논문 채택 · 포스터 발표 · 공저자·발표자 · BIOINFO/GIW ISCB-Asia 2026 구두 발표 채택",
      "ja": "論文採択 · ポスター発表 · 共著者・発表者 · BIOINFO/GIW ISCB-Asia 2026 口頭発表(採択)"}),
    ("KPIs 2024 challenge: Advancing glomerular segmentation from patch- to slide-level.",
     "Medical Image Analysis 114, 104234, 2026.",
     {"en": "Challenge report · co-author · team 2nd place, whole-slide track · doi.org/10.1016/j.media.2026.104234",
      "ko": "챌린지 결과 논문 · 공저자 · 전체 슬라이드 트랙 2위(딥바이오 팀) · doi.org/10.1016/j.media.2026.104234",
      "ja": "チャレンジ報告論文 · 共著者 · WSIレベル部門でチーム2位 · doi.org/10.1016/j.media.2026.104234"}),
    ("AI-guided deep visual proteomics reveals recurrence-associated morpho-molecular signatures within triple-negative breast cancers.",
     "Preprint, 2026.",
     {"en": "Co-author · arXiv:2608.03145",
      "ko": "공저자 · arXiv:2608.03145",
      "ja": "共著者 · arXiv:2608.03145"}),
    ("A Computationally Efficient Multi-Section Whole Slide Image Analysis for Capturing Prostate Cancer Multifocality in Biochemical Recurrence Prediction.",
     "Preprint, 2026.",
     {"en": "Co-author · arXiv:2603.20273",
      "ko": "공저자 · arXiv:2603.20273",
      "ja": "共著者 · arXiv:2603.20273"}),
    ("G2L: From Giga-Scale to Cancer-Specific Large-Scale Pathology Foundation Models via Knowledge Distillation.",
     "AAAI 2026 Workshop (W3PHIAI).",
     {"en": "Accepted paper · oral (presented by a co-author) · co-author · arXiv:2510.11176",
      "ko": "논문 채택 · 구두 발표(공저자 발표) · 공저자 · arXiv:2510.11176",
      "ja": "論文採択 · 口頭発表(共著者による発表) · 共著者 · arXiv:2510.11176"}),
    ("MurSS: A Multi-Resolution Selective Segmentation Model for Breast Cancer.",
     "Bioengineering 11(5), 463, 2024.",
     {"en": "Co-author · doi.org/10.3390/bioengineering11050463",
      "ko": "공저자 · doi.org/10.3390/bioengineering11050463",
      "ja": "共著者 · doi.org/10.3390/bioengineering11050463"}),
    ("Supervised Contrastive Embedding for Medical Image Segmentation.",
     "IEEE Access 9, 138403–138414, 2021.",
     {"en": "Co-author · doi.org/10.1109/ACCESS.2021.3118694",
      "ko": "공저자 · doi.org/10.1109/ACCESS.2021.3118694",
      "ja": "共著者 · doi.org/10.1109/ACCESS.2021.3118694"}),
]

# Contact line: (label, url) tuples render as links; plain strings render as text.
# The public CV lists email but no phone number (owner's request).
def contact(scholar_url):
    return [
        ("rjsrb365@gmail.com", "mailto:rjsrb365@gmail.com"),
        ("geongyu.github.io", "https://geongyu.github.io"),
        ("github.com/Geongyu", "https://github.com/Geongyu"),
        ("Google Scholar", scholar_url),
    ]

EN = {
    "lang": "en",
    "name": "Geongyu Lee",
    "native": "이건규 · イ・ゴンギュ",
    "role": "Machine Learning Researcher · Computational Pathology × Multi-Omics",
    "scholar": SCHOLAR + "&hl=en",
    "contact": contact(SCHOLAR + "&hl=en") + ["Seoul, Republic of Korea"],
    "summary": (
        "I develop machine learning models that predict molecular measurements from pathology slides and, in my "
        "current industry work, drug response from proteomics. I focus on whether these predictions remain valid "
        "at new hospitals and for drugs not seen in training. I have 5+ years of industry R&amp;D experience, and "
        "at Deep Bio I contributed to pre-deployment model validation for a medical-AI product submitted to "
        "Korea's Ministry of Food and Drug Safety (MFDS)."),
    "h_pubs": "Selected Publications",
    "scholar_note": "Google Scholar · 62 citations · h-index 5 · i10-index 3 · as of Nov 2026",
    "h_exp": "Experience",
    "h_proj": "Selected Projects",
    "h_edu": "Education",
    "h_skills": "Skills",
    "h_awards": "Awards &amp; Funded Research",
    "h_talks": "Conference Presentations",
    "jobs": [
        ("OMIXAI (formerly RadiSen)", "Feb 2025 – Present", "AI Researcher · Seoul", [
            "Technical lead for multi-omics R&amp;D combining proteomics, RNA and H&amp;E to predict drug response in an 8-person team (4 proteomics, 4 AI); fine-tuned proteomic foundation models with LoRA/PEFT and reproduced a molecular foundation model (MiniMol) with pretraining-data scaling experiments.",
            "Developed the drug-recommendation algorithm for a veterinary-oncology CDSS (IPET national R&amp;D) and externally validated drug-response models on an independent human-sarcoma cohort (drug ranking held moderately; weak cell-line ranking improved).",
            "Built an LLM-based proteomics auto-insight system (FastAPI, Next.js, LangChain; Enrichr/STRING, PDF reports, Q&amp;A), deployed in-house for ~9 months, plus a prototype that interprets model predictions and SHAP values.",
            "Planned and ran OMIXAI's Arc Institute Virtual Cell Challenge entry (CRISPR-knockdown response in pluripotent stem cells).",
            "Co-first author of MoSPR (gene expression from H&amp;E, code released): designed the evaluation protocol and chose the comparison models following CPNN; ran half of the experiments. Ranked 1st of 15 in the paper's benchmark (three TCGA cancers).",
        ]),
        ("Deep Bio", "Mar 2021 – Jan 2025", "AI Researcher · Seoul", [
            "First-authored a two-hospital study (n=125) predicting Oncotype DX recurrence-score risk groups from H&amp;E slides alone (Scientific Reports 2025; sensitivity 0.86 / 0.75 / 0.53 for low / intermediate / high risk). Built a WSI pipeline that processed 500+ slides.",
            "Developed a lymph-node metastasis detection model and, with the Deep Bio team, the glomerular segmentation model for the KPIs 2024 Challenge at MICCAI 2024 (2nd place, whole-slide track). Co-authored the challenge report (Medical Image Analysis, 2026).",
            "Led prostate metastasis and recurrence-risk modeling, incl. lymph-node metastasis detection (unpublished).",
            "Contributed to pre-deployment model validation and regulatory documentation for a medical-AI product submitted to Korea's MFDS; built Docker server automation and ran DDP/FSDP training.",
        ]),
        ("Nuricon", "2021", "Intern · Pangyo", [
            "Built a parking-lot fire-detection AI system.",
        ]),
    ],
    "projects": [
        ("Veterinary oncology CDSS: drug recommendation for canine cancer", "OMIXAI · IPET national R&amp;D · 2026–2030",
         "Drug-recommendation algorithm for canine cancer toward a clinical decision-support system (internal R&amp;D, unpublished)."),
        ("Brain-hemorrhage detection on CT", "SeoulTech × SK / Ajou Univ. Hospital · 2019",
         "Hemorrhage segmentation (U-Net, Dice&nbsp;0.66, 50 test patients) and slice classification (accuracy&nbsp;0.90, 143 patients). Ranking performance held on the external RSNA set; class-activation maps confirmed the model looked at the bleed."),
    ],
    "education": [
        ("M.S. Data Science · Seoul National University of Science and Technology (SeoulTech)", "2019 – 2021",
         "Advisor: Prof. Sangheum Hwang · Thesis: “Utilizing Feature-wise Contrastive Loss for Improving Segmentation Performance.”"),
        ("B.S. Information Security · Daejeon University", "2012 – 2019", "Incl. ROKA military service (Oct 2013 – Jul 2015) and a ~4-month English semester at Asia Pacific University, Kuala Lumpur (2015)."),
    ],
    "skills": [
        ("Deep Learning", "PyTorch, HuggingFace, PEFT / LoRA, Accelerate, DDP / FSDP"),
        ("Pathology", "OpenSlide, QuPath, CLAM / weakly-supervised MIL, UNI · CONCH · Virchow, WSI tiling"),
        ("Bio / Omics", "scanpy · AnnData, single-cell perturbation, proteomic &amp; molecular representation learning (GNN, RDKit), ADMET"),
        ("MLOps &amp; Languages", "Python, R, SQL, Bash, Docker, Slurm, W&amp;B, MLflow, FastAPI, Git"),
    ],
    "awards": [
        ("NVIDIA Agentic AI Hackathon 2026",
         "1st place · FlyGate drug-discovery agent · team of 5"),
        ("KPIs 2024 Challenge · Whole-Slide Track",
         "2nd place · glomerular segmentation, held in conjunction with MICCAI 2024 · results published in Medical Image Analysis 2026"),
        ("Pan-Sarcoma Proteogenomic Profiling for Precision Oncology",
         "National Cancer Center Korea · international · human (Kyung Hee Univ. Med. Ctr.) + canine (Konkuk Univ. Vet. Med., overseas cancer center) · 2025–2028 · Participating Researcher"),
        ("Virtual-Cell CDSS for Veterinary Oncology",
         "IPET / Ministry of Agriculture · 2026–2030 (ongoing) · Participating Researcher"),
        ("General-Purpose AI for Cancer Pathology Diagnosis",
         "Lead: Deep Bio · National R&amp;D · program 2021–2025 · Participating Researcher, Apr 2021 – Jan 2025"),
    ],
    "h_service": 'Community &amp; Service',
    "service": [
        ('Research member, Pseudo Lab', 'Season 12 AutoBioX (2 studies at BIOINFO/GIW ISCB-Asia 2026) · Season 13 Falsify (ongoing)'),
        ('Reviewer, ML4H 2026 (Machine Learning for Health)', '2026'),
        ('AI Career &amp; Project Mentor, Codeit', '2025 – Present · part-time · 30+ mentees 1:1, 8+ project teams across 3 cohorts'),
        ('Co-author, two Korean e-books on AI drug discovery (BOOKK)', '2026 · wrote the AI and math parts'),
    ],
    "talks": [
        ('Predictability is not substitutability: a cost-of-substitution framework for H&amp;E-based molecular prediction across 5 cancers', 'BIOINFO/GIW ISCB-Asia 2026 · Accepted poster · Co-first &amp; corresponding author · doi.org/10.5281/zenodo.24068874'),
        ('Predicting Protein Receptor Status from H&amp;E-stained Images in Breast Cancer', 'AACR Annual Meeting 2023 · Poster · First author'),
        ('Recurrence Risk Prediction Based on Automatic Histologic Analysis of Breast Cancer Using Whole Slide Images', 'AACR Annual Meeting 2022 · Poster · First author'),
        ('A Deep Learning based Pancreatic Adenocarcinoma Survival Prediction Model Applicable to Adenocarcinoma of Other Organs', 'AACR Annual Meeting 2022 · Poster · Co-author'),
        ('Automatic Histological Grading of Breast Cancer Resection Tissue', 'USCAP Annual Meeting 2022 · Poster · First author'),
        ('Breast Cancer Survival Analysis through the Extracted Feature from the Prostate Diagnosis Model', 'USCAP Annual Meeting 2022 · Poster · Co-author'),
        ('영역분할 모델 성능 향상을 위한 대조적 손실 함수의 활용 (Utilizing a contrastive loss to improve segmentation model performance)', 'KIIE Fall Conference 2020 · Oral · First author'),
    ],
}

KO = {
    "lang": "ko",
    "name": "이건규",
    "native": "Geongyu Lee",
    "role": "머신러닝 리서처 · 크로스모달 학습 / 신뢰성 높은 예측 / Computational Pathology × 멀티오믹스",
    "scholar": SCHOLAR + "&hl=ko",
    "contact": contact(SCHOLAR + "&hl=ko") + ["대한민국 서울"],
    "summary": (
        "병리 슬라이드로 분자 정보를 예측하는 머신러닝 모델을 연구하며, 현 직장에서는 프로테오믹스로 약물 반응을 "
        "예측하는 모델도 개발합니다. 외부 병원 데이터나 학습에 없던 약물에서도 예측 성능이 유지되는지 검증하는 데 집중합니다. "
        "산업계 R&amp;D 경력은 5년 이상이며, 딥바이오에서는 식약처에 인허가를 신청한 의료 AI 제품의 출시 전 모델 "
        "검증에 참여했습니다."),
    "h_pubs": "주요 논문",
    "scholar_note": "Google Scholar · 인용 62회 · h-index 5 · i10-index 3 · 2026년 11월 기준",
    "h_exp": "경력",
    "h_proj": "대표 프로젝트",
    "h_edu": "학력",
    "h_skills": "기술 스택",
    "h_awards": "수상 및 연구과제",
    "h_talks": "학회 발표",
    "jobs": [
        ("OMIXAI(구 래디센)", "2025.02 – 현재", "AI 리서처 · 서울", [
            "프로테오믹스·RNA와 H&amp;E 병리를 통합한 약물 반응 예측 멀티오믹스 모델 R&amp;D 기술 리드(진행 중, 8인 팀: 단백체 분석 4명·AI 4명), 단백체 파운데이션 모델 LoRA/PEFT 미세조정, 분자 파운데이션 모델(MiniMol) 사전학습 재현 및 데이터 규모 실험",
            "수의 종양 CDSS(IPET 국가 R&amp;D)용 반려견 종양 약물 추천 알고리즘 개발, Pan-Sarcoma 과제에서 독립 사람 육종 코호트로 약물 반응 모델 외부검증(약물 간 순위 예측 일정 수준 유지, 낮았던 세포주 간 순위는 약물별 상호작용 항으로 개선)",
            "LLM 기반 단백체 자동 해석 시스템 설계·구현(FastAPI·Next.js·LangChain, GPT-4o/Gemini, Enrichr·STRING 연동, PDF 리포트, 결과 질의응답), 사내 서버 배포 후 약 9개월 운영, 모델 예측·SHAP 기여도 해석 프로토타입 구현",
            "Arc Institute Virtual Cell Challenge에 OMIXAI 팀으로 참가해 기획과 실험을 직접 수행(만능줄기세포 CRISPR 녹다운 반응 예측)",
            "H&amp;E 기반 유전자 발현 예측 모델 MoSPR 공동 제1저자, CPNN을 참고해 검증 방법과 비교 모델을 직접 설계·선정하고 베이스라인 비교 등 실험 절반 담당(논문 벤치마크 15개 비교 모델 중 유전자별 PCC 1위, TCGA 3개 암종, 프리프린트·코드 공개)",
            "G2L 논문(AAAI 2026 워크숍 W3PHIAI 구두 발표) 및 삼중음성 유방암 공간 프로테오믹스 프리프린트(2026) 공저자",
        ]),
        ("딥바이오", "2021.03 – 2025.01", "AI 리서처 · 서울", [
            "H&amp;E 슬라이드만으로 Oncotype DX 재발 점수 위험군을 예측한 2개 병원 125례 연구 제1저자(Scientific Reports 2025, 저·중·고위험군 민감도 0.86 / 0.75 / 0.53), WSI 500장 이상 처리 파이프라인 구축",
            "림프절 전이 검출 모델 개발, 팀원들과 KPIs 2024 챌린지 사구체 분할 모델 개발(전체 슬라이드 트랙 2위, MICCAI 2024), 챌린지 결과 논문(Medical Image Analysis, 2026) 공저자",
            "전립선암 전이·재발 위험 모델링 프로젝트 주도(림프절 전이 모델 포함, 사내·미발표)",
            "AACR(2022, 2023)·USCAP(2022)에서 유방암 병리 AI 연구 제1저자 발표, 췌장암·유방암 생존 예측 포스터 공저자",
            "식약처(MFDS) 인허가를 신청한 의료 AI 제품의 출시 전 모델 검증과 인허가 문서 작성에 참여, Docker 기반 사내 서버 자동화 도구 개발, DDP/FSDP 분산 학습 운용",
        ]),
        ("누리콘", "2021", "인턴 · 판교", [
            "주차장 화재 감지 AI 시스템 개발",
        ]),
    ],
    "projects": [
        ("수의 종양 CDSS: 반려견 종양 약물 추천", "OMIXAI · 농림식품기술기획평가원(IPET) 국가 R&amp;D · 2026 – 2030",
         "임상 의사결정 지원 시스템(CDSS)용 반려견 종양 약물 추천 알고리즘 개발(사내 R&amp;D·미공개)"),
        ("CT 뇌출혈 검출", "서울과기대 × SK / 아주대병원 · 2019",
         "뇌출혈 분할(U-Net, Dice&nbsp;0.66, 테스트 50명)과 슬라이스 분류(정확도&nbsp;0.90, 테스트 143명), 외부 RSNA 데이터에서도 순위 성능 유지, class-activation map으로 모델이 출혈 부위를 보고 판단하는지 점검"),
    ],
    "education": [
        ("서울과학기술대학교(SeoulTech) · 데이터사이언스 석사", "2019 – 2021",
         "지도교수: 황상흠 · 석사 논문: 「영역 분할 모델의 성능 향상을 위한 대조적 손실함수의 활용」"),
        ("대전대학교 · 정보보안학과 학사", "2012 – 2019", "2018 ICT 학점연계 현장실습: 아이렉스넷(대전, IoT 기업) 제품 앱 QA/QC(2018.03 – 06)"),
    ],
    "skills": [
        ("딥러닝", "PyTorch, HuggingFace, PEFT / LoRA, Accelerate, DDP / FSDP"),
        ("디지털 병리", "OpenSlide, QuPath, CLAM / weakly-supervised MIL, UNI · CONCH · Virchow, WSI 타일링"),
        ("바이오 / 오믹스", "scanpy · AnnData, 단일세포 섭동, 프로테옴·분자 표현 학습(GNN, RDKit), ADMET"),
        ("MLOps &amp; 언어", "Python, R, SQL, Bash, Docker, Slurm, W&amp;B, MLflow, FastAPI, Git"),
    ],
    "awards": [
        ("NVIDIA Agentic AI 해커톤 2026",
         "1위 · 신약 탐색 에이전트 FlyGate · 5인 팀"),
        ("KPIs 2024 챌린지 · 전체 슬라이드 트랙",
         "2위 · 사구체 분할 · MICCAI 2024 연계 개최 · 결과 논문 Medical Image Analysis 2026 게재"),
        ("정밀종양학을 위한 Pan-Sarcoma 프로테오지노믹스 프로파일링",
         "국립암센터 한미암공동연구사업 · 국제 공동연구 · 사람 육종(경희대학교 의료원) + 반려견 종양(건국대 수의대 · 해외 암센터) · 2025 – 2028 · 참여연구원"),
        ("수의 종양학을 위한 버추얼 셀 CDSS",
         "농림식품기술기획평가원(IPET) · 2026 – 2030(수행 중) · 참여연구원"),
        ("암 병리 진단용 범용 AI 개발·상용화",
         "딥바이오 주관 · 국가 R&amp;D · 과제 기간 2021 – 2025 · 참여연구원(2021.04 – 2025.01)"),
    ],
    "h_service": '학술·커뮤니티 활동',
    "service": [
        ("가짜연구소 13기 Falsify 연구원(러너)", "2026.10 – 2027.01(진행 중) · 논문 검증용 레드팀·블루팀 벤치마크 · 파일럿 문제 제작, 가이드 글 11편 작성"),
        ('가짜연구소(Pseudo Lab) 12기 AutoBioX(AI Agents for End-to-End Bio Research) 연구 멤버(러너)', '2026 · 수료 · 연구 2편 <span class="nw">BIOINFO/GIW ISCB-Asia 2026</span> 채택, 이후 1편 ML4H 2026 Findings 채택'),
        ('ML4H(Machine Learning for Health Symposium) 리뷰어', '2026'),
        ('코드잇 AI 커리어·프로젝트 멘토', '2025 – 현재 · 파트타임 · 멘티 30명 이상 1:1 멘토링, 3개 기수 프로젝트 팀 8개 이상 지도'),
        ('AI 신약개발 전자책 2권 공저(부크크)', '2026 · 《질병의 신호를 읽어라》《약이 될 분자를 찾아라》 · AI·수학 파트 집필 · OMIXAI 동료들과 업무 외 시간에 자발적으로 진행'),
    ],
    "talks": [
        ('Predictability is not substitutability: a cost-of-substitution framework for H&amp;E-based molecular prediction across 5 cancers', 'BIOINFO/GIW ISCB-Asia 2026 · 포스터 발표 채택 · 공동 제1저자·교신저자 · doi.org/10.5281/zenodo.24068874'),
        ('Predicting Protein Receptor Status from H&amp;E-stained Images in Breast Cancer', 'AACR 연례학술대회 2023 · 포스터 발표 · 제1저자'),
        ('Recurrence Risk Prediction Based on Automatic Histologic Analysis of Breast Cancer Using Whole Slide Images', 'AACR 연례학술대회 2022 · 포스터 발표 · 제1저자'),
        ('A Deep Learning based Pancreatic Adenocarcinoma Survival Prediction Model Applicable to Adenocarcinoma of Other Organs', 'AACR 연례학술대회 2022 · 포스터 발표 · 공저자'),
        ('Automatic Histological Grading of Breast Cancer Resection Tissue', 'USCAP 연례학술대회 2022 · 포스터 발표 · 제1저자'),
        ('Breast Cancer Survival Analysis through the Extracted Feature from the Prostate Diagnosis Model', 'USCAP 연례학술대회 2022 · 포스터 발표 · 공저자'),
        ('영역분할 모델 성능 향상을 위한 대조적 손실 함수의 활용', '대한산업공학회 추계학술대회 2020 · 구두 발표 · 제1저자'),
    ],
}

JA = {
    "lang": "ja",
    "name": "イ・ゴンギュ",
    "native": "Geongyu Lee · 이건규",
    "role": "機械学習リサーチャー · クロスモーダル学習 / 信頼できる予測 / Computational Pathology × マルチオミクス",
    "scholar": SCHOLAR + "&hl=ja",
    "contact": contact(SCHOLAR + "&hl=ja") + ["韓国・ソウル"],
    "summary": (
        "病理画像から分子情報を予測する機械学習モデルを研究し、現職ではプロテオミクスから薬剤応答を予測するモデルも開発しています。"
        "学習データに含まれない施設や薬剤でも予測が有効かどうかの検証に力を入れています。"
        "企業でのR&amp;D経験は5年以上で、Deep Bioでは韓国食品医薬品安全処(MFDS)に承認申請された医療AI製品の"
        "実運用前モデル検証に貢献しました。"),
    "h_pubs": "主要論文",
    "scholar_note": "Google Scholar · 被引用数 62 · h-index 5 · i10-index 3 · 2026年11月時点",
    "h_exp": "職務経歴",
    "h_proj": "主なプロジェクト",
    "h_edu": "学歴",
    "h_skills": "スキル",
    "h_awards": "受賞・研究課題",
    "h_talks": "学会発表",
    "jobs": [
        ("OMIXAI (旧RadiSen)", "2025.02 – 現在", "AIリサーチャー · ソウル", [
            "プロテオミクス・RNA・H&amp;Eを統合した薬剤応答予測のマルチオミクス研究開発の技術リードを担当(プロテオーム解析4名・AI 4名の8人チーム)、プロテオーム基盤モデルのLoRA/PEFT微調整、分子基盤モデル(MiniMol)の事前学習再現とデータ量実験",
            "獣医腫瘍CDSS(IPET国家R&amp;D)向けに犬の腫瘍の薬剤推薦アルゴリズムを開発し、Pan-Sarcoma課題では独立したヒト肉腫コホートで薬剤応答モデルを外部検証(薬剤間の順位予測は一定水準を維持、低かった細胞株間の順位は薬剤別交互作用項で改善)",
            "LLMベースのプロテオミクス自動解釈システムを設計・実装(FastAPI・Next.js・LangChain、Enrichr・STRING、PDFレポート、質疑応答)、社内で約9か月運用、モデル予測とSHAPの解釈プロトタイプも実装",
            "Arc Institute Virtual Cell ChallengeへのOMIXAI参加を企画から実験まで担当(多能性幹細胞のCRISPRノックダウン応答予測)",
            "H&amp;E画像から遺伝子発現を予測するMoSPR論文の共同筆頭著者。CPNNを参考に検証方法と比較モデルを自ら設計・選定し、ベースライン比較を含む実験の約半分を担当(TCGA 3がん種での論文内比較で遺伝子別PCCが15手法中1位)",
            "G2L論文(AAAI 2026 ワークショップ W3PHIAI 口頭発表)およびトリプルネガティブ乳がんの空間プロテオミクス研究(プレプリント、2026)の共著者",
        ]),
        ("Deep Bio", "2021.03 – 2025.01", "AIリサーチャー · ソウル", [
            "H&amp;E画像のみからOncotype DX再発スコアのリスク群を予測した2施設・125例の研究の筆頭著者(Scientific Reports 2025、<span class=\"nw\">低・中・高リスクの感度</span> 0.86 / 0.75 / 0.53)。WSIパイプラインを構築し、500枚以上のスライドを処理",
            "リンパ節転移検出モデルの開発、Deep BioチームでのKPIs 2024チャレンジ向け糸球体セグメンテーションモデルの開発(WSIレベル部門2位、MICCAI&nbsp;2024)。チャレンジ報告論文(Medical Image Analysis、2026)の共著者",
            "前立腺がんの転移・再発リスクモデリングのプロジェクトを主導(リンパ節転移モデルを含む、社内・未発表)",
            "AACR(2022、2023)・USCAP(2022)で乳がん病理AI研究を筆頭著者として発表。膵臓がん・乳がん生存予測ポスターの共著者",
            "MFDSに承認申請された医療AI製品の実運用前検証と申請文書作成に貢献、Dockerによるサーバー自動化とDDP/FSDP分散学習",
        ]),
        ("Nuricon", "2021", "インターン · 板橋(パンギョ)", [
            "駐車場向け火災検知AIシステムの開発",
        ]),
    ],
    "projects": [
        ("獣医腫瘍CDSS：犬の腫瘍に対する薬剤推薦", "OMIXAI · 農林食品技術企画評価院(IPET)国家R&amp;D · 2026–2030",
         "臨床意思決定支援システム(CDSS)に向けた犬の腫瘍の薬剤推薦アルゴリズムを開発(社内R&amp;D・未公開)"),
        ("CT脳出血検出", "ソウル科学技術大学 × SK / 亜洲大学校病院 · 2019",
         "脳出血セグメンテーション(U-Net、Dice&nbsp;0.66、テスト50名)とスライス分類(正解率&nbsp;0.90、テスト143名)。外部RSNAデータでも順位性能を維持し、class-activation mapで出血部位に基づく判断を確認"),
    ],
    "education": [
        ("修士(データサイエンス) · ソウル科学技術大学校(SeoulTech)", "2019 – 2021",
         "指導教員：ファン・サンフム教授 · 修士論文：「Utilizing Feature-wise Contrastive Loss for Improving Segmentation Performance」"),
        ("学士(情報セキュリティ) · 大田大学校", "2012 – 2019", "兵役(韓国陸軍 ROKA、2013年10月 – 2015年7月)と、マレーシア・クアラルンプールのAsia Pacific University(APU)での1学期の英語研修(2015年、約4か月)を含む"),
    ],
    "skills": [
        ("深層学習", "PyTorch, HuggingFace, PEFT / LoRA, Accelerate, DDP / FSDP"),
        ("病理", "OpenSlide, QuPath, CLAM / weakly-supervised MIL, UNI · CONCH · Virchow, WSIタイリング"),
        ("バイオ / オミクス", "scanpy · AnnData, シングルセル摂動, プロテオーム・分子表現学習(GNN, RDKit), ADMET"),
        ("MLOps・言語", "Python, R, SQL, Bash, Docker, Slurm, W&amp;B, MLflow, FastAPI, Git"),
    ],
    "awards": [
        ("NVIDIA Agentic AIハッカソン2026",
         "1位 · 創薬エージェントFlyGate · 5人チーム"),
        ("KPIs 2024チャレンジ · WSIレベル部門",
         "2位 · 糸球体セグメンテーション · MICCAI 2024 併催 · Medical Image Analysis 2026 掲載"),
        ("精密腫瘍学に向けたPan-Sarcomaプロテオゲノムプロファイリング",
         "国立がんセンター 韓米がん共同研究事業 · 国際共同研究 · ヒト肉腫(慶熙大学校医療院)+犬の腫瘍(建国大学校獣医科大学・海外のがんセンター) · 2025–2028 · 研究員として参画"),
        ("獣医腫瘍学に向けたバーチャルセルCDSS",
         "農林食品技術企画評価院(IPET) · 2026–2030(進行中) · 研究員として参画"),
        ("がん病理診断向け汎用AIの開発・実用化",
         "代表機関：Deep Bio · 国家R&amp;D · 事業期間 2021–2025 · 研究員として参画(2021.04 – 2025.01)"),
    ],
    "h_service": 'コミュニティ・学術貢献',
    "service": [
        ("Pseudo Lab シーズン13 Falsify 研究メンバー(ランナー)", "2026 – 進行中 · 論文検証ベンチマーク · パイロット問題作成、ガイド記事11本"),
        ('Pseudo Lab シーズン12「AutoBioX: AI Agents for End-to-End Bio Research」研究メンバー(ランナー)', '2026 · 修了 · 研究2件が<span class="nw">BIOINFO/GIW ISCB-Asia 2026</span>に採択、その後1件がML4H 2026 Findingsに採択'),
        ('ML4H 2026(Machine Learning for Health Symposium)査読者', '2026'),
        ('AIキャリア・プロジェクトメンター(Codeit)', '2025 – 現在 · 非常勤 · メンティー30名以上への1対1メンタリング、3期にわたり8チーム以上のプロジェクトを指導'),
        ('AI創薬に関する韓国語電子書籍2冊を共著(BOOKK)', '2026 · 『질병의 신호를 읽어라』『약이 될 분자를 찾아라』 · AI・数学パートを執筆 · OMIXAIの同僚と業務外の自主プロジェクト'),
    ],
    "talks": [
        ('Predictability is not substitutability: a cost-of-substitution framework for H&amp;E-based molecular prediction across 5 cancers', 'BIOINFO/GIW ISCB-Asia 2026 · ポスター発表(採択) · 共同筆頭・責任著者 · doi.org/10.5281/zenodo.24068874'),
        ('Predicting Protein Receptor Status from H&amp;E-stained Images in Breast Cancer', 'AACR年次総会 2023 · ポスター発表 · 筆頭著者'),
        ('Recurrence Risk Prediction Based on Automatic Histologic Analysis of Breast Cancer Using Whole Slide Images', 'AACR年次総会 2022 · ポスター発表 · 筆頭著者'),
        ('A Deep Learning based Pancreatic Adenocarcinoma Survival Prediction Model Applicable to Adenocarcinoma of Other Organs', 'AACR年次総会 2022 · ポスター発表 · 共著者'),
        ('Automatic Histological Grading of Breast Cancer Resection Tissue', 'USCAP年次総会 2022 · ポスター発表 · 筆頭著者'),
        ('Breast Cancer Survival Analysis through the Extracted Feature from the Prostate Diagnosis Model', 'USCAP年次総会 2022 · ポスター発表 · 共著者'),
        ('영역분할 모델 성능 향상을 위한 대조적 손실 함수의 활용 (セグメンテーションモデルの性能向上に向けた対照損失関数の活用)', '韓国産業工学会 秋季学術大会 2020 · 口頭発表 · 筆頭著者'),
    ],
}

EDITIONS = {"EN": EN, "KO": KO, "JA": JA}
