import os
from PIL import Image, ImageDraw, ImageFont

def draw_er_diagram(output_path="D:/Uni Project/er_diagram.png"):
    width, height = 1400, 950
    img = Image.new("RGB", (width, height), "#ffffff")
    draw = ImageDraw.Draw(img)

    # Try to load Windows standard fonts, fallback to default if not found
    try:
        font_title = ImageFont.truetype("arialbd.ttf", 16)
        font_bold = ImageFont.truetype("arialbd.ttf", 13)
        font_regular = ImageFont.truetype("arial.ttf", 12)
        font_small = ImageFont.truetype("arial.ttf", 11)
        font_cardinality = ImageFont.truetype("arialbd.ttf", 13)
    except IOError:
        font_title = ImageFont.load_default()
        font_bold = font_title
        font_regular = font_title
        font_small = font_title
        font_cardinality = font_title

    # Table layout definitions: (x, y, w, title, color, fields)
    # field: (name, type, is_pk, is_fk)
    tables = {
        "User": {
            "x": 60, "y": 60, "w": 250, "color": "#1e3a8a",
            "fields": [
                ("id", "INTEGER", True, False),
                ("username", "VARCHAR(150)", False, False),
                ("role", "VARCHAR(10)", False, False),
                ("university_id", "VARCHAR(30)", False, False),
                ("email", "VARCHAR(254)", False, False),
                ("department", "VARCHAR(100)", False, False)
            ]
        },
        "Semester": {
            "x": 380, "y": 60, "w": 220, "color": "#0369a1",
            "fields": [
                ("id", "INTEGER", True, False),
                ("name", "VARCHAR(50)", False, False),
                ("is_active", "BOOLEAN", False, False)
            ]
        },
        "Course": {
            "x": 670, "y": 60, "w": 250, "color": "#1d4ed8",
            "fields": [
                ("id", "INTEGER", True, False),
                ("code", "VARCHAR(20)", False, False),
                ("title", "VARCHAR(150)", False, False),
                ("semester_id", "INTEGER", False, True),
                ("teacher_id", "INTEGER", False, True)
            ]
        },
        "Course_Students": {
            "x": 990, "y": 60, "w": 220, "color": "#475569",
            "fields": [
                ("id", "INTEGER", True, False),
                ("course_id", "INTEGER", False, True),
                ("student_id", "INTEGER", False, True)
            ]
        },
        "Quiz": {
            "x": 480, "y": 320, "w": 240, "color": "#2563eb",
            "fields": [
                ("id", "INTEGER", True, False),
                ("course_id", "INTEGER", False, True),
                ("term", "VARCHAR(10)", False, False),
                ("title", "VARCHAR(200)", False, False),
                ("total_marks", "INTEGER", False, False),
                ("duration_mins", "INTEGER", False, False)
            ]
        },
        "VivaAssessment": {
            "x": 860, "y": 320, "w": 250, "color": "#15803d",
            "fields": [
                ("id", "INTEGER", True, False),
                ("course_id", "INTEGER", False, True),
                ("term", "VARCHAR(10)", False, False),
                ("title", "VARCHAR(200)", False, False),
                ("description", "TEXT", False, False),
                ("total_marks", "INTEGER", False, False)
            ]
        },
        "QuizQuestion": {
            "x": 160, "y": 590, "w": 240, "color": "#0284c7",
            "fields": [
                ("id", "INTEGER", True, False),
                ("quiz_id", "INTEGER", False, True),
                ("question_text", "TEXT", False, False),
                ("question_type", "VARCHAR(20)", False, False),
                ("marks", "INTEGER", False, False)
            ]
        },
        "QuizSubmission": {
            "x": 480, "y": 590, "w": 250, "color": "#4f46e5",
            "fields": [
                ("id", "INTEGER", True, False),
                ("quiz_id", "INTEGER", False, True),
                ("student_id", "INTEGER", False, True),
                ("obtained_marks", "DECIMAL(5,2)", False, False),
                ("is_graded", "BOOLEAN", False, False),
                ("submitted_at", "DATETIME", False, False)
            ]
        },
        "VivaSubmission": {
            "x": 860, "y": 590, "w": 250, "color": "#047857",
            "fields": [
                ("id", "INTEGER", True, False),
                ("viva_id", "INTEGER", False, True),
                ("student_id", "INTEGER", False, True),
                ("video_file", "VARCHAR(100)", False, False),
                ("obtained_marks", "DECIMAL(5,2)", False, False),
                ("is_graded", "BOOLEAN", False, False)
            ]
        },
        "QuizChoice": {
            "x": 160, "y": 790, "w": 240, "color": "#0891b2",
            "fields": [
                ("id", "INTEGER", True, False),
                ("question_id", "INTEGER", False, True),
                ("choice_text", "VARCHAR(300)", False, False),
                ("is_correct", "BOOLEAN", False, False)
            ]
        }
    }

    # Draw grid background dots for clean professional blueprint look
    for gx in range(0, width, 25):
        for gy in range(0, height, 25):
            draw.point((gx, gy), fill="#f1f5f9")

    # Helper function to draw an entity table
    coords = {}
    row_height = 24
    header_height = 34

    for name, tbl in tables.items():
        x, y, w = tbl["x"], tbl["y"], tbl["w"]
        n_fields = len(tbl["fields"])
        total_h = header_height + (n_fields * row_height) + 6
        coords[name] = {"x": x, "y": y, "w": w, "h": total_h, "cx": x + w//2, "cy": y + total_h//2}

        # Subtle card shadow
        draw.rectangle([x+3, y+3, x+w+3, y+total_h+3], fill="#e2e8f0")
        # Main background
        draw.rectangle([x, y, x+w, y+total_h], fill="#ffffff", outline="#94a3b8", width=1)

        # Header bar
        draw.rectangle([x, y, x+w, y+header_height], fill=tbl["color"])
        draw.text((x + 12, y + 8), name, fill="#ffffff", font=font_title)

        # Draw fields
        curr_y = y + header_height + 4
        for field_name, ftype, is_pk, is_fk in tbl["fields"]:
            # Background alternating stripes
            if is_pk:
                draw.rectangle([x+1, curr_y-2, x+w-1, curr_y+row_height-4], fill="#eff6ff")
            
            # Badge
            if is_pk:
                draw.rectangle([x + 8, curr_y + 1, x + 34, curr_y + 15], fill="#dbeafe", outline="#3b82f6", width=1)
                draw.text((x + 11, curr_y + 2), "PK", fill="#1d4ed8", font=font_small)
            elif is_fk:
                draw.rectangle([x + 8, curr_y + 1, x + 34, curr_y + 15], fill="#f1f5f9", outline="#64748b", width=1)
                draw.text((x + 11, curr_y + 2), "FK", fill="#475569", font=font_small)

            # Field name
            text_x = x + 42
            draw.text((text_x, curr_y + 2), field_name, fill="#0f172a" if (is_pk or is_fk) else "#334155", font=font_bold if is_pk else font_regular)

            # Type
            type_bbox = draw.textbbox((0, 0), ftype, font=font_small)
            type_w = type_bbox[2] - type_bbox[0]
            draw.text((x + w - type_w - 10, curr_y + 3), ftype, fill="#64748b", font=font_small)

            curr_y += row_height

    # Helper function to draw relationship lines
    def draw_rel(src, dst, p1, p2, src_card="1", dst_card="N", label=""):
        line_color = "#334155"
        # Draw line
        draw.line([p1, p2], fill=line_color, width=2)

        # Draw end dots
        draw.ellipse([p1[0]-3, p1[1]-3, p1[0]+3, p1[1]+3], fill=line_color)
        draw.ellipse([p2[0]-3, p2[1]-3, p2[0]+3, p2[1]+3], fill=line_color)

        # Draw cardinality badges
        draw.text((p1[0] + 6, p1[1] - 16), src_card, fill="#1e3a8a", font=font_cardinality)
        draw.text((p2[0] + 6, p2[1] - 16), dst_card, fill="#b91c1c", font=font_cardinality)

    # 1. Semester -> Course (1 : N)
    p1 = (coords["Semester"]["x"] + coords["Semester"]["w"], coords["Semester"]["y"] + 60)
    p2 = (coords["Course"]["x"], coords["Course"]["y"] + 60)
    draw_rel("Semester", "Course", p1, p2, "1", "N")

    # 2. User (Teacher) -> Course (1 : N)
    p1 = (coords["User"]["x"] + coords["User"]["w"], coords["User"]["y"] + 120)
    # Step line to course
    draw.line([(p1[0], p1[1]), (640, p1[1]), (640, coords["Course"]["y"] + 100), (coords["Course"]["x"], coords["Course"]["y"] + 100)], fill="#334155", width=2)
    draw.text((p1[0] + 5, p1[1] - 16), "1 (Teacher)", fill="#1e3a8a", font=font_cardinality)
    draw.text((coords["Course"]["x"] - 25, coords["Course"]["y"] + 82), "N", fill="#b91c1c", font=font_cardinality)

    # 3. Course -> Course_Students (1 : N)
    p1 = (coords["Course"]["x"] + coords["Course"]["w"], coords["Course"]["y"] + 60)
    p2 = (coords["Course_Students"]["x"], coords["Course_Students"]["y"] + 60)
    draw_rel("Course", "Course_Students", p1, p2, "1", "N")

    # 4. Course -> Quiz (1 : N)
    p1 = (coords["Course"]["x"] + 60, coords["Course"]["y"] + coords["Course"]["h"])
    p2 = (coords["Quiz"]["x"] + 100, coords["Quiz"]["y"])
    draw.line([p1, (p1[0], 280), (p2[0], 280), p2], fill="#334155", width=2)
    draw.text((p1[0] + 6, p1[1] + 4), "1", fill="#1e3a8a", font=font_cardinality)
    draw.text((p2[0] + 6, p2[1] - 16), "N", fill="#b91c1c", font=font_cardinality)

    # 5. Course -> VivaAssessment (1 : N)
    p1 = (coords["Course"]["x"] + 180, coords["Course"]["y"] + coords["Course"]["h"])
    p2 = (coords["VivaAssessment"]["x"] + 100, coords["VivaAssessment"]["y"])
    draw.line([p1, (p1[0], 280), (p2[0], 280), p2], fill="#334155", width=2)
    draw.text((p1[0] + 6, p1[1] + 4), "1", fill="#1e3a8a", font=font_cardinality)
    draw.text((p2[0] + 6, p2[1] - 16), "N", fill="#b91c1c", font=font_cardinality)

    # 6. Quiz -> QuizQuestion (1 : N)
    p1 = (coords["Quiz"]["x"], coords["Quiz"]["y"] + 80)
    p2 = (coords["QuizQuestion"]["x"] + coords["QuizQuestion"]["w"], coords["QuizQuestion"]["y"] + 40)
    draw.line([p1, (430, p1[1]), (430, p2[1]), p2], fill="#334155", width=2)
    draw.text((p1[0] - 18, p1[1] - 16), "1", fill="#1e3a8a", font=font_cardinality)
    draw.text((p2[0] + 6, p2[1] - 16), "N", fill="#b91c1c", font=font_cardinality)

    # 7. QuizQuestion -> QuizChoice (1 : N)
    p1 = (coords["QuizQuestion"]["x"] + 60, coords["QuizQuestion"]["y"] + coords["QuizQuestion"]["h"])
    p2 = (coords["QuizChoice"]["x"] + 60, coords["QuizChoice"]["y"])
    draw_rel("QuizQuestion", "QuizChoice", p1, p2, "1", "N")

    # 8. Quiz -> QuizSubmission (1 : N)
    p1 = (coords["Quiz"]["x"] + 120, coords["Quiz"]["y"] + coords["Quiz"]["h"])
    p2 = (coords["QuizSubmission"]["x"] + 120, coords["QuizSubmission"]["y"])
    draw_rel("Quiz", "QuizSubmission", p1, p2, "1", "N")

    # 9. VivaAssessment -> VivaSubmission (1 : N)
    p1 = (coords["VivaAssessment"]["x"] + 120, coords["VivaAssessment"]["y"] + coords["VivaAssessment"]["h"])
    p2 = (coords["VivaSubmission"]["x"] + 120, coords["VivaSubmission"]["y"])
    draw_rel("VivaAssessment", "VivaSubmission", p1, p2, "1", "N")

    # Save image
    img.save(output_path, "PNG", quality=95)
    print(f"ER diagram saved to {output_path}")

if __name__ == "__main__":
    draw_er_diagram()
