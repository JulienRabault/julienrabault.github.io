"""[VERSION LONGUE, 2 pages] Generate Julien Rabault's CV as a clean, ATS-friendly one-page PDF (FR). v9

Layout follows the r/EngineeringResumes reference template: centred name and a
single contact line, serif body text, bold reserved for job titles and skill
categories, and one sentence per bullet.
"""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_RIGHT, TA_CENTER
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable
)
import os

INK = HexColor("#1A1A1A")
BODY = HexColor("#2B2B2B")
MUTED = HexColor("#6B6B6B")
CONTEXT = HexColor("#4A4A4A")
RULE = HexColor("#D7D7D7")
LINK = "#1F5673"

FONT = "Helvetica"
FONT_BOLD = "Helvetica-Bold"
FONT_ITALIC = "Helvetica-Oblique"

BASE = os.path.dirname(__file__)
ICON_DIR = os.path.join(BASE, "assets", "cv_icons")


def _icon(name: str) -> str:
    path = os.path.join(ICON_DIR, f"{name}.png")
    return f'<img src="{path}" width="8" height="8" valign="middle"/>'


NAME = "JULIEN RABAULT"
ROLE = "Ingénieur IA, agents LLM et RAG en production"

CONTACT = (
    f'{_icon("location")}&nbsp;Toulouse, ouvert à Paris, remote, Canada<br/>'
    f'{_icon("phone")}&nbsp;+33 7 81 16 46 29&nbsp;&nbsp;&nbsp;'
    f'{_icon("email")}&nbsp;<a href="mailto:julienrabault@icloud.com" color="{LINK}">julienrabault@icloud.com</a><br/>'
    f'{_icon("linkedin")}&nbsp;<a href="https://linkedin.com/in/julienrabault" color="{LINK}">linkedin.com/in/julienrabault</a><br/>'
    f'{_icon("github")}&nbsp;<a href="https://github.com/JulienRabault" color="{LINK}">github.com/JulienRabault</a><br/>'
    f'{_icon("globe")}&nbsp;<a href="https://julienrabault.github.io/?src=cv" color="{LINK}">julienrabault.github.io</a>'
)

SUMMARY = (
    "Conception et mise en production d'agents LLM et de systèmes RAG sur une plateforme "
    "multi-tenant utilisée par des business units et des clients, "
    "après quatre ans de recherche appliquée au CNRS : entraînement et fine-tuning de modèles deep "
    "learning sur supercalculateur (PyTorch, multi-GPU). Deux publications peer-reviewed."
)

SKILLS = [
    ("Systèmes agentiques",
     "Orchestration d'agents (boucle agentique, tool calling, middlewares, mémoire, human-in-the-loop), LangChain / "
     "LangGraph / Deep Agents, Pydantic AI, RAG agentique (Retrieval-Augmented Generation), MCP, evals (datasets, golden sets, LLM-as-judge, A/B testing), "
     "observabilité, sécurité des agents, suivi des coûts d'inférence, multimodal (OCR, vision, "
     "audio)"),
    ("Langages &amp; données",
     "Python (typage, Pydantic, tests unitaires), FastAPI, SQL, Weaviate, PostgreSQL, MongoDB, Hugging Face, API Mistral et OpenAI"),
    ("Infrastructure",
     "Docker, GitLab CI, AWS, Celery, RabbitMQ, S3, Airflow, MLflow, Langfuse, "
     "Slurm, Linux"),
    ("Machine learning",
     "PyTorch, Transformers, fine-tuning, entraînement multi-GPU (DDP), modèles de diffusion, computer vision, "
     "U-Net, YOLO, GAN, VAE"),
]

EXPERIENCE = [
    {
        "title": "AI Engineer",
        "org": "Berger-Levrault",
        "place": "Toulouse (équipe R&amp;D IA, 7 personnes)",
        "dates": "Janv. 2026 - présent",
        "context": (
            "Athena, la plateforme agentique multi-tenant de Berger-Levrault : agents branchés sur "
            "les corpus documentaires et les APIs métier des clients du groupe (collectivités, "
            "juridique, industrie, maintenance, RH publique). 250k documents ; un tenant par usage, "
            "dont un pilote de 70 utilisateurs pour une business unit (son API via MCP et sa "
            "documentation), du RAG agentique et la documentation interne pour les managers ; "
            "retours du pilote en cours. Observabilité, monitoring et suivi des coûts (Langfuse). "
            "Besoins recueillis en ateliers avec les clients et les business units."
        ),
        "bullets": [
            "<b>Orchestration d'agents d'Athena</b> (LangChain pour les agents, LangGraph, "
            "Pydantic AI sur certains workflows) : architecture conçue, référent de l'équipe sur "
            "le sujet. Refonte en agent tool-first : une boucle agentique unique, configurée par "
            "profil et étendue par middlewares : mémoire persistante, approbation humaine des "
            "actions sensibles, context engineering (résumé du contexte, budget de tokens), garde-fous, "
            "gestion des skills, orchestration de sous-agents et contrat d'événements unifié. "
            "RAG, recherche web, calcul et serveurs MCP sont des outils de cet agent : en ajouter "
            "un ne demande plus de construire un graphe. La même boucle porte la planification "
            "et les sous-agents de Deep Agents (LangChain).",

            "<b>Prompt caching</b> partagé entre conversations, tenants et clients : -40 % "
            "de coûts d'inférence, mesuré sur un jeu de données.",

            "<b>Évaluation et monitoring des agents</b> : refonte du monitoring sous Langfuse v4 "
            "(traces exploitables, gestion des datasets, évaluations et scoring automatiques), jeux "
            "de référence (golden sets), scoring LLM-as-judge, comparaison de modèles, de prompts "
            "et d'architectures, suivi des régressions.",

            "<b>Sécurité des agents</b> : cloisonnement des contenus récupérés (injection de prompt "
            "indirecte), bornes d'exécution des tools (timeouts, restriction par profil d'agent).",

            "<b>Content-extractor</b> (seul), extraction multimodale (OCR / PDF / DOCX / audio) : service "
            "FastAPI créé de zéro, 7 pipelines d'extraction, traitement batch asynchrone (Celery + API batch "
            "Mistral), architecture factory/registry extensible. Déployé, -50 % sur les coûts "
            "d'extraction.",

            "<b>Agent de templates de documents</b> : tools de lecture de documents Word pour en "
            "extraire des templates, puis second agent et tools permettant de remplir ces templates "
            "en langage naturel. Mis en production.",

            "<b>Plans de formation</b> (à deux, RH des collectivités) : workflow LLM qui extrait "
            "des comptes rendus d'entretiens les besoins de formation, normalisés, dédoublonnés et "
            "regroupés, puis rapprochés du catalogue pour planifier les sessions.",

            "<b>Chaîne d'ingestion RAG</b> (pipeline Airflow existante) : contribution aux étapes "
            "d'enrichissement (data augmentation, chunking, embeddings, questions et mots-clés "
            "indexés, filtres temporels) et intégration du content-extractor. Un DAG par client "
            "en production.",
        ],
    },
    {
        "title": "Machine Learning Engineer",
        "org": "CNRS",
        "place": "Toulouse",
        "dates": "Déc. 2021 - Janv. 2026 (4 ans)",
        "context": (
            "Ingénieur intégré aux équipes de recherche (météo, astrophysique, matériaux, "
            "éthologie, biologie) : plus de 10 projets de 6 à 12 mois, jusqu'à 2 en parallèle, du "
            "recueil du besoin à la livraison, pour Météo France, le CNES, le CEA et des laboratoires du CNRS. Entraînement et fine-tuning sur Jean "
            "Zay (multi-GPU DDP, 8 GPU, Slurm)."
        ),
        "bullets": [
            "<b>GENS / MetScore, Météo France :</b> optimisation multi-GPU et fine-tuning d'un "
            "modèle de diffusion (DDPM) en PyTorch ; conception de MetScore (librairie de métriques), "
            "toujours en production. POC diffusion à -20 % de calcul à qualité équivalente. "
            "Troisième auteur, revue AIES (AMS), 2025.",

            "<b>DeepFaune, CNRS :</b> fine-tuning YOLOv8 sur 1,5 M d'images (24 classes), "
            "gestion du déséquilibre de classes. 93 % de précision, inférence 3 fois plus rapide. "
            "Publication peer-reviewed.",

            "<b>BIGSF, CNES :</b> tech lead sur la refonte d'une librairie d'analyse d'images de "
            "filaments galactiques (U-Net) : architecture modulaire, tests, documentation. "
            "Toolbox publique.",

            "<b>AUTOFILL, CEA :</b> implémentation du modèle PairVAE pour la génération et la "
            "complétion de données de nanomatériaux. Librairie "
            "paramétrable pour d'autres matériaux.",

            "<b>MORPHOGAN, Univ. Lorraine :</b> refonte complète d'un code StyleGAN2 pour l'étude de "
            "la variabilité morphologique d'ailes de papillons : pipeline automatisée, tests, "
            "conteneurisation.",

            "<b>Formation :</b> introduction aux LLMs, créée et dispensée à 25 doctorants et "
            "chercheurs.",
        ],
    },
    {
        "title": "Ingénieur logiciel (alternance)",
        "org": "Agileo Automation",
        "place": "Montauban",
        "dates": "Août 2020 - Sept. 2021 (1 an)",
        "context": "",
        "bullets": [
            "<b>Framework de supervision de machines robotisées</b> (semi-conducteurs) : C#, "
            "architecture orientée objets, IHM, CI/CD. Équipe de 5, Agile / Scrum.",
        ],
    },
]

EDUCATION = [
    ("Master intelligence artificielle et reconnaissance des formes",
     "Université Paul Sabatier / IRIT", "2019 - 2021"),
    ("Licence informatique", "Université Paul Sabatier Toulouse III", "2016 - 2019"),
]

BODY_SIZE = 9.8
BODY_LEAD = 12.9


def styles():
    def S(name, **kw):
        base = {"fontName": FONT, "fontSize": BODY_SIZE, "leading": BODY_LEAD, "textColor": BODY}
        base.update(kw)
        return ParagraphStyle(name, **base)

    return {
        "name": S("name", fontName=FONT_BOLD, fontSize=20, leading=22, textColor=INK),
        "role": S("role", fontSize=10.5, leading=13, textColor=MUTED),
        "contact": S("contact", fontSize=8.2, leading=11.3, textColor=MUTED, alignment=TA_RIGHT),
        "summary": S("summary",),
        "section": S("section", fontName=FONT_BOLD, fontSize=10.6, leading=12.2, textColor=INK),
        "job": S("job", fontSize=11.2, leading=14, textColor=INK),
        "dates": S("dates", fontSize=9, leading=14, textColor=MUTED, alignment=TA_RIGHT),
        "context": S("context", textColor=CONTEXT,
                     spaceBefore=2.5, spaceAfter=3.5),
        "bullet": S("bullet", leftIndent=11, bulletIndent=0, spaceAfter=2),
        "edu": S("edu",),
        "edu_date": S("edu_date", textColor=MUTED, alignment=TA_RIGHT),
        "small": S("small", spaceAfter=2.6),
    }


def build_cv():
    output = os.path.join(BASE, "CV_JULIEN_RABAULT_LONG.pdf")
    doc = SimpleDocTemplate(
        output, pagesize=A4,
        leftMargin=14 * mm, rightMargin=14 * mm,
        topMargin=10 * mm, bottomMargin=10 * mm,
        title="CV - Julien Rabault", author="Julien Rabault",
    )
    s = styles()
    W = 182 * mm
    story = []

    def two_col(left_text, right_text, left_style, right_style, ratio=0.70):
        t = Table([[Paragraph(left_text, left_style), Paragraph(right_text, right_style)]],
                  colWidths=[W * ratio, W * (1 - ratio)])
        t.setStyle(TableStyle([
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("TOPPADDING", (0, 0), (-1, -1), 0),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
            ("LEFTPADDING", (0, 0), (-1, -1), 0),
            ("RIGHTPADDING", (0, 0), (-1, -1), 0),
        ]))
        story.append(t)

    def section(label):
        story.append(Spacer(1, 2.6 * mm))
        story.append(Paragraph(label, s["section"]))
        story.append(Spacer(1, 1.1 * mm))
        story.append(HRFlowable(width="100%", thickness=0.6, color=RULE,
                                spaceBefore=0, spaceAfter=2.6))

    # ─── HEADER (name/role left, contact right) ───
    left = [Paragraph(NAME, s["name"]), Spacer(1, 1.2 * mm), Paragraph(ROLE, s["role"])]
    header = Table([[left, Paragraph(CONTACT, s["contact"])]],
                   colWidths=[W * 0.55, W * 0.45])
    header.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), 0),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 0),
    ]))
    story.append(header)
    story.append(Spacer(1, 2.5 * mm))
    story.append(Paragraph(SUMMARY, s["summary"]))

    # ─── COMPETENCES ───
    section("COMPÉTENCES")
    for cat, items in SKILLS:
        story.append(Paragraph(f"<b>{cat} :</b> {items}", s["small"]))

    # ─── EXPERIENCE ───
    section("EXPÉRIENCE PROFESSIONNELLE")
    for i, job in enumerate(EXPERIENCE):
        if i:
            story.append(Spacer(1, 5 * mm))
        two_col(f"<b>{job['title']}</b>, {job['org']}, {job['place']}",
                job["dates"], s["job"], s["dates"])
        if job["context"]:
            story.append(Paragraph(job["context"], s["context"]))
        else:
            story.append(Spacer(1, 2.2 * mm))
        for b in job["bullets"]:
            story.append(Paragraph(b, s["bullet"], bulletText="•"))

    # ─── FORMATION ───
    section("FORMATION")
    for title, school, date in EDUCATION:
        two_col(f"<b>{title}</b>, {school}", date, s["edu"], s["edu_date"], ratio=0.85)

    # ─── PUBLICATIONS ───
    section("PUBLICATIONS")
    story.append(Paragraph(
        f'<a href="https://journals.ametsoc.org/view/journals/aies/4/1/AIES-D-24-0058.1.xml" '
        f'color="{LINK}">Enriching Operational High-Resolution Ensemble Forecasts with '
        "StyleGAN-2</a>, <i>Artificial Intelligence for the Earth Systems</i> (AMS), 2025, "
        "troisième auteur.", s["small"]))
    story.append(Paragraph(
        f'<a href="https://scholar.google.fr/citations?view_op=view_citation&amp;hl=fr&amp;'
        f'user=iUFJqVMAAAAJ&amp;citation_for_view=iUFJqVMAAAAJ:u5HHmVD_uO8C" color="{LINK}">'
        "The DeepFaune initiative: automatic identification of European fauna</a>, <i>European Journal of "
        "Wildlife Research</i>, 2023, co-auteur.",
        s["small"]))
    section("PROJETS OPEN SOURCE")
    story.append(Paragraph(
        f'<b><a href="https://github.com/langchain-ai/langchain/pull/37008" color="{LINK}">'
        "LangChain</a></b> : contribution mergée sur l'intégration Mistral, remontée des "
        "métadonnées de citation.", s["small"]))
    story.append(Paragraph(
        f'<b><a href="https://github.com/JulienRabault/LLMock" color="{LINK}">LLMock</a></b> '
        "(PyPI) : serveur de mock LLM pour tester retries et fallbacks, plus de dix fournisseurs.",
        s["small"]))
    story.append(Paragraph(
        f'<b><a href="https://github.com/JulienRabault/DDPM-weather" color="{LINK}">'
        "DDPM-weather</a></b> : modèle de diffusion pour le débruitage d'images météorologiques.",
        s["small"]))

    doc.build(story)
    print(f"CV generated: {output}")


if __name__ == "__main__":
    build_cv()
