"""
Generate a classic, strictly monochrome (black & white) LaTeX-style single-page
resume PDF matching the traditional Overleaf / Jake's Resume layout.
"""

from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import (
    BaseDocTemplate,
    Frame,
    HRFlowable,
    PageTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)

BLACK = colors.black
PAGE_W, PAGE_H = letter
MARGIN_X = 36
MARGIN_TOP = 28
MARGIN_BOTTOM = 26
CONTENT_W = PAGE_W - (2 * MARGIN_X)  # 540 pt


def section_header(title, styles, space_before=7.5):
    """Classic LaTeX \\section with small-caps feel and full-width thin rule."""
    return [
        Spacer(1, space_before),
        Paragraph(f"<b>{title}</b>", styles["section"]),
        HRFlowable(
            width="100%",
            thickness=0.6,
            color=BLACK,
            spaceBefore=1,
            spaceAfter=3.5,
        ),
    ]


def two_col_row(left_html, right_html, left_style, right_style, left_ratio=0.72):
    """Borderless left/right aligned row matching LaTeX \\resumeSubheading."""
    left_w = CONTENT_W * left_ratio
    right_w = CONTENT_W - left_w
    tbl = Table(
        [[Paragraph(left_html, left_style), Paragraph(right_html, right_style)]],
        colWidths=[left_w, right_w],
    )
    tbl.setStyle(
        TableStyle(
            [
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("ALIGN", (0, 0), (0, -1), "LEFT"),
                ("ALIGN", (1, 0), (1, -1), "RIGHT"),
                ("LEFTPADDING", (0, 0), (-1, -1), 0),
                ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                ("TOPPADDING", (0, 0), (-1, -1), 0),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 0.5),
            ]
        )
    )
    return tbl


def link(url, label):
    """Pure black LaTeX hidelinks-style hyperlink."""
    return f'<a href="{url}" color="#000000">{label}</a>'


def create_resume_pdf(filename="resume.pdf"):
    doc = BaseDocTemplate(
        filename,
        pagesize=letter,
        leftMargin=MARGIN_X,
        rightMargin=MARGIN_X,
        topMargin=MARGIN_TOP,
        bottomMargin=MARGIN_BOTTOM,
        title="Aayush Anil Haral - Resume",
        author="Aayush Anil Haral",
        subject="Resume",
    )
    frame = Frame(
        MARGIN_X,
        MARGIN_BOTTOM,
        CONTENT_W,
        PAGE_H - MARGIN_TOP - MARGIN_BOTTOM,
        leftPadding=0,
        rightPadding=0,
        topPadding=0,
        bottomPadding=0,
        id="normal",
    )
    page_counter = {"total": 0}

    def on_page(canvas, document):
        page_counter["total"] = document.page

    doc.addPageTemplates([PageTemplate(id="resume", frames=[frame], onPage=on_page)])

    styles = {
        "name": ParagraphStyle(
            "Name",
            fontName="Times-Bold",
            fontSize=21,
            leading=23.5,
            textColor=BLACK,
            alignment=1,
            spaceAfter=1.5,
        ),
        "tagline": ParagraphStyle(
            "Tagline",
            fontName="Times-Roman",
            fontSize=9.3,
            leading=11.5,
            textColor=BLACK,
            alignment=1,
            spaceAfter=2.5,
        ),
        "contact": ParagraphStyle(
            "Contact",
            fontName="Times-Roman",
            fontSize=8.6,
            leading=11,
            textColor=BLACK,
            alignment=1,
            spaceAfter=0,
        ),
        "section": ParagraphStyle(
            "Section",
            fontName="Times-Bold",
            fontSize=10.2,
            leading=12,
            textColor=BLACK,
            spaceBefore=0,
            spaceAfter=0,
        ),
        "body": ParagraphStyle(
            "Body",
            fontName="Times-Roman",
            fontSize=9.0,
            leading=11.8,
            textColor=BLACK,
            alignment=4,  # justified
            spaceAfter=0,
        ),
        "entry_left": ParagraphStyle(
            "EntryLeft",
            fontName="Times-Roman",
            fontSize=9.2,
            leading=11.6,
            textColor=BLACK,
            alignment=0,
        ),
        "entry_right": ParagraphStyle(
            "EntryRight",
            fontName="Times-Roman",
            fontSize=8.9,
            leading=11.6,
            textColor=BLACK,
            alignment=2,
        ),
        "sub_left": ParagraphStyle(
            "SubLeft",
            fontName="Times-Italic",
            fontSize=8.7,
            leading=11,
            textColor=BLACK,
            alignment=0,
        ),
        "sub_right": ParagraphStyle(
            "SubRight",
            fontName="Times-Italic",
            fontSize=8.7,
            leading=11,
            textColor=BLACK,
            alignment=2,
        ),
        "skill_line": ParagraphStyle(
            "SkillLine",
            fontName="Times-Roman",
            fontSize=9.0,
            leading=12,
            textColor=BLACK,
            leftIndent=8,
            spaceAfter=0.8,
        ),
        "bullet": ParagraphStyle(
            "Bullet",
            fontName="Times-Roman",
            fontSize=8.9,
            leading=11.4,
            textColor=BLACK,
            leftIndent=15,
            firstLineIndent=-8,
            spaceAfter=0.8,
            alignment=0,
        ),
    }

    story = []

    # ==========================================================
    # HEADER (Classic Centered LaTeX Title Block — Pure B&W)
    # ==========================================================
    story.append(Paragraph("AAYUSH ANIL HARAL", styles["name"]))
    story.append(
        Paragraph(
            "Computer Engineering Student | Aspiring Full-Stack Developer",
            styles["tagline"],
        )
    )
    story.append(
        Paragraph(
            f"{link('tel:+919834869758', '+91 98348 69758')} &nbsp;|&nbsp; "
            f"{link('mailto:aayushharal05@gmail.com', 'aayushharal05@gmail.com')} &nbsp;|&nbsp; "
            f"Nashik, Maharashtra, India",
            styles["contact"],
        )
    )
    story.append(
        Paragraph(
            f"{link('https://aayushharal.vercel.app/', 'aayushharal.vercel.app')} &nbsp;|&nbsp; "
            f"{link('https://www.linkedin.com/in/aayush-haral-8b4113305', 'linkedin.com/in/aayush-haral-8b4113305')} &nbsp;|&nbsp; "
            f"{link('https://github.com/aayush-haral', 'github.com/aayush-haral')}",
            styles["contact"],
        )
    )
    story.append(Spacer(1, 3))

    # ==========================================================
    # OBJECTIVE / SUMMARY
    # ==========================================================
    story.extend(section_header("SUMMARY", styles, space_before=6))
    story.append(
        Paragraph(
            "Computer Engineering student with hands-on experience in web and software development "
            "using HTML5, CSS3, JavaScript, React.js, PHP, Java, Python, MySQL, and MongoDB. "
            "Passionate about clean code, modern web technologies, and building practical software "
            "solutions. Seeking an opportunity as a Software Developer or Full-Stack Developer to "
            "apply technical skills and contribute to real-world engineering projects.",
            styles["body"],
        )
    )

    # ==========================================================
    # EDUCATION
    # ==========================================================
    story.extend(section_header("EDUCATION", styles))

    story.append(
        two_col_row(
            "<b>Guru Gobind Singh College of Engineering and Research Centre</b>",
            "Nashik, Maharashtra",
            styles["entry_left"],
            styles["entry_right"],
            left_ratio=0.73,
        )
    )
    story.append(
        two_col_row(
            "Bachelor of Engineering (B.E.) in Computer Engineering — SPPU",
            "2023 – Present (Pursuing)",
            styles["sub_left"],
            styles["sub_right"],
            left_ratio=0.73,
        )
    )
    story.append(Spacer(1, 4))

    story.append(
        two_col_row(
            "<b>State Board of Maharashtra</b> — Higher Secondary Certificate (HSC)",
            "2022 – 2023",
            styles["entry_left"],
            styles["entry_right"],
            left_ratio=0.78,
        )
    )
    story.append(
        two_col_row(
            "Science Stream (Physics, Chemistry, Mathematics)",
            "Percentage: 71%",
            styles["sub_left"],
            styles["sub_right"],
            left_ratio=0.75,
        )
    )
    story.append(Spacer(1, 4))

    story.append(
        two_col_row(
            "<b>State Board of Maharashtra</b> — Secondary School Certificate (SSC)",
            "2019 – 2020",
            styles["entry_left"],
            styles["entry_right"],
            left_ratio=0.78,
        )
    )
    story.append(
        two_col_row(
            "High School Education",
            "Percentage: 82%",
            styles["sub_left"],
            styles["sub_right"],
            left_ratio=0.75,
        )
    )

    # ==========================================================
    # TECHNICAL SKILLS
    # ==========================================================
    story.extend(section_header("TECHNICAL SKILLS", styles))
    skills = [
        ("Frontend", "HTML5, CSS3, JavaScript (ES6+), React.js"),
        ("Backend", "Java, PHP, Python"),
        ("Databases", "MySQL, MongoDB"),
        ("Developer Tools", "Git, GitHub, VS Code"),
        ("Languages", "Marathi, Hindi, English"),
    ]
    for label, items in skills:
        story.append(Paragraph(f"<b>{label}:</b> {items}", styles["skill_line"]))

    # ==========================================================
    # PROJECTS
    # ==========================================================
    story.extend(section_header("PROJECTS", styles))
    story.append(
        two_col_row(
            "<b>Personal Developer Portfolio Website</b> &nbsp;|&nbsp; "
            "<i>HTML5, CSS3, JavaScript, Vercel</i>",
            f"{link('https://aayushharal.vercel.app/', 'aayushharal.vercel.app')}",
            styles["entry_left"],
            styles["entry_right"],
            left_ratio=0.72,
        )
    )
    story.append(
        Paragraph(
            f"&bull;&nbsp; Designed and built a responsive single-page portfolio with persistent "
            f"dark/light theme switching and mobile-first navigation.",
            styles["bullet"],
        )
    )
    story.append(
        Paragraph(
            f"&bull;&nbsp; Implemented lightweight scroll-reveal animations, accessible semantic HTML, "
            f"Open Graph metadata, sitemap.xml, and robots.txt.",
            styles["bullet"],
        )
    )
    story.append(
        Paragraph(
            f"&bull;&nbsp; Integrated client-side validated contact form, Google Form fallback, "
            f"automated PDF resume pipeline, and continuous deployment via GitHub "
            f"({link('https://github.com/AayushHaral/aayushharal05', 'github.com/AayushHaral/aayushharal05')}).",
            styles["bullet"],
        )
    )

    # ==========================================================
    # CERTIFICATIONS & VIRTUAL INTERNSHIPS
    # ==========================================================
    story.extend(section_header("CERTIFICATIONS &amp; VIRTUAL INTERNSHIPS", styles))
    certs = [
        (
            "Advanced Robotics Using AI &amp; IoT",
            "EduSkills Academy — 8-week virtual internship | Grade: Outstanding",
            "Aug 2026",
        ),
        (
            "Full Stack PHP Development",
            "EduSkills Academy — 10-week virtual internship | Credential ID: 621033",
            "Mar 2026",
        ),
        (
            "Ethical Hacking",
            "EduSkills Academy — 10-week virtual internship | Grade: Outstanding",
            "Dec 2025",
        ),
        (
            "Zscaler Zero Trust Cloud Security",
            "EduSkills Academy — 10-week virtual internship | Grade: Excellent",
            "Sep 2025",
        ),
    ]
    for title, details, date in certs:
        story.append(
            two_col_row(
                f"<b>{title}</b>",
                date,
                styles["entry_left"],
                styles["entry_right"],
                left_ratio=0.82,
            )
        )
        story.append(Paragraph(f"&bull;&nbsp; {details}", styles["bullet"]))
        story.append(Spacer(1, 2.5))

    # ==========================================================
    # WORKSHOPS & TECHNICAL EVENTS
    # ==========================================================
    story.extend(section_header("WORKSHOPS &amp; TECHNICAL EVENTS", styles))

    story.append(
        two_col_row(
            "<b>AIML, Deep Learning &amp; Generative AI</b> — <i>30-Hour Hands-On Training Workshop</i>",
            "Oct 5 – Oct 19, 2026",
            styles["entry_left"],
            styles["entry_right"],
            left_ratio=0.76,
        )
    )
    story.append(
        Paragraph(
            "&bull;&nbsp; Organized by Computer Engineering Department, Guru Gobind Singh College "
            "of Engineering &amp; Research Centre, Nashik, in collaboration with SoftCrowd Technologies, Nashik.",
            styles["bullet"],
        )
    )
    story.append(Spacer(1, 3))

    story.append(
        two_col_row(
            "<b>Agentic AI Workshop</b> — <i>5-Day Hands-On Training Workshop</i>",
            "Sep 7 – Sep 13, 2026",
            styles["entry_left"],
            styles["entry_right"],
            left_ratio=0.76,
        )
    )
    story.append(
        Paragraph(
            "&bull;&nbsp; Organized by Computer Engineering Department, Guru Gobind Singh College "
            "of Engineering &amp; Research Centre, Nashik, in collaboration with YSM Info Solution "
            "Nashik and AI Leela Nashik.",
            styles["bullet"],
        )
    )

    # ==========================================================
    # PROFESSIONAL AFFILIATIONS
    # ==========================================================
    story.extend(section_header("PROFESSIONAL AFFILIATIONS", styles))
    story.append(
        two_col_row(
            "<b>Association for Computing Machinery (ACM)</b> — <i>Student Member</i>",
            "Member ID: #9834869",
            styles["entry_left"],
            styles["entry_right"],
            left_ratio=0.75,
        )
    )
    story.append(
        Paragraph(
            "&bull;&nbsp; Active member engaging with computing research through the ACM Digital "
            "Library and adhering to the ACM Code of Ethics.",
            styles["bullet"],
        )
    )

    # ==========================================================
    # ADDITIONAL INFORMATION / INTERESTS
    # ==========================================================
    story.extend(section_header("ADDITIONAL INFORMATION", styles))
    story.append(
        Paragraph(
            "<b>Interests:</b> Coding &amp; Problem Solving, Learning New Technologies, "
            "Web Designing, Listening to Music",
            styles["skill_line"],
        )
    )
    story.append(
        Paragraph(
            f"<b>WhatsApp:</b> {link('https://wa.me/919503423644', '+91 95034 23644')} &nbsp;|&nbsp; "
            "<b>Location:</b> Nashik, Maharashtra, India",
            styles["skill_line"],
        )
    )

    doc.build(story)
    print(f"Generated '{filename}' ({page_counter['total']} page(s)) in monochrome LaTeX format.")


if __name__ == "__main__":
    create_resume_pdf("resume.pdf")
