# -*- coding: utf-8 -*-
"""General-AI editions of the CV (EN / KO / JA), linked from the general site (/, /ko/, /ja/).

The computational-pathology editions in content.py stay as they are and are linked from /bio/.
These editions lead with experience and selected projects, keep three publications, and frame
the work around evaluation, reliability and LLM systems for the general AI job market.
Facts come from content.py and the site; do not add claims that are not recorded there.
"""
from content import SCHOLAR, contact

# Section order for these editions (build_cv.py reads "order" and "pub_ids").
ORDER = ["exp", "proj", "pubs", "awards", "edu", "skills", "service"]
PUB_IDS = [1, 2, 4]  # Scientific Reports (first), MoSPR (co-first), ML4H 2026 Findings

AI_EN = {
    "lang": "en",
    "name": "Geongyu Lee",
    "native": "이건규 · イ・ゴンギュ",
    "role": "Machine Learning Researcher &amp; Engineer · Reliable Evaluation · Multimodal Learning · LLM Systems",
    "scholar": SCHOLAR + "&hl=en",
    "contact": contact(SCHOLAR + "&hl=en") + ["Seoul, Republic of Korea"],
    "summary": (
        "Machine learning researcher and engineer with 5+ years of industry R&amp;D. I build models and the systems "
        "around them, and I focus on finding out when a result can be trusted: site-disjoint validation, confounding "
        "audits, prespecified protocols and multi-agent cross-review. I refined this on medical and biological data, "
        "where labels are expensive, distributions shift across sites and models must pass regulatory (MFDS) review. "
        "I built and ran an LLM analysis system in-house for about nine months and won 1st place at the NVIDIA Agentic "
        "AI Hackathon 2026."),
    "order": ORDER,
    "pub_ids": PUB_IDS,
    "h_pubs": "Selected Publications",
    "scholar_note": "Full list on Google Scholar · 62 citations · h-index 5 · as of Nov 2026",
    "h_exp": "Experience",
    "h_proj": "Selected Projects",
    "h_edu": "Education",
    "h_skills": "Skills",
    "h_awards": "Awards",
    "h_service": "Community &amp; Service",
    "jobs": [
        ("OMIXAI (formerly RadiSen)", "Feb 2025 – Present", "AI Researcher · Seoul", [
            "Designed, built and ran an LLM-based proteomics auto-insight system (FastAPI, Next.js, LangChain; GPT-4o / Gemini; Enrichr and STRING analysis, PDF reports, Q&amp;A), deployed in-house for about nine months, with a prototype that explains model predictions and SHAP attributions.",
            "Built a multi-agent cross-review setup for research tasks: five GPT, Gemini and Claude agents, each in an isolated Docker container, argue against each other's study designs and results, and a meta-review decides whether a task goes ahead. Used for internal research reviews.",
            "Technical lead for multi-omics drug-response R&amp;D that combines proteomics, RNA and H&amp;E in an 8-person team (4 proteomics, 4 AI); fine-tuned proteomic foundation models with LoRA/PEFT and reproduced a molecular foundation model (MiniMol) with pretraining-data scaling experiments.",
            "Externally validated drug-response models on an independent human-sarcoma cohort and developed the drug-recommendation algorithm for a veterinary-oncology CDSS (national R&amp;D).",
            "Co-first author of MoSPR (gene expression from H&amp;E, code released): designed the evaluation protocol and chose the comparison models following CPNN, and ran half of the experiments, including the baselines. The method ranked 1st of 15 in the paper's benchmark on three TCGA cancers.",
            "Turned research code into team tools: a siRNA-efficacy package, CLI and web app tracked with MLflow, and a PPI-based mechanism-of-action pipeline that matches the original results while running 30–37× faster.",
        ]),
        ("Deep Bio", "Mar 2021 – Jan 2025", "AI Researcher · Seoul", [
            "Built a multi-site whole-slide-image pipeline that processed 500+ slides; ran DDP/FSDP distributed training and built Docker-based server automation.",
            "Contributed to pre-deployment model validation and regulatory documentation for a medical-AI product submitted to Korea's MFDS.",
            "First-authored a two-hospital study (n=125) predicting Oncotype DX recurrence-score risk groups from H&amp;E slides alone (Scientific Reports 2025).",
            "Built the glomerular segmentation model with the Deep Bio team for the KPIs 2024 Challenge at MICCAI 2024 (2nd place, whole-slide track); co-authored the challenge report (Medical Image Analysis, 2026). Developed prostate metastasis and recurrence-risk models.",
        ]),
        ("Nuricon", "2021", "Intern · Pangyo", [
            "Built a parking-lot fire-detection AI system.",
        ]),
    ],
    "projects": [
        ("FlyGate: drug-discovery and pharmacovigilance agent", "NVIDIA Agentic AI Hackathon 2026 · 1st place · team of 5",
         "An evidence-based agent that links pre-approval target-binding prediction with post-approval adverse-event monitoring. I built the FlyDiscovery module on NVIDIA BioNeMo NIM (OpenFold3, DiffDock, Boltz-2) and its workbench UI. flygate.kr"),
        ("SOVEREIGN: turn-based strategy game with an LLM advisor", "Solo · web",
         "NVIDIA Nemotron handles advisor dialogue, turns free-text orders into actions the game allows and writes the ending from the play record; a rules engine, not the model, decides whether an order can run, what it costs and whether it succeeds. sovereign-nemotron.vercel.app"),
        ("Underdog: online party board game", "Solo build from a friend's idea · web · online multiplayer",
         "Room codes and invite links for 1–4 players, rule-based bots that fill empty seats, and room state shared through Redis. project-underdog.vercel.app"),
    ],
    "education": [
        ("M.S. Data Science · Seoul National University of Science and Technology (SeoulTech)", "2019 – 2021",
         "Advisor: Prof. Sangheum Hwang · Thesis on feature-wise contrastive loss for segmentation"),
        ("B.S. Information Security · Daejeon University", "2012 – 2019", "Includes military service in the Republic of Korea Army (ROKA), Oct 2013 – Jul 2015, and one semester of English study at Asia Pacific University (APU), Kuala Lumpur (about 4 months, 2015)."),
    ],
    "skills": [
        ("ML &amp; LLM", "PyTorch, HuggingFace, PEFT / LoRA, DDP / FSDP, LangChain, GPT / Gemini / Claude APIs, multi-agent workflows"),
        ("Evaluation", "Site- and group-disjoint validation, prespecified protocols, label-shuffle controls, confounding audits, SHAP, class-activation maps"),
        ("Systems", "Python, FastAPI, Next.js, Docker, Slurm, MLflow, W&amp;B, Redis, SQL, Git"),
        ("Data domains", "Whole-slide images (OpenSlide, CLAM), proteomics, single-cell (scanpy), molecules (RDKit, GNN)"),
    ],
    "awards": [
        ("NVIDIA Agentic AI Hackathon 2026", "1st place · FlyGate · team of 5"),
        ("KPIs 2024 Challenge (MICCAI 2024) · Whole-Slide Track", "2nd place · glomerular segmentation · Deep Bio team"),
        ("National R&amp;D programs", "Participating researcher in three programs (National Cancer Center Korea, IPET, Deep Bio-led) · 2021 – 2030"),
    ],
    "service": [
        ("Reviewer, ML4H 2026 (Machine Learning for Health)", "2026"),
        ("AI Career &amp; Project Mentor, Codeit", "2025 – Present · 30+ mentees 1:1 · 8+ project teams across 3 cohorts"),
        ("Research member (Runner), Falsify, Pseudo Lab Season 13", "Oct 2026 – Jan 2027 (ongoing) · red-vs-blue benchmark for verifying scientific papers · built the pilot problem set, wrote 11 guide posts"),
        ("Research member, AutoBioX, Pseudo Lab Season 12", "2026 · 2 studies at BIOINFO/GIW ISCB-Asia 2026 (co-first &amp; corresponding author on one)"),
        ("Co-author, two Korean e-books on AI drug discovery (BOOKK)", "2026 · wrote the AI and math parts"),
    ],
}

AI_KO = {
    "lang": "ko",
    "name": "이건규",
    "native": "Geongyu Lee",
    "role": "머신러닝 리서처·엔지니어 · 신뢰성 평가 · 멀티모달 학습 · LLM 시스템",
    "scholar": SCHOLAR + "&hl=ko",
    "contact": contact(SCHOLAR + "&hl=ko") + ["대한민국 서울"],
    "summary": (
        "산업계에서 5년 이상 머신러닝 R&amp;D를 해 온 리서처·엔지니어입니다. 모델과 그 모델이 돌아가는 시스템을 함께 만들고, "
        "결과를 언제 믿을 수 있는지 가려내는 데 집중합니다. 기관 분리 검증, 교란 변수 점검, 사전 지정 프로토콜, 멀티 에이전트 "
        "교차 검수가 그 방법입니다. 라벨 비용이 높고 기관마다 분포가 다르며 식약처(MFDS) 심사까지 통과해야 하는 의료·바이오 "
        "데이터에서 이 방식을 다듬었습니다. LLM 기반 분석 시스템을 직접 만들어 사내에서 약 9개월 운영했고, NVIDIA Agentic AI "
        "해커톤 2026에서 1위를 했습니다."),
    "order": ORDER,
    "pub_ids": PUB_IDS,
    "h_pubs": "주요 논문",
    "scholar_note": "전체 목록은 Google Scholar · 인용 62회 · h-index 5 · 2026년 11월 기준",
    "h_exp": "경력",
    "h_proj": "대표 프로젝트",
    "h_edu": "학력",
    "h_skills": "기술 스택",
    "h_awards": "수상",
    "h_service": "학술·커뮤니티 활동",
    "jobs": [
        ("OMIXAI(구 래디센)", "2025.02 – 현재", "AI 리서처 · 서울", [
            "LLM 기반 단백체 자동 해석 시스템 설계·구현·운영(FastAPI·Next.js·LangChain, GPT-4o/Gemini, Enrichr·STRING 분석, PDF 리포트, 결과 질의응답). 사내 서버에 배포해 약 9개월 운영했고, 모델 예측과 SHAP 기여도를 설명하는 프로토타입도 구현",
            "연구 과제용 멀티 에이전트 교차 검수 체계 구축: GPT·Gemini·Claude 에이전트 5개가 각자 격리된 Docker 컨테이너에서 서로의 연구 설계와 결과를 반박하고, 메타리뷰로 과제 진행 여부를 판정. 사내 연구 과제 검수에 운영",
            "프로테오믹스·RNA·H&amp;E를 통합한 약물 반응 예측 멀티오믹스 R&amp;D 기술 리드(8인 팀: 단백체 분석 4명·AI 4명), 단백체 파운데이션 모델 LoRA/PEFT 미세조정, 분자 파운데이션 모델(MiniMol) 사전학습 재현 및 데이터 규모 실험",
            "독립 사람 육종 코호트로 약물 반응 모델 외부검증, 수의 종양 CDSS(국가 R&amp;D)용 약물 추천 알고리즘 개발",
            "H&amp;E 기반 유전자 발현 예측 모델 MoSPR 공동 제1저자(코드 공개): CPNN을 참고해 검증 방법과 비교 모델을 직접 설계·선정하고, 베이스라인을 포함한 실험 절반 수행. 논문 벤치마크(TCGA 3개 암종)에서 15개 방법 중 1위",
            "연구 코드를 팀이 쓰는 도구로 정리: MLflow로 기록하는 siRNA 효능 예측 패키지·CLI·웹, 원본 결과와 일치하면서 30~37배 빨라진 PPI 기반 작용기전(MoA) 분석 파이프라인",
        ]),
        ("딥바이오", "2021.03 – 2025.01", "AI 리서처 · 서울", [
            "WSI 500장 이상을 처리하는 다기관 파이프라인 구축, DDP/FSDP 분산 학습 운용, Docker 기반 서버 자동화 도구 개발",
            "식약처(MFDS) 인허가를 신청한 의료 AI 제품의 출시 전 모델 검증과 인허가 문서 작성에 참여",
            "H&amp;E 슬라이드만으로 Oncotype DX 재발 점수 위험군을 예측한 2개 병원 125례 연구 제1저자(Scientific Reports 2025)",
            "팀원들과 KPIs 2024 챌린지 사구체 분할 모델 개발(MICCAI 2024, 전체 슬라이드 트랙 2위), 챌린지 결과 논문(Medical Image Analysis, 2026) 공저자. 전립선암 전이·재발 위험 모델 개발 담당",
        ]),
        ("누리콘", "2021", "인턴 · 판교", [
            "주차장 화재 감지 AI 시스템 개발",
        ]),
    ],
    "projects": [
        ("FlyGate: 신약 탐색·약물 안전성 감시 에이전트", "NVIDIA Agentic AI 해커톤 2026 · 1위 · 5인 팀",
         "약이 나오기 전의 표적 결합 예측과 나온 뒤의 이상사례 감시를 근거 기반 에이전트 하나로 묶었습니다. 저는 NVIDIA BioNeMo NIM(OpenFold3, DiffDock, Boltz-2) 기반 FlyDiscovery 모듈과 워크벤치 UI를 만들었습니다. flygate.kr"),
        ("SOVEREIGN: LLM 참모가 있는 턴제 전략 게임", "개인 작업 · 웹",
         "NVIDIA Nemotron이 참모 대화, 자유 명령 해석, 플레이 기록 기반 엔딩 작성을 맡고, 명령의 실행 가능 여부와 비용, 성공·실패는 모델이 아니라 규칙 엔진이 정합니다. sovereign-nemotron.vercel.app"),
        ("언더독: 온라인 파티 보드게임", "개인 개발(친구 아이디어에서 출발) · 웹 · 온라인 멀티플레이",
         "방 코드와 초대 링크로 1~4명이 참가하고, 빈자리는 규칙 기반 AI가 채우며, 방 상태는 Redis로 공유합니다. project-underdog.vercel.app"),
    ],
    "education": [
        ("서울과학기술대학교(SeoulTech) · 데이터사이언스 석사", "2019 – 2021",
         "지도교수: 황상흠 · 석사 논문: 「영역분할 모델 성능향상을 위한 대조적 손실함수의 활용」"),
        ("대전대학교 · 정보보안학과 학사", "2012 – 2019", "2018 ICT 학점연계 현장실습: 아이렉스넷(대전, IoT 기업) 제품 앱 QA/QC(2018.03 – 06)"),
    ],
    "skills": [
        ("ML &amp; LLM", "PyTorch, HuggingFace, PEFT / LoRA, DDP / FSDP, LangChain, GPT / Gemini / Claude API, 멀티 에이전트 워크플로"),
        ("평가", "기관·그룹 분리 검증, 사전 지정 프로토콜, 라벨 셔플 대조, 교란 변수 점검, SHAP, class-activation map"),
        ("시스템", "Python, FastAPI, Next.js, Docker, Slurm, MLflow, W&amp;B, Redis, SQL, Git"),
        ("데이터 도메인", "병리 WSI(OpenSlide, CLAM), 프로테오믹스, 단일세포(scanpy), 분자(RDKit, GNN)"),
    ],
    "awards": [
        ("NVIDIA Agentic AI 해커톤 2026", "1위 · FlyGate · 5인 팀"),
        ("KPIs 2024 챌린지(MICCAI 2024) · 전체 슬라이드 트랙", "2위 · 사구체 분할 · 딥바이오 팀"),
        ("국가 R&amp;D 과제", "참여연구원 3건(국립암센터, IPET, 딥바이오 주관) · 2021 – 2030"),
    ],
    "service": [
        ("ML4H 2026(Machine Learning for Health) 리뷰어", "2026"),
        ("코드잇 AI 커리어·프로젝트 멘토", "2025 – 현재 · 1:1 멘토링 30명 이상 · 3개 기수 프로젝트 팀 8개 이상"),
        ("가짜연구소 13기 Falsify 연구원(러너)", "2026.10 – 2027.01(진행 중) · 논문 검증용 레드팀·블루팀 벤치마크 · 파일럿 문제 제작, 가이드 글 11편 작성"),
        ("가짜연구소 12기 AutoBioX 연구원", "2026 · BIOINFO/GIW ISCB-Asia 2026 연구 2편(1편 공동 제1저자·교신저자)"),
        ("AI 신약개발 전자책 2권 공저(BOOKK)", "2026 · AI·수학 파트 집필"),
    ],
}

AI_JA = {
    "lang": "ja",
    "name": "イ・ゴンギュ",
    "native": "Geongyu Lee · 이건규",
    "role": "機械学習リサーチャー・エンジニア · 信頼性評価 · マルチモーダル学習 · LLMシステム",
    "scholar": SCHOLAR + "&hl=ja",
    "contact": contact(SCHOLAR + "&hl=ja") + ["韓国・ソウル"],
    "summary": (
        "産業界で5年以上、機械学習の研究開発に携わってきたリサーチャー・エンジニアです。モデルとそれを動かすシステムを"
        "一緒に作り、結果をいつ信頼できるかを見極めることに力を入れています。施設分離検証、交絡の点検、事前に定めたプロトコル、"
        "マルチエージェントによる相互レビューがその方法です。ラベルの取得コストが高く、施設ごとに分布が異なり、韓国MFDSの審査も"
        "通過する必要がある医療・バイオデータでこの手法を磨いてきました。LLMベースの解析システムを自ら構築して社内で約9か月運用し、"
        "NVIDIA Agentic AIハッカソン2026で1位を獲得しました。"),
    "order": ORDER,
    "pub_ids": PUB_IDS,
    "h_pubs": "主要論文",
    "scholar_note": "全リストはGoogle Scholar · 被引用62回 · h-index 5 · 2026年11月時点",
    "h_exp": "職務経歴",
    "h_proj": "主なプロジェクト",
    "h_edu": "学歴",
    "h_skills": "スキル",
    "h_awards": "受賞",
    "h_service": "コミュニティ・学術貢献",
    "jobs": [
        ("OMIXAI(旧RadiSen)", "2025年2月 – 現在", "AIリサーチャー · ソウル", [
            "LLMベースのプロテオミクス自動解釈システムを設計・実装・運用(FastAPI・Next.js・LangChain、GPT-4o/Gemini、Enrichr・STRING解析、PDFレポート、Q&amp;A)。社内サーバーで約9か月運用し、モデル予測とSHAP寄与度を説明するプロトタイプも実装",
            "研究課題向けのマルチエージェント相互レビュー体制を構築:GPT・Gemini・Claudeの5つのエージェントがそれぞれ隔離されたDockerコンテナで互いの研究設計と結果に反論し、メタレビューで課題の進行可否を判定。社内の研究レビューで運用",
            "プロテオミクス・RNA・H&amp;Eを統合した薬剤応答予測のマルチオミクスR&amp;Dの技術リードを担当(8人チーム:プロテオーム解析4名・AI 4名)。プロテオーム基盤モデルのLoRA/PEFT微調整、分子基盤モデル(MiniMol)の事前学習再現とデータ規模実験",
            "独立したヒト肉腫コホートで薬剤応答モデルを外部検証、獣医腫瘍CDSS(国家R&amp;D)の薬剤推薦アルゴリズムを開発",
            "H&amp;Eから遺伝子発現を予測するMoSPRの共同筆頭著者(コード公開):CPNNを参考に検証方法と比較モデルを自ら設計・選定し、ベースラインを含む実験の約半分を担当。論文内ベンチマーク(TCGA 3がん種)で15手法中1位",
            "研究コードをチームで使えるツールに整理:MLflowで記録するsiRNA効果予測のパッケージ・CLI・Web、元の結果と一致したまま30〜37倍高速化したPPIベースの作用機序(MoA)解析パイプライン",
        ]),
        ("Deep Bio", "2021年3月 – 2025年1月", "AIリサーチャー · ソウル", [
            "500枚以上のWSIを処理する多施設パイプラインを構築、DDP/FSDP分散学習を運用、Dockerベースのサーバー自動化ツールを開発",
            "韓国MFDSに承認申請した医療AI製品の出荷前モデル検証と申請文書の作成に参加",
            "H&amp;Eスライドのみで Oncotype DX 再発スコアのリスク群を予測した2施設125例の研究の筆頭著者(Scientific Reports 2025)",
            "チームでKPIs 2024チャレンジの糸球体セグメンテーションモデルを開発(MICCAI 2024、WSIレベル部門2位)、チャレンジ報告論文(Medical Image Analysis, 2026)共著。前立腺がんの転移・再発リスクモデルの開発を担当",
        ]),
        ("Nuricon", "2021年", "インターン · 板橋(パンギョ)", [
            "駐車場の火災検知AIシステムを開発",
        ]),
    ],
    "projects": [
        ("FlyGate:創薬探索・医薬品安全性監視エージェント", "NVIDIA Agentic AIハッカソン2026 · 1位 · 5人チーム",
         "承認前の標的結合予測と承認後の有害事象監視を、根拠に基づく一つのエージェントにまとめました。私はNVIDIA BioNeMo NIM(OpenFold3、DiffDock、Boltz-2)を使ったFlyDiscoveryモジュールとワークベンチUIを担当しました。flygate.kr"),
        ("SOVEREIGN:LLM参謀のいるターン制戦略ゲーム", "個人制作 · Web",
         "NVIDIA Nemotronが参謀との対話、自由入力の命令の解釈、プレイ記録に基づくエンディングの執筆を担当し、命令の実行可否・コスト・成否はモデルではなくルールエンジンが判定します。sovereign-nemotron.vercel.app"),
        ("アンダードッグ:オンラインパーティーボードゲーム", "個人開発(友人のアイデアから出発) · Web · オンラインマルチプレイ",
         "ルームコードと招待リンクで1〜4人が参加し、空席はルールベースのAIが埋め、ルームの状態はRedisで共有します。project-underdog.vercel.app"),
    ],
    "education": [
        ("ソウル科学技術大学(SeoulTech) · データサイエンス修士", "2019 – 2021",
         "指導教員:黄相欽(ファン・サンフム)教授 · 修士論文:セグメンテーションのための特徴単位の対照損失"),
        ("大田大学 · 情報セキュリティ学科 学士", "2012 – 2019", "兵役(韓国陸軍 ROKA、2013年10月 – 2015年7月)と、マレーシア・クアラルンプールのAsia Pacific University(APU)での1学期の英語研修(2015年、約4か月)を含む"),
    ],
    "skills": [
        ("ML・LLM", "PyTorch, HuggingFace, PEFT / LoRA, DDP / FSDP, LangChain, GPT / Gemini / Claude API, マルチエージェントワークフロー"),
        ("評価", "施設・グループ分離検証、事前に定めたプロトコル、ラベルシャッフル対照、交絡の点検、SHAP、class-activation map"),
        ("システム", "Python, FastAPI, Next.js, Docker, Slurm, MLflow, W&amp;B, Redis, SQL, Git"),
        ("データ領域", "病理WSI(OpenSlide, CLAM)、プロテオミクス、シングルセル(scanpy)、分子(RDKit, GNN)"),
    ],
    "awards": [
        ("NVIDIA Agentic AIハッカソン2026", "1位 · FlyGate · 5人チーム"),
        ("KPIs 2024チャレンジ(MICCAI 2024) · WSIレベル部門", "2位 · 糸球体セグメンテーション · Deep Bioチーム"),
        ("国家R&amp;D課題", "参加研究員3件(国立がんセンター、IPET、Deep Bio主管) · 2021 – 2030"),
    ],
    "service": [
        ("ML4H 2026(Machine Learning for Health)査読者", "2026"),
        ("Codeit AIキャリア・プロジェクトメンター", "2025 – 現在 · 1対1メンタリング30名以上 · 3期にわたり8チーム以上を指導"),
        ("Pseudo Lab シーズン13 Falsify 研究メンバー(ランナー)", "2026年10月 – 2027年1月(進行中) · 論文検証のためのレッドチーム対ブルーチームのベンチマーク · パイロット問題の作成、ガイド記事11本を執筆"),
        ("Pseudo Lab シーズン12 AutoBioX 研究メンバー", "2026 · BIOINFO/GIW ISCB-Asia 2026 で2件(うち1件は共同筆頭・責任著者)"),
        ("AI創薬に関する韓国語電子書籍2冊の共著(BOOKK)", "2026 · AI・数学パートを執筆"),
    ],
}

EDITIONS_AI = {"AI_EN": AI_EN, "AI_KO": AI_KO, "AI_JA": AI_JA}
