from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import textwrap

PAGE_W, PAGE_H = A4

LEFT_COL_W = 68 * mm
RIGHT_COL_X = LEFT_COL_W + 6 * mm
RIGHT_COL_W = PAGE_W - RIGHT_COL_X - 12 * mm

DARK_BG = colors.HexColor("#1a2332")
ACCENT = colors.HexColor("#4a9eff")
LIGHT_TEXT = colors.HexColor("#e8edf2")
MUTED_TEXT = colors.HexColor("#8fa3b8")
WHITE = colors.white
DARK_TEXT = colors.HexColor("#1a2332")
SECTION_LINE = colors.HexColor("#d1dae3")

MARGIN_LEFT = 12 * mm
MARGIN_TOP = PAGE_H - 12 * mm
RIGHT_MARGIN_LEFT = RIGHT_COL_X


def draw_left_column(c):
    c.setFillColor(DARK_BG)
    c.rect(0, 0, LEFT_COL_W, PAGE_H, fill=1, stroke=0)

    c.setFillColor(ACCENT)
    c.circle(LEFT_COL_W / 2, PAGE_H - 38 * mm, 22 * mm, fill=1, stroke=0)

    c.setFillColor(WHITE)
    c.setFont("Helvetica-Bold", 9)
    c.drawCentredString(LEFT_COL_W / 2, PAGE_H - 36 * mm, "A")

    y = PAGE_H - 68 * mm

    c.setFillColor(WHITE)
    c.setFont("Helvetica-Bold", 13)
    c.drawCentredString(LEFT_COL_W / 2, y, "Alexei Morozov")
    y -= 6 * mm

    c.setFillColor(ACCENT)
    c.setFont("Helvetica", 8.5)
    c.drawCentredString(LEFT_COL_W / 2, y, "Senior Backend Developer")
    y -= 10 * mm

    def section_title_left(title, ypos):
        c.setFillColor(ACCENT)
        c.setFont("Helvetica-Bold", 7.5)
        c.drawString(MARGIN_LEFT, ypos, title.upper())
        ypos -= 1.5 * mm
        c.setStrokeColor(ACCENT)
        c.setLineWidth(0.5)
        c.line(MARGIN_LEFT, ypos, LEFT_COL_W - MARGIN_LEFT, ypos)
        return ypos - 4 * mm

    def left_text(text, ypos, font="Helvetica", size=8, color=LIGHT_TEXT, indent=0):
        c.setFillColor(color)
        c.setFont(font, size)
        c.drawString(MARGIN_LEFT + indent, ypos, text)
        return ypos - 4.5 * mm

    def left_multiline(text, ypos, max_w=52 * mm, size=8):
        c.setFont("Helvetica", size)
        words = text.split()
        lines = []
        current = ""
        for word in words:
            test = (current + " " + word).strip()
            if c.stringWidth(test, "Helvetica", size) < max_w:
                current = test
            else:
                if current:
                    lines.append(current)
                current = word
        if current:
            lines.append(current)
        for line in lines:
            c.setFillColor(MUTED_TEXT)
            c.drawString(MARGIN_LEFT, ypos, line)
            ypos -= 4 * mm
        return ypos - 1 * mm

    y = section_title_left("Contact", y)
    items = [
        ("✉", "a.morozov@dev.io"),
        ("✆", "+7 (900) 123-45-67"),
        ("⌂", "Moscow, Russia"),
        ("⚲", "github.com/amorozov"),
        ("⚙", "linkedin.com/in/amorozov"),
    ]
    for icon, val in items:
        c.setFillColor(ACCENT)
        c.setFont("Helvetica", 8)
        c.drawString(MARGIN_LEFT, y, icon)
        c.setFillColor(LIGHT_TEXT)
        c.drawString(MARGIN_LEFT + 5 * mm, y, val)
        y -= 4.5 * mm

    y -= 3 * mm
    y = section_title_left("Skills", y)

    skill_groups = [
        ("Languages", "PHP 8.x, Python, Go"),
        ("Frameworks", "Symfony, Laravel, FastAPI"),
        ("Databases", "PostgreSQL, MySQL, Redis"),
        ("DevOps", "Docker, Kubernetes, CI/CD"),
        ("Messaging", "RabbitMQ, Kafka"),
        ("Other", "REST, gRPC, OpenAPI"),
    ]
    for label, skills in skill_groups:
        c.setFillColor(ACCENT)
        c.setFont("Helvetica-Bold", 7.5)
        c.drawString(MARGIN_LEFT, y, label + ":")
        y -= 4 * mm
        c.setFillColor(MUTED_TEXT)
        c.setFont("Helvetica", 7.5)
        c.drawString(MARGIN_LEFT + 2 * mm, y, skills)
        y -= 5 * mm

    y -= 2 * mm
    y = section_title_left("Languages", y)
    langs = [("Russian", "Native"), ("English", "B2 Upper-Intermediate")]
    for lang, level in langs:
        c.setFillColor(LIGHT_TEXT)
        c.setFont("Helvetica-Bold", 8)
        c.drawString(MARGIN_LEFT, y, lang)
        c.setFillColor(MUTED_TEXT)
        c.setFont("Helvetica", 7.5)
        c.drawString(MARGIN_LEFT, y - 4 * mm, level)
        y -= 9 * mm

    y -= 2 * mm
    y = section_title_left("Education", y)
    c.setFillColor(LIGHT_TEXT)
    c.setFont("Helvetica-Bold", 8)
    c.drawString(MARGIN_LEFT, y, "MGTU im. Baumana")
    y -= 4 * mm
    c.setFillColor(MUTED_TEXT)
    c.setFont("Helvetica", 7.5)
    c.drawString(MARGIN_LEFT, y, "Computer Science")
    y -= 4 * mm
    c.drawString(MARGIN_LEFT, y, "2011 – 2016")


def draw_right_column(c):
    y = MARGIN_TOP

    c.setFillColor(DARK_TEXT)
    c.setFont("Helvetica-Bold", 20)
    c.drawString(RIGHT_MARGIN_LEFT, y, "Alexei Morozov")
    y -= 7 * mm

    c.setFillColor(ACCENT)
    c.setFont("Helvetica", 11)
    c.drawString(RIGHT_MARGIN_LEFT, y, "Senior Backend Developer")
    y -= 5 * mm

    c.setStrokeColor(SECTION_LINE)
    c.setLineWidth(0.5)
    c.line(RIGHT_MARGIN_LEFT, y, PAGE_W - 12 * mm, y)
    y -= 7 * mm

    def section_title(title, ypos):
        c.setFillColor(DARK_TEXT)
        c.setFont("Helvetica-Bold", 10)
        c.drawString(RIGHT_MARGIN_LEFT, ypos, title)
        ypos -= 2 * mm
        c.setStrokeColor(ACCENT)
        c.setLineWidth(1)
        c.line(RIGHT_MARGIN_LEFT, ypos, RIGHT_MARGIN_LEFT + 30 * mm, ypos)
        return ypos - 5 * mm

    def right_text(text, ypos, font="Helvetica", size=8.5, color=DARK_TEXT, indent=0):
        c.setFillColor(color)
        c.setFont(font, size)
        c.drawString(RIGHT_MARGIN_LEFT + indent, ypos, text)
        return ypos - 4.5 * mm

    def right_multiline(text, ypos, max_w=None, size=8.5, color=colors.HexColor("#3a4a5c")):
        if max_w is None:
            max_w = RIGHT_COL_W
        c.setFont("Helvetica", size)
        words = text.split()
        lines = []
        current = ""
        for word in words:
            test = (current + " " + word).strip()
            if c.stringWidth(test, "Helvetica", size) < max_w:
                current = test
            else:
                if current:
                    lines.append(current)
                current = word
        if current:
            lines.append(current)
        for line in lines:
            c.setFillColor(color)
            c.drawString(RIGHT_MARGIN_LEFT, ypos, line)
            ypos -= 4.5 * mm
        return ypos - 1 * mm

    summary = (
        "Experienced backend developer with 8+ years of commercial experience building "
        "high-load microservice architectures. Passionate about clean code, system design, "
        "and developer experience. Led teams up to 6 engineers."
    )
    y = section_title("About", y)
    y = right_multiline(summary, y)
    y -= 4 * mm

    y = section_title("Experience", y)

    jobs = [
        {
            "title": "Senior Backend Developer",
            "company": "TechCorp LLC",
            "period": "2021 – present",
            "desc": (
                "Designed and maintained a microservice platform serving 2M+ DAU. "
                "Migrated monolith to Kubernetes-based infrastructure, reducing deploy time by 60%. "
                "Introduced event-driven architecture using Kafka."
            ),
            "tags": ["PHP 8", "Symfony", "Kafka", "K8s", "PostgreSQL"],
        },
        {
            "title": "Backend Developer",
            "company": "DigitalAgency Pro",
            "period": "2018 – 2021",
            "desc": (
                "Built RESTful APIs for e-commerce platforms. "
                "Optimized slow queries, improving response time by 40%. "
                "Integrated third-party payment gateways."
            ),
            "tags": ["Laravel", "MySQL", "Redis", "RabbitMQ", "Docker"],
        },
        {
            "title": "PHP Developer",
            "company": "StartupX",
            "period": "2016 – 2018",
            "desc": (
                "Developed MVP web application from scratch. "
                "Implemented OAuth2 authentication and subscription billing."
            ),
            "tags": ["PHP 7", "Slim", "MySQL", "Stripe API"],
        },
    ]

    for job in jobs:
        c.setFillColor(DARK_TEXT)
        c.setFont("Helvetica-Bold", 9)
        c.drawString(RIGHT_MARGIN_LEFT, y, job["title"])
        c.setFillColor(MUTED_TEXT)
        c.setFont("Helvetica", 8)
        period_w = c.stringWidth(job["period"], "Helvetica", 8)
        c.drawString(PAGE_W - 12 * mm - period_w, y, job["period"])
        y -= 4.5 * mm

        c.setFillColor(ACCENT)
        c.setFont("Helvetica-Bold", 8)
        c.drawString(RIGHT_MARGIN_LEFT, y, job["company"])
        y -= 5 * mm

        y = right_multiline(job["desc"], y, size=8)

        tag_x = RIGHT_MARGIN_LEFT
        tag_y = y
        for tag in job["tags"]:
            tw = c.stringWidth(tag, "Helvetica", 7) + 4 * mm
            c.setFillColor(colors.HexColor("#e8f0fb"))
            c.roundRect(tag_x, tag_y - 2 * mm, tw, 5 * mm, 2, fill=1, stroke=0)
            c.setFillColor(ACCENT)
            c.setFont("Helvetica", 7)
            c.drawString(tag_x + 2 * mm, tag_y + 0.5 * mm, tag)
            tag_x += tw + 2 * mm
            if tag_x > PAGE_W - 20 * mm:
                tag_x = RIGHT_MARGIN_LEFT
                tag_y -= 6 * mm
        y = tag_y - 7 * mm

    y -= 2 * mm
    y = section_title("Key Projects", y)

    projects = [
        {
            "name": "High-load Notification Service",
            "desc": "Async notification hub processing 500k+ messages/day via RabbitMQ and WebSocket.",
        },
        {
            "name": "API Gateway with Rate Limiting",
            "desc": "Centralized gateway with JWT auth, per-client throttling, and Prometheus metrics.",
        },
        {
            "name": "Real-time Analytics Dashboard",
            "desc": "ClickHouse-backed analytics with streaming ingestion and React frontend.",
        },
    ]

    for p in projects:
        c.setFillColor(DARK_TEXT)
        c.setFont("Helvetica-Bold", 8.5)
        c.drawString(RIGHT_MARGIN_LEFT, y, "▸ " + p["name"])
        y -= 4.5 * mm
        y = right_multiline(p["desc"], y, size=8)
        y -= 1 * mm


def generate_cv(filename="developer_cv.pdf"):
    c = canvas.Canvas(filename, pagesize=A4)
    c.setTitle("Developer CV — Alexei Morozov")

    draw_left_column(c)
    draw_right_column(c)

    c.save()
    print(f"CV saved to: {filename}")


if __name__ == "__main__":
    generate_cv()
