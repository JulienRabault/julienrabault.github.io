"""[VERSION LONGUE, 2 pages] Generate Julien Rabault's resume as a clean, ATS-friendly PDF (EN). v9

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
ROLE = "AI Engineer, LLM agents and RAG in production"

CONTACT = (
    f'{_icon("location")}&nbsp;Toulouse, open to Paris, remote, Canada<br/>'
    f'{_icon("phone")}&nbsp;+33 7 81 16 46 29&nbsp;&nbsp;&nbsp;'
    f'{_icon("email")}&nbsp;<a href="mailto:julienrabault@icloud.com" color="{LINK}">julienrabault@icloud.com</a><br/>'
    f'{_icon("linkedin")}&nbsp;<a href="https://linkedin.com/in/julienrabault" color="{LINK}">linkedin.com/in/julienrabault</a><br/>'
    f'{_icon("github")}&nbsp;<a href="https://github.com/JulienRabault" color="{LINK}">github.com/JulienRabault</a><br/>'
    f'{_icon("globe")}&nbsp;<a href="https://julienrabault.github.io/?src=cv" color="{LINK}">julienrabault.github.io</a>'
)

SUMMARY = (
    "I design and ship LLM agents (agent orchestration) and RAG systems on a multi-tenant "
    "platform used by business units and clients, after "
    "four years of applied research at CNRS training and fine-tuning deep learning models on a "
    "national supercomputer (PyTorch, multi-GPU). Two peer-reviewed publications."
)

SKILLS = [
    ("Agentic systems",
     "Agent orchestration (agent loop, tool calling, middleware, memory, human-in-the-loop), LangChain / "
     "LangGraph / Deep Agents, Pydantic AI, agentic RAG (Retrieval-Augmented Generation), MCP, evals (datasets, golden sets, LLM-as-judge, A/B testing), "
     "observability, agent security, inference cost tracking, multimodal (OCR, vision, audio)"),
    ("Languages &amp; data",
     "Python (typing, Pydantic, unit tests), FastAPI, SQL, Weaviate, PostgreSQL, MongoDB, Hugging Face, Mistral and OpenAI APIs"),
    ("Infrastructure",
     "Docker, GitLab CI, AWS, Celery, RabbitMQ, S3, Airflow, MLflow, Langfuse, "
     "Slurm, Linux"),
    ("Machine learning",
     "PyTorch, Transformers, fine-tuning, multi-GPU training (DDP), diffusion models, computer vision, "
     "U-Net, YOLO, GAN, VAE"),
]

EXPERIENCE = [
    {
        "title": "AI Engineer",
        "org": "Berger-Levrault",
        "place": "Toulouse (AI R&amp;D team of 7)",
        "dates": "Jan. 2026 - present",
        "context": (
            "Athena, Berger-Levrault's multi-tenant agentic platform: agents wired into the "
            "document corpora and business APIs of the group's clients (local government, legal, "
            "industry, maintenance, public-sector HR). 250k documents; one tenant per use case, "
            "including a 70-user pilot for a business unit (its API through MCP and its "
            "documentation), agentic RAG, and internal documentation for managers; pilot feedback "
            "being collected. Langfuse observability, monitoring and cost tracking. Requirements "
            "gathered in workshops with clients and business units."
        ),
        "bullets": [
            "<b>Athena agent harness and orchestration</b> (LangChain for agents, LangGraph, "
            "Pydantic AI on some workflows): designed the architecture, the team's go-to person on "
            "it. "
            "Rebuilt it tool-first: a single agent loop configured per profile and extended "
            "through middleware: persistent memory, human approval of sensitive actions, context "
            "engineering (summarisation, token budget), guardrails, skill management, sub-agent "
            "orchestration and a unified event contract. RAG, web search, a calculator and MCP "
            "servers are tools of that agent, so adding a tool no longer means building a new "
            "graph. The same loop carries Deep Agents (LangChain) planning and sub-agents.",

            "<b>Prompt caching</b> shared across conversations, tenants and clients: inference "
            "costs cut by 40%, measured on a dataset.",

            "<b>Agent evaluation and monitoring</b>: rebuilt monitoring on Langfuse v4 (actionable "
            "traces, dataset management, automated evaluations and scoring), golden sets, "
            "LLM-as-judge scoring, model, prompt and architecture comparisons, regression "
            "tracking.",

            "<b>Agent security</b>: sandboxing of retrieved content against indirect prompt "
            "injection, execution bounds on tools (timeouts, per-profile restrictions).",

            "<b>Content-extractor</b> (solo), multimodal extraction (OCR / PDF / DOCX / audio): FastAPI "
            "service built from scratch, 7 extraction pipelines, async batch processing (Celery + Mistral "
            "batch API), extensible factory/registry architecture. Deployed, -50% on extraction "
            "costs.",

            "<b>Document template agent</b>: tools that extract templates from Word documents, then "
            "a second agent and tools that fill those templates from natural language. "
            "Shipped to production.",

            "<b>Training plans</b> (team of two, local-government HR): LLM workflow that extracts "
            "training needs from interview write-ups, normalises, deduplicates and clusters them, "
            "then matches them against the catalogue to schedule sessions.",

            "<b>RAG ingestion chain</b> (existing Airflow pipeline): contributed to the enrichment "
            "stages (data augmentation, chunking, embeddings, indexed questions and keywords, time "
            "filters) and integrated the content-extractor. One DAG per client in production.",
        ],
    },
    {
        "title": "Machine Learning Engineer",
        "org": "CNRS",
        "place": "Toulouse",
        "dates": "Dec. 2021 - Jan. 2026 (4 yrs)",
        "context": (
            "Engineer embedded in research teams (weather, astrophysics, materials, ethology, "
            "biology): 10+ projects of 6-12 months, up to two in parallel, from requirements to "
            "delivery, for "
            "Météo France, CNES, CEA and CNRS labs. Training and fine-tuning on the Jean Zay "
            "supercomputer (multi-GPU DDP, 8 GPUs, Slurm)."
        ),
        "bullets": [
            "<b>GENS / MetScore, Météo France:</b> multi-GPU optimisation and fine-tuning of a "
            "diffusion model (DDPM) in PyTorch; designed MetScore (metrics library), still in "
            "production. Diffusion POC at -20% compute for equivalent quality. Third author, AIES journal (AMS), 2025.",

            "<b>DeepFaune, CNRS:</b> fine-tuned YOLOv8 on 1.5M images (24 classes) with "
            "class-imbalance handling. 93% accuracy, 3x faster inference. Peer-reviewed publication.",

            "<b>BIGSF, CNES:</b> tech lead on the rebuild of a galactic-filament image analysis "
            "library (U-Net): modular architecture, tests, documentation. Public toolbox.",

            "<b>AUTOFILL, CEA:</b> implemented the PairVAE model for generating and completing "
            "nanomaterial data. Library parameterised for other materials.",

            "<b>MORPHOGAN, Univ. Lorraine:</b> full rebuild of a StyleGAN2 codebase to study the "
            "morphological variability of butterfly wings: automated pipeline, tests, containerisation.",

            "<b>Teaching:</b> created and delivered \"Introduction to LLMs\" to 25 PhD students and "
            "researchers.",
        ],
    },
    {
        "title": "Software Engineer (work-study)",
        "org": "Agileo Automation",
        "place": "Montauban",
        "dates": "Aug. 2020 - Sept. 2021 (1 yr)",
        "context": "",
        "bullets": [
            "<b>Supervision framework for robotic manufacturing equipment</b> (semiconductors): C#, "
            "object-oriented architecture, HMI, CI/CD. Team of 5, Agile / Scrum.",
        ],
    },
]

EDUCATION = [
    ("MSc Artificial Intelligence &amp; Pattern Recognition",
     "Université Paul Sabatier / IRIT", "2019 - 2021"),
    ("BSc Computer Science", "Université Paul Sabatier Toulouse III", "2016 - 2019"),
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
    output = os.path.join(BASE, "CV_JULIEN_RABAULT_EN_LONG.pdf")
    doc = SimpleDocTemplate(
        output, pagesize=A4,
        leftMargin=14 * mm, rightMargin=14 * mm,
        topMargin=10 * mm, bottomMargin=10 * mm,
        title="Resume - Julien Rabault", author="Julien Rabault",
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
    section("SKILLS")
    for cat, items in SKILLS:
        story.append(Paragraph(f"<b>{cat}:</b> {items}", s["small"]))

    # ─── EXPERIENCE ───
    section("PROFESSIONAL EXPERIENCE")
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
    section("EDUCATION")
    for title, school, date in EDUCATION:
        two_col(f"<b>{title}</b>, {school}", date, s["edu"], s["edu_date"], ratio=0.85)

    # ─── PUBLICATIONS ───
    section("PUBLICATIONS")
    story.append(Paragraph(
        f'<a href="https://journals.ametsoc.org/view/journals/aies/4/1/AIES-D-24-0058.1.xml" '
        f'color="{LINK}">Enriching Operational High-Resolution Ensemble Forecasts with '
        "StyleGAN-2</a>, <i>Artificial Intelligence for the Earth Systems</i> (AMS), 2025, "
        "third author.", s["small"]))
    story.append(Paragraph(
        f'<a href="https://scholar.google.fr/citations?view_op=view_citation&amp;hl=fr&amp;'
        f'user=iUFJqVMAAAAJ&amp;citation_for_view=iUFJqVMAAAAJ:u5HHmVD_uO8C" color="{LINK}">'
        "The DeepFaune initiative: automatic identification of European fauna</a>, <i>European Journal of "
        "Wildlife Research</i>, 2023, co-author.",
        s["small"]))
    section("OPEN SOURCE")
    story.append(Paragraph(
        f'<b><a href="https://github.com/langchain-ai/langchain/pull/37008" color="{LINK}">'
        "LangChain</a></b>: merged contribution to the Mistral integration, surfacing citation "
        "metadata.", s["small"]))
    story.append(Paragraph(
        f'<b><a href="https://github.com/JulienRabault/LLMock" color="{LINK}">LLMock</a></b> '
        "(PyPI): LLM mock server for testing retries and fallbacks, 10+ providers.",
        s["small"]))
    story.append(Paragraph(
        f'<b><a href="https://github.com/JulienRabault/DDPM-weather" color="{LINK}">'
        "DDPM-weather</a></b>: diffusion model for weather image denoising.",
        s["small"]))

    doc.build(story)
    print(f"CV (EN) generated: {output}")


if __name__ == "__main__":
    build_cv()
