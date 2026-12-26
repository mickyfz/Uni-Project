import os
import sys
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, Image, Preformatted
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.pdfgen import canvas

class CleanNumberedCanvas(canvas.Canvas):
    """Clean canvas with NO header and just a simple, minimal footer page number."""
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_page_number(num_pages)
            super().showPage()
        super().save()

    def draw_page_number(self, page_count):
        self.saveState()
        self.setFont("Helvetica", 9)
        self.setFillColor(colors.HexColor("#777777"))
        # Minimal, clean footer page number centered at bottom
        page_text = f"- Page {self._pageNumber} of {page_count} -"
        self.drawCentredString(306, 28, page_text)
        self.restoreState()

def create_report():
    pdf_filename = r"D:\Uni Project\DBMS_Project_Report.pdf"
    try:
        # Check if file can be opened for writing
        with open(pdf_filename, "ab"):
            pass
    except PermissionError:
        pdf_filename = r"D:\Uni Project\DBMS_Project_Report_Updated.pdf"
    doc = SimpleDocTemplate(
        pdf_filename,
        pagesize=letter,
        leftMargin=54,
        rightMargin=54,
        topMargin=50,
        bottomMargin=45
    )

    styles = getSampleStyleSheet()

    # Custom typography
    title_style = ParagraphStyle(
        'DocTitle',
        parent=styles['Heading1'],
        fontName='Helvetica-Bold',
        fontSize=18,
        leading=22,
        textColor=colors.HexColor("#0f172a"),
        spaceAfter=4,
        alignment=0
    )

    h1_style = ParagraphStyle(
        'SectionH1',
        parent=styles['Heading1'],
        fontName='Helvetica-Bold',
        fontSize=13,
        leading=16,
        textColor=colors.HexColor("#1e3a8a"),
        spaceBefore=14,
        spaceAfter=5,
        keepWithNext=True
    )

    h2_style = ParagraphStyle(
        'SectionH2',
        parent=styles['Heading2'],
        fontName='Helvetica-Bold',
        fontSize=10.5,
        leading=14,
        textColor=colors.HexColor("#1e293b"),
        spaceBefore=8,
        spaceAfter=4,
        keepWithNext=True
    )

    body_style = ParagraphStyle(
        'Body',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9.5,
        leading=13.5,
        textColor=colors.HexColor("#334155"),
        spaceAfter=5
    )

    bullet_style = ParagraphStyle(
        'Bullet',
        parent=body_style,
        leftIndent=14,
        firstLineIndent=-10,
        spaceAfter=3
    )

    code_style = ParagraphStyle(
        'CodeStyle',
        fontName='Courier',
        fontSize=8,
        leading=10.5,
        textColor=colors.HexColor("#0f172a"),
        spaceAfter=4
    )

    story = []

    # Title Banner (Clean, no university name/student info as requested)
    story.append(Paragraph("Online Semester Examination & Video Viva System", title_style))
    story.append(Paragraph("Database Management Systems (DBMS) Project Report", ParagraphStyle('Sub', parent=body_style, fontSize=10, textColor=colors.HexColor("#64748b"))))
    story.append(Spacer(1, 10))

    # 1. Abstract
    story.append(Paragraph("• Abstract or Executive Summary", h1_style))
    story.append(Paragraph(
        "This project presents the relational database design and implementation of an <b>Online Semester Examination and Video Viva System</b>. "
        "The system provides a unified platform where students can take quizzes and upload video responses for oral vivas, while teachers can evaluate both and assign marks. "
        "A key requirement of university academic evaluation is dividing the semester into two parts: <b>Midterm</b> and <b>Final</b>. "
        "The relational database schema is modeled to handle student and teacher user roles, course enrollments, separate Midterm/Final assessments, MCQ auto-scoring, video submissions, and consolidated semester mark calculation.",
        body_style
    ))
    story.append(Spacer(1, 6))

    # 2. Table of Contents
    story.append(Paragraph("• Table of Contents", h1_style))
    toc_data = [
        [Paragraph("<b>Section Title</b>", body_style), Paragraph("<b>Page Reference / Summary</b>", body_style)],
        [Paragraph("Abstract or Executive Summary", body_style), Paragraph("Project summary and scope", body_style)],
        [Paragraph("Table of Contents", body_style), Paragraph("Report outline and index", body_style)],
        [Paragraph("Introduction", body_style), Paragraph("Background of semester assessments & viva", body_style)],
        [Paragraph("Problem Statement", body_style), Paragraph("Challenges in traditional oral viva and exams", body_style)],
        [Paragraph("Objectives", body_style), Paragraph("Key technical and functional goals", body_style)],
        [Paragraph("Requirement Analysis", body_style), Paragraph("Functional and non-functional requirements", body_style)],
        [Paragraph("Business Rules", body_style), Paragraph("Data integrity, constraints and relationships", body_style)],
        [Paragraph("Entity-Relationship Diagram (ERD)", body_style), Paragraph("Visual ER diagram and entity definitions", body_style)],
        [Paragraph("Normalization", body_style), Paragraph("1NF, 2NF, and 3NF normalization breakdown", body_style)],
        [Paragraph("Tools and Technologies", body_style), Paragraph("DBMS engine, backend, frontend, diagramming", body_style)],
        [Paragraph("SQL Queries", body_style), Paragraph("DDL creation statements & easy-to-explain DML queries", body_style)],
        [Paragraph("Appendix", body_style), Paragraph("Model snippets and user interface screenshots", body_style)],
    ]
    t_toc = Table(toc_data, colWidths=[200, 304])
    t_toc.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#f8fafc")),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#cbd5e1")),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2.5),
        ('TOPPADDING', (0,0), (-1,-1), 2.5),
    ]))
    story.append(t_toc)
    story.append(Spacer(1, 8))

    # 3. Introduction
    story.append(Paragraph("• Introduction", h1_style))
    story.append(Paragraph(
        "In university computer science and engineering programs, continuous course evaluation typically consists of written exams, laboratory quizzes, and oral viva-voce tests. "
        "In a standard semester, these assessments are partitioned into two stages: the <b>Midterm</b> exam and the <b>Final</b> exam. "
        "While quizzes test theoretical grasp and multiple-choice aptitude, viva examinations assess whether the student genuinely wrote their assignments and understands the core concepts. "
        "However, organizing individual in-person vivas for large classrooms creates scheduling bottlenecks. "
        "This project models and implements a centralized relational database that manages course quizzes alongside video-based viva submissions, giving teachers a streamlined marking interface.",
        body_style
    ))
    story.append(Spacer(1, 6))

    # 4. Problem Statement
    story.append(Paragraph("• Problem Statement", h1_style))
    story.append(Paragraph(
        "Traditional semester examination tracking faces several practical challenges:",
        body_style
    ))
    story.append(Paragraph("1. <b>Scattered Mark Records:</b> Quizzes and viva marks are recorded in separate offline files or paper sheets, making it error-prone to compile final semester marks.", bullet_style))
    story.append(Paragraph("2. <b>Time Constraints During In-Person Vivas:</b> Conducting 1-on-1 oral viva for 50+ students takes dozens of classroom hours, often causing scheduling conflicts.", bullet_style))
    story.append(Paragraph("3. <b>Dual-Term Aggregation Effort:</b> Manually combining Midterm (Quiz + Viva) and Final (Quiz + Viva) marks into a single cumulative marksheet requires tedious repetitive calculation.", bullet_style))
    story.append(Spacer(1, 6))

    # 5. Objectives
    story.append(Paragraph("• Objectives", h1_style))
    story.append(Paragraph("• Design a normalized relational database supporting two user roles: <b>Student</b> and <b>Teacher</b>.", bullet_style))
    story.append(Paragraph("• Implement a dual-term structure allowing assessments to be categorized as either <b>Midterm</b> or <b>Final</b>.", bullet_style))
    story.append(Paragraph("• Allow students to answer quizzes online and upload video recordings for their viva examination.", bullet_style))
    story.append(Paragraph("• Provide teachers with tools to review student quiz answers, watch viva videos directly, and award marks.", bullet_style))
    story.append(Paragraph("• Calculate total course marks and display a complete semester marksheet for students and faculty.", bullet_style))
    story.append(Spacer(1, 8))

    # 6. Requirement Analysis
    story.append(Paragraph("• Requirement Analysis", h1_style))
    story.append(Paragraph("<b>6.1 Functional Requirements:</b>", h2_style))
    story.append(Paragraph("• <b>Authentication:</b> Students and teachers can register and log in with designated university roles.", bullet_style))
    story.append(Paragraph("• <b>Course Management:</b> Teachers can create courses and enroll students.", bullet_style))
    story.append(Paragraph("• <b>Assessment Creation:</b> Teachers can create quizzes (MCQ & Short Answer) and viva prompts for both Midterm and Final terms.", bullet_style))
    story.append(Paragraph("• <b>Quiz Taking:</b> Students can take active quizzes and submit responses before the deadline.", bullet_style))
    story.append(Paragraph("• <b>Video Viva Upload:</b> Students can upload video files (MP4/WebM) demonstrating their viva answers.", bullet_style))
    story.append(Paragraph("• <b>Grading Interface:</b> Teachers can watch the viva video in-browser, read quiz answers, and save marks with feedback.", bullet_style))
    story.append(Paragraph("• <b>Marksheet:</b> The system displays a table summarizing Midterm and Final marks for all enrolled students.", bullet_style))

    story.append(Paragraph("<b>6.2 Non-Functional Requirements:</b>", h2_style))
    story.append(Paragraph("• <b>Data Integrity:</b> Primary and foreign keys enforce referential integrity across all tables.", bullet_style))
    story.append(Paragraph("• <b>Simplicity & Usability:</b> Clean, bare-minimum interface suitable for rapid academic grading without unnecessary clutter.", bullet_style))
    story.append(Paragraph("• <b>Reliability:</b> Video files and submission timestamps are persistently stored and tracked.", bullet_style))
    story.append(Paragraph("• <b>Portability:</b> Relational SQLite database file (`db.sqlite3`) moves seamlessly across computers without complex setup.", bullet_style))
    story.append(Spacer(1, 8))

    # 7. Business Rules
    story.append(Paragraph("• Business Rules", h1_style))
    story.append(Paragraph(
        "The following database rules and constraints govern the entities and their relationships:",
        body_style
    ))
    b_rules = [
        [Paragraph("<b>Rule</b>", body_style), Paragraph("<b>Constraint Description</b>", body_style), Paragraph("<b>Database Enforcement</b>", body_style)],
        [Paragraph("1. User Roles", body_style), Paragraph("A user is strictly classified as either a Student or a Teacher.", body_style), Paragraph("<code>CHECK(role IN ('student', 'teacher'))</code>", body_style)],
        [Paragraph("2. Course Ownership", body_style), Paragraph("Each course is created and taught by one teacher.", body_style), Paragraph("Foreign Key: <code>Course.teacher_id -> User.id</code>", body_style)],
        [Paragraph("3. Student Enrollment", body_style), Paragraph("A student can enroll in multiple courses, and a course has many students (Many-to-Many).", body_style), Paragraph("Junction table: <code>academics_course_students</code>", body_style)],
        [Paragraph("4. Term Partition", body_style), Paragraph("Every Quiz and Viva must strictly belong to either Midterm or Final.", body_style), Paragraph("<code>CHECK(term IN ('midterm', 'final'))</code>", body_style)],
        [Paragraph("5. Single Submission", body_style), Paragraph("A student can submit only one answer set per quiz and one video per viva.", body_style), Paragraph("Composite Unique: <code>UNIQUE(quiz_id, student_id)</code> and <code>UNIQUE(viva_id, student_id)</code>", body_style)],
        [Paragraph("6. Mark Bounds", body_style), Paragraph("The obtained mark awarded by the teacher cannot exceed the total marks of the item.", body_style), Paragraph("Validation check: <code>obtained_marks <= total_marks</code>", body_style)]
    ]
    t_br = Table(b_rules, colWidths=[80, 240, 184])
    t_br.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#f8fafc")),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#cbd5e1")),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
        ('TOPPADDING', (0,0), (-1,-1), 3),
    ]))
    story.append(t_br)
    story.append(Spacer(1, 8))

    # 8. Entity-Relationship Diagram (ERD)
    story.append(Paragraph("• Entity-Relationship Diagram (ERD)", h1_style))
    story.append(Paragraph(
        "Below is the complete Entity-Relationship Diagram illustrating all 10 normalized database tables, primary keys (<b>PK</b>), foreign keys (<b>FK</b>), attributes, and relationship cardinalities:",
        body_style
    ))

    # Insert generated image
    er_img_path = r"D:\Uni Project\er_diagram.png"
    if os.path.exists(er_img_path):
        story.append(Image(er_img_path, width=504, height=342))
    story.append(Spacer(1, 6))

    story.append(Paragraph("<b>Entity Cardinality Summary:</b>", h2_style))
    story.append(Paragraph("• <b>Semester to Course (1 : N):</b> One academic semester contains multiple courses.", bullet_style))
    story.append(Paragraph("• <b>Teacher to Course (1 : N):</b> One faculty member instructs multiple assigned courses.", bullet_style))
    story.append(Paragraph("• <b>Course to Students (M : N):</b> Students enroll in multiple courses through a junction table.", bullet_style))
    story.append(Paragraph("• <b>Course to Quiz / Viva (1 : N):</b> Each course holds separate Midterm and Final quizzes and viva prompts.", bullet_style))
    story.append(Paragraph("• <b>Quiz to Question & Choices (1 : N):</b> Quizzes contain questions, and MCQ questions contain options.", bullet_style))
    story.append(Paragraph("• <b>Student to Submissions (1 : N):</b> Each student submits their responses, linked via foreign keys.", bullet_style))
    story.append(Spacer(1, 8))

    # 9. Normalization
    story.append(Paragraph("• Normalization", h1_style))
    story.append(Paragraph(
        "Database normalization was applied up to <b>Third Normal Form (3NF)</b> to eliminate data duplication and avoid insertion, update, and deletion anomalies:",
        body_style
    ))
    story.append(Paragraph(
        "<b>1. First Normal Form (1NF):</b><br/>"
        "• All column values are atomic (indivisible). For example, rather than storing multiple MCQ options in a single comma-separated string inside <code>QuizQuestion</code>, each option is split into its own atomic row inside the <code>QuizChoice</code> table.<br/>"
        "• Each table has a designated primary key ensuring unique row identification.",
        body_style
    ))
    story.append(Paragraph(
        "<b>2. Second Normal Form (2NF):</b><br/>"
        "• The tables are already in 1NF and contain no partial dependencies. All non-key attributes depend on the entire primary key.<br/>"
        "• In the student submission tables (<code>QuizSubmission</code> and <code>VivaSubmission</code>), assessment details such as <code>total_marks</code> or <code>duration_minutes</code> are not repeated. Instead, they reside in <code>Quiz</code> and <code>VivaAssessment</code> and are referenced via Foreign Keys.",
        body_style
    ))
    story.append(Paragraph(
        "<b>3. Third Normal Form (3NF):</b><br/>"
        "• The tables are in 2NF and have no transitive dependencies (non-key columns depending on other non-key columns).<br/>"
        "• For instance, in <code>Quiz</code>, we only store <code>course_id</code>. Course title and teacher information are not stored inside the quiz table; they are retrieved by joining with <code>Course</code> and <code>User</code> tables. If a teacher's name or course title changes, it only needs to be updated in one single place.",
        body_style
    ))
    story.append(Spacer(1, 8))

    # 10. Tools and Technologies
    story.append(Paragraph("• Tools and Technologies", h1_style))
    tech_data = [
        [Paragraph("<b>Category</b>", body_style), Paragraph("<b>Technology Used</b>", body_style), Paragraph("<b>Purpose in Project</b>", body_style)],
        [Paragraph("Database Management System (DBMS)", body_style), Paragraph("SQLite3 (ANSI SQL Compatible)", body_style), Paragraph("Relational data storage, foreign key enforcement, and query processing.", body_style)],
        [Paragraph("Backend Framework", body_style), Paragraph("Python 3.12 / Django", body_style), Paragraph("Application routing, authentication, and SQL generation through ORM.", body_style)],
        [Paragraph("Frontend Technologies", body_style), Paragraph("HTML5, CSS3, Bootstrap 5", body_style), Paragraph("Simple, student-friendly user interface, tables, and forms.", body_style)],
        [Paragraph("Media Playback", body_style), Paragraph("HTML5 <code>&lt;video&gt;</code> Player", body_style), Paragraph("In-browser playback of student viva video recordings for teacher marking.", body_style)],
        [Paragraph("Diagramming & Design", body_style), Paragraph("Entity-Relationship (ER) Modeler", body_style), Paragraph("Visualizing relational schemas, primary/foreign key connections.", body_style)]
    ]
    t_tech = Table(tech_data, colWidths=[140, 160, 204])
    t_tech.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#f8fafc")),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#cbd5e1")),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
        ('TOPPADDING', (0,0), (-1,-1), 3),
    ]))
    story.append(t_tech)
    story.append(Spacer(1, 10))

    # 11. SQL Queries
    story.append(Paragraph("• SQL Queries", h1_style))
    story.append(Paragraph(
        "Below are the essential DDL (Data Definition Language) table structures and practical DML (Data Manipulation Language) queries used in the project. These queries are simple, direct, and straightforward to explain during viva examinations.",
        body_style
    ))

    story.append(Paragraph("<b>11.1 DDL: Table Creation with Constraints</b>", h2_style))
    sql_ddl = (
        "-- 1. Create Courses Table\n"
        "CREATE TABLE academics_course (\n"
        "    id INTEGER PRIMARY KEY AUTOINCREMENT,\n"
        "    code VARCHAR(20) UNIQUE NOT NULL,\n"
        "    title VARCHAR(150) NOT NULL,\n"
        "    semester_id INTEGER REFERENCES academics_semester(id),\n"
        "    teacher_id INTEGER REFERENCES core_customuser(id)\n"
        ");\n\n"
        "-- 2. Create Quiz Table with Term Constraint\n"
        "CREATE TABLE evaluations_quiz (\n"
        "    id INTEGER PRIMARY KEY AUTOINCREMENT,\n"
        "    course_id INTEGER REFERENCES academics_course(id) ON DELETE CASCADE,\n"
        "    term VARCHAR(10) CHECK(term IN ('midterm', 'final')) NOT NULL,\n"
        "    title VARCHAR(200) NOT NULL,\n"
        "    total_marks INTEGER NOT NULL DEFAULT 20\n"
        ");\n\n"
        "-- 3. Create Viva Submission Table with Unique Constraint\n"
        "CREATE TABLE evaluations_vivasubmission (\n"
        "    id INTEGER PRIMARY KEY AUTOINCREMENT,\n"
        "    viva_id INTEGER REFERENCES evaluations_vivaassessment(id) ON DELETE CASCADE,\n"
        "    student_id INTEGER REFERENCES core_customuser(id) ON DELETE CASCADE,\n"
        "    video_file VARCHAR(100) NOT NULL,\n"
        "    obtained_marks DECIMAL(5,2) DEFAULT NULL,\n"
        "    is_graded BOOLEAN DEFAULT 0,\n"
        "    teacher_feedback TEXT,\n"
        "    UNIQUE(viva_id, student_id)\n"
        ");"
    )
    story.append(Preformatted(sql_ddl, code_style))
    story.append(Spacer(1, 6))

    story.append(Paragraph("<b>11.2 DML: Practical Queries (Easy to Explain in Viva)</b>", h2_style))

    story.append(Paragraph("<b>Query 1: Select all Midterm quizzes for a specific course</b><br/>"
                           "<i>Explanation: Uses a basic SELECT with a WHERE clause filtering by course_id and term.</i>", body_style))
    q1_text = (
        "SELECT id, title, total_marks \n"
        "FROM evaluations_quiz \n"
        "WHERE course_id = 1 AND term = 'midterm';"
    )
    story.append(Preformatted(q1_text, code_style))
    story.append(Spacer(1, 4))

    story.append(Paragraph("<b>Query 2: Check student marks for a quiz (INNER JOIN)</b><br/>"
                           "<i>Explanation: Joins the Student table with QuizSubmission to show each student's name, ID, and obtained mark.</i>", body_style))
    q2_text = (
        "SELECT u.username, u.university_id, qs.obtained_marks, q.title\n"
        "FROM evaluations_quizsubmission qs\n"
        "JOIN core_customuser u ON qs.student_id = u.id\n"
        "JOIN evaluations_quiz q ON qs.quiz_id = q.id\n"
        "WHERE q.id = 1;"
    )
    story.append(Preformatted(q2_text, code_style))
    story.append(Spacer(1, 4))

    story.append(Paragraph("<b>Query 3: Find video viva submissions waiting for teacher to grade</b><br/>"
                           "<i>Explanation: Filters submissions where <code>is_graded = 0</code> so the teacher knows which videos need marks.</i>", body_style))
    q3_text = (
        "SELECT vs.id, u.username, v.title, vs.video_file\n"
        "FROM evaluations_vivasubmission vs\n"
        "JOIN core_customuser u ON vs.student_id = u.id\n"
        "JOIN evaluations_vivaassessment v ON vs.viva_id = v.id\n"
        "WHERE vs.is_graded = 0;"
    )
    story.append(Preformatted(q3_text, code_style))
    story.append(Spacer(1, 4))

    story.append(Paragraph("<b>Query 4: Calculate total quiz marks obtained by each student (SUM & GROUP BY)</b><br/>"
                           "<i>Explanation: Uses the aggregate function <code>SUM()</code> grouped by student ID to find each student's total score.</i>", body_style))
    q4_text = (
        "SELECT u.username, u.university_id, SUM(qs.obtained_marks) AS total_quiz_marks\n"
        "FROM evaluations_quizsubmission qs\n"
        "JOIN core_customuser u ON qs.student_id = u.id\n"
        "GROUP BY u.id, u.username, u.university_id;"
    )
    story.append(Preformatted(q4_text, code_style))
    story.append(Spacer(1, 8))

    # 12. Appendix
    story.append(Paragraph("• Appendix", h1_style))
    story.append(Paragraph("<b>A.1 Django Model Relational Code Snippet</b>", h2_style))
    py_code = (
        "# Model showing Foreign Keys, Choice Field, and Unique Constraint\n"
        "class VivaSubmission(models.Model):\n"
        "    viva = models.ForeignKey(VivaAssessment, on_delete=models.CASCADE, related_name='submissions')\n"
        "    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)\n"
        "    video_file = models.FileField(upload_to='viva_videos/')\n"
        "    notes = models.TextField(blank=True)\n"
        "    obtained_marks = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)\n"
        "    is_graded = models.BooleanField(default=False)\n"
        "    teacher_feedback = models.TextField(blank=True)\n\n"
        "    class Meta:\n"
        "        unique_together = ('viva', 'student')  # Enforces 1 submission per student"
    )
    story.append(Preformatted(py_code, code_style))
    story.append(Spacer(1, 6))

    story.append(Paragraph("<b>A.2 Screen Layout & User Interface Workflow</b>", h2_style))
    ui_table_data = [
        [Paragraph("<b>Screen Name</b>", body_style), Paragraph("<b>User</b>", body_style), Paragraph("<b>Key Functions & Displayed Information</b>", body_style)],
        [Paragraph("Login / Register", body_style), Paragraph("Both", body_style), Paragraph("Simple form to log in or register with role choice (Student / Teacher).", body_style)],
        [Paragraph("Teacher Dashboard", body_style), Paragraph("Teacher", body_style), Paragraph("Lists courses, pending submissions alert, and '+ Add Course/Quiz/Viva' buttons.", body_style)],
        [Paragraph("Student Dashboard", body_style), Paragraph("Student", body_style), Paragraph("Displays enrolled courses, available quizzes to take, and video viva upload links.", body_style)],
        [Paragraph("Watch Video & Give Mark", body_style), Paragraph("Teacher", body_style), Paragraph("Embedded video player to watch student's viva video and an input box to save marks.", body_style)],
        [Paragraph("Semester Mark Sheet", body_style), Paragraph("Both", body_style), Paragraph("Table showing student marks for Midterm (Quiz + Viva), Final, and Grand Total.", body_style)]
    ]
    t_ui = Table(ui_table_data, colWidths=[120, 60, 324])
    t_ui.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#f8fafc")),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#cbd5e1")),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
        ('TOPPADDING', (0,0), (-1,-1), 3),
    ]))
    story.append(t_ui)

    # Build PDF with clean canvas
    doc.build(story, canvasmaker=CleanNumberedCanvas)
    print(f"PDF successfully generated at: {pdf_filename}")

if __name__ == '__main__':
    create_report()
