"""
Generate a professional hackathon presentation for CricketAI.
Run: python generate_ppt.py
Output: CricketAI_Hackathon_Presentation.pptx
"""
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

# ──── Color Palette ────
BG_DARK = RGBColor(0x0A, 0x0E, 0x1A)
BG_CARD = RGBColor(0x14, 0x1E, 0x30)
GOLD = RGBColor(0xF5, 0x9E, 0x0B)
GREEN = RGBColor(0x22, 0xC5, 0x5E)
RED = RGBColor(0xEF, 0x44, 0x44)
BLUE = RGBColor(0x3B, 0x82, 0xF6)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
LIGHT_GRAY = RGBColor(0x94, 0xA3, 0xB8)
SOFT_WHITE = RGBColor(0xE2, 0xE8, 0xF0)
ORANGE = RGBColor(0xF9, 0x73, 0x16)

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
W = prs.slide_width
H = prs.slide_height


def set_slide_bg(slide, color=BG_DARK):
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_shape_bg(slide, left, top, width, height, color=BG_CARD, radius=None):
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.fill.background()
    if radius:
        shape.adjustments[0] = radius
    return shape


def add_text_box(slide, left, top, width, height, text, font_size=18,
                 color=WHITE, bold=False, alignment=PP_ALIGN.LEFT, font_name="Calibri"):
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(font_size)
    p.font.color.rgb = color
    p.font.bold = bold
    p.font.name = font_name
    p.alignment = alignment
    return txBox


def add_bullet_list(slide, left, top, width, height, items, font_size=16,
                    color=SOFT_WHITE, bullet_color=GOLD):
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame
    tf.word_wrap = True
    for i, item in enumerate(items):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        p.text = item
        p.font.size = Pt(font_size)
        p.font.color.rgb = color
        p.font.name = "Calibri"
        p.space_after = Pt(8)
        p.level = 0
    return txBox


def add_accent_line(slide, left, top, width):
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, width, Pt(4))
    shape.fill.solid()
    shape.fill.fore_color.rgb = GOLD
    shape.line.fill.background()
    return shape


# ════════════════════════════════════════════
# SLIDE 1: Title Slide
# ════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank
set_slide_bg(slide)

# Decorative accent bar at top
add_shape_bg(slide, Inches(0), Inches(0), W, Pt(6), GOLD)

# Cricket emoji + title
add_text_box(slide, Inches(1.5), Inches(1.8), Inches(10), Inches(1),
             "CRICKETAI", 56, GOLD, True, PP_ALIGN.CENTER)

add_text_box(slide, Inches(1.5), Inches(2.8), Inches(10), Inches(1),
             "AI-Powered Batsman Stance Analyzer", 32, SOFT_WHITE, False, PP_ALIGN.CENTER)

add_accent_line(slide, Inches(5), Inches(3.7), Inches(3.333))

add_text_box(slide, Inches(1.5), Inches(4.2), Inches(10), Inches(0.8),
             "Analyzing Cricket Technique Using Computer Vision & Machine Learning",
             20, LIGHT_GRAY, False, PP_ALIGN.CENTER)

# Team badge at bottom
add_shape_bg(slide, Inches(4.5), Inches(5.5), Inches(4.333), Inches(0.8), BG_CARD, 0.15)
add_text_box(slide, Inches(4.5), Inches(5.55), Inches(4.333), Inches(0.7),
             "Hackathon 2026  |  Team CricketAI", 16, GOLD, True, PP_ALIGN.CENTER)


# ════════════════════════════════════════════
# SLIDE 2: Problem Statement
# ════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide)

add_text_box(slide, Inches(0.8), Inches(0.5), Inches(8), Inches(0.8),
             "THE PROBLEM", 14, GOLD, True)
add_text_box(slide, Inches(0.8), Inches(1.0), Inches(11), Inches(0.8),
             "Why Cricket Coaching Needs AI", 36, WHITE, True)
add_accent_line(slide, Inches(0.8), Inches(1.8), Inches(2))

# Problem cards
problems = [
    ("Manual Analysis is Slow", "Coaches review hours of footage to spot one technique flaw"),
    ("Inconsistent Feedback", "Different coaches give contradictory advice on the same shot"),
    ("Inaccessible to Amateurs", "Only elite players get biomechanical analysis from experts"),
    ("No Real-Time Detection", "Mistakes are identified weeks after they become muscle memory"),
]

for i, (title, desc) in enumerate(problems):
    x = Inches(0.8 + (i % 2) * 6)
    y = Inches(2.3 + (i // 2) * 2.2)
    add_shape_bg(slide, x, y, Inches(5.5), Inches(1.8), BG_CARD, 0.08)
    # Number
    add_text_box(slide, x + Inches(0.3), y + Inches(0.2), Inches(0.5), Inches(0.5),
                 f"0{i+1}", 28, GOLD, True)
    add_text_box(slide, x + Inches(1), y + Inches(0.25), Inches(4), Inches(0.5),
                 title, 18, WHITE, True)
    add_text_box(slide, x + Inches(1), y + Inches(0.8), Inches(4.2), Inches(0.8),
                 desc, 14, LIGHT_GRAY)


# ════════════════════════════════════════════
# SLIDE 3: Our Solution
# ════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide)

add_text_box(slide, Inches(0.8), Inches(0.5), Inches(8), Inches(0.8),
             "OUR SOLUTION", 14, GOLD, True)
add_text_box(slide, Inches(0.8), Inches(1.0), Inches(11), Inches(0.8),
             "CricketAI Stance Analyzer", 36, WHITE, True)
add_accent_line(slide, Inches(0.8), Inches(1.8), Inches(2))

add_text_box(slide, Inches(0.8), Inches(2.2), Inches(11), Inches(0.8),
             "An AI system that analyzes a batsman's stance from a single image,\n"
             "detecting technique flaws using pose estimation and machine learning.",
             18, LIGHT_GRAY)

features = [
    ("Upload Image", "Simple drag-and-drop\ninterface for any\ncricket photo"),
    ("Pose Detection", "33 body landmarks\ndetected by\nMediaPipe AI"),
    ("Feature Extraction", "9 biomechanical\nmetrics calculated\nautomatically"),
    ("AI Classification", "Random Forest model\nclassifies into\n4 technique types"),
]

for i, (title, desc) in enumerate(features):
    x = Inches(0.8 + i * 3.1)
    y = Inches(3.5)
    add_shape_bg(slide, x, y, Inches(2.8), Inches(3), BG_CARD, 0.08)
    # Step number circle
    circ = slide.shapes.add_shape(MSO_SHAPE.OVAL, x + Inches(1), y + Inches(0.3), Inches(0.7), Inches(0.7))
    circ.fill.solid()
    circ.fill.fore_color.rgb = GOLD
    circ.line.fill.background()
    add_text_box(slide, x + Inches(1), y + Inches(0.35), Inches(0.7), Inches(0.6),
                 str(i+1), 22, BG_DARK, True, PP_ALIGN.CENTER)
    add_text_box(slide, x + Inches(0.2), y + Inches(1.2), Inches(2.4), Inches(0.5),
                 title, 17, WHITE, True, PP_ALIGN.CENTER)
    add_text_box(slide, x + Inches(0.2), y + Inches(1.7), Inches(2.4), Inches(1.2),
                 desc, 13, LIGHT_GRAY, False, PP_ALIGN.CENTER)


# ════════════════════════════════════════════
# SLIDE 4: Tech Architecture
# ════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide)

add_text_box(slide, Inches(0.8), Inches(0.5), Inches(8), Inches(0.8),
             "ARCHITECTURE", 14, GOLD, True)
add_text_box(slide, Inches(0.8), Inches(1.0), Inches(11), Inches(0.8),
             "Technology Stack & Pipeline", 36, WHITE, True)
add_accent_line(slide, Inches(0.8), Inches(1.8), Inches(2))

# Tech stack boxes
stack = [
    ("Frontend", "HTML5 / CSS3 / JavaScript\nDrag-and-Drop Upload\nAnimated Results UI", BLUE),
    ("Backend API", "Python Flask\nREST API Endpoint\nImage Processing", GREEN),
    ("Pose Estimation", "Google MediaPipe\nPoseLandmarker (Heavy)\n33 Body Landmarks", ORANGE),
    ("ML Model", "scikit-learn\nRandom Forest Classifier\n9 Features / 4 Classes", RED),
]

for i, (title, desc, color) in enumerate(stack):
    x = Inches(0.8 + i * 3.1)
    y = Inches(2.3)

    # Color bar on top
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, y, Inches(2.8), Pt(5))
    bar.fill.solid()
    bar.fill.fore_color.rgb = color
    bar.line.fill.background()

    add_shape_bg(slide, x, y + Pt(5), Inches(2.8), Inches(2), BG_CARD, 0.02)
    add_text_box(slide, x + Inches(0.2), y + Inches(0.25), Inches(2.4), Inches(0.5),
                 title, 19, color, True, PP_ALIGN.CENTER)
    add_text_box(slide, x + Inches(0.2), y + Inches(0.8), Inches(2.4), Inches(1.2),
                 desc, 14, LIGHT_GRAY, False, PP_ALIGN.CENTER)

# Arrow flow
for i in range(3):
    x = Inches(3.45 + i * 3.1)
    y = Inches(3.2)
    add_text_box(slide, x, y, Inches(0.5), Inches(0.5), "-->", 20, GOLD, True, PP_ALIGN.CENTER)

# Data flow section
add_shape_bg(slide, Inches(0.8), Inches(5.0), Inches(11.733), Inches(1.8), BG_CARD, 0.05)
add_text_box(slide, Inches(1.2), Inches(5.15), Inches(3), Inches(0.5),
             "DATA PIPELINE", 14, GOLD, True)

pipeline_text = (
    "436 Training Images  -->  MediaPipe Pose Detection  -->  9 Features Extracted (217 samples)  "
    "-->  StandardScaler  -->  Random Forest (300 trees)  -->  model.pkl + scaler.pkl"
)
add_text_box(slide, Inches(1.2), Inches(5.6), Inches(11), Inches(0.6),
             pipeline_text, 14, SOFT_WHITE)

tools_text = "Tools: Python 3.11 | Flask | MediaPipe Tasks API | scikit-learn | OpenCV | Gunicorn"
add_text_box(slide, Inches(1.2), Inches(6.1), Inches(11), Inches(0.5),
             tools_text, 13, LIGHT_GRAY)


# ════════════════════════════════════════════
# SLIDE 5: What We Detect (4 Classes)
# ════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide)

add_text_box(slide, Inches(0.8), Inches(0.5), Inches(8), Inches(0.8),
             "DETECTION CLASSES", 14, GOLD, True)
add_text_box(slide, Inches(0.8), Inches(1.0), Inches(11), Inches(0.8),
             "What Our AI Detects", 36, WHITE, True)
add_accent_line(slide, Inches(0.8), Inches(1.8), Inches(2))

classes = [
    ("Good Technique", "Correct stance with proper\nhead position, balanced feet,\nand controlled body alignment",
     GREEN, "52 training images"),
    ("Poor Footwork", "Feet too close together,\nimproper stride length,\nflat-footed positioning",
     RED, "55 training images"),
    ("Head Falling Over", "Head tilting or falling\nduring shot execution,\neyes not level with ball",
     ORANGE, "51 training images"),
    ("Away From Body", "Reaching too far from\nbody line, arms extended,\nnot getting into line",
     BLUE, "59 training images"),
]

for i, (title, desc, color, imgs) in enumerate(classes):
    x = Inches(0.8 + i * 3.1)
    y = Inches(2.3)

    add_shape_bg(slide, x, y, Inches(2.8), Inches(4.2), BG_CARD, 0.08)

    # Colored circle
    circ = slide.shapes.add_shape(MSO_SHAPE.OVAL, x + Inches(0.9), y + Inches(0.35), Inches(1), Inches(1))
    circ.fill.solid()
    circ.fill.fore_color.rgb = color
    circ.line.fill.background()

    icon_map = {GREEN: "OK", RED: "!!",  ORANGE: "??", BLUE: ">>"}
    add_text_box(slide, x + Inches(0.9), y + Inches(0.5), Inches(1), Inches(0.8),
                 icon_map.get(color, "?"), 24, WHITE, True, PP_ALIGN.CENTER)

    add_text_box(slide, x + Inches(0.2), y + Inches(1.5), Inches(2.4), Inches(0.5),
                 title, 17, color, True, PP_ALIGN.CENTER)
    add_text_box(slide, x + Inches(0.2), y + Inches(2.0), Inches(2.4), Inches(1.2),
                 desc, 13, LIGHT_GRAY, False, PP_ALIGN.CENTER)

    # Image count badge
    add_shape_bg(slide, x + Inches(0.5), y + Inches(3.5), Inches(1.8), Inches(0.4), RGBColor(0x1E, 0x29, 0x3B), 0.3)
    add_text_box(slide, x + Inches(0.5), y + Inches(3.5), Inches(1.8), Inches(0.4),
                 imgs, 11, LIGHT_GRAY, False, PP_ALIGN.CENTER)


# ════════════════════════════════════════════
# SLIDE 6: 9 Biomechanical Features
# ════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide)

add_text_box(slide, Inches(0.8), Inches(0.5), Inches(8), Inches(0.8),
             "FEATURE ENGINEERING", 14, GOLD, True)
add_text_box(slide, Inches(0.8), Inches(1.0), Inches(11), Inches(0.8),
             "9 Biomechanical Features", 36, WHITE, True)
add_accent_line(slide, Inches(0.8), Inches(1.8), Inches(2))

features_detail = [
    ("Head Angle", "Angle between shoulders\nand nose alignment"),
    ("Foot Distance", "Normalized spread\nbetween ankles"),
    ("L Knee Angle", "Left hip-knee-ankle\nbend angle"),
    ("R Knee Angle", "Right hip-knee-ankle\nbend angle"),
    ("Body Tilt", "Vertical torso\nalignment ratio"),
    ("L Elbow Angle", "Left arm bend\nduring shot"),
    ("R Elbow Angle", "Right arm bend\nduring shot"),
    ("Hip Alignment", "Horizontal hip\nrotation ratio"),
    ("Weight Dist.", "Vertical ankle offset\n(balance indicator)"),
]

for i, (name, desc) in enumerate(features_detail):
    col = i % 3
    row = i // 3
    x = Inches(0.8 + col * 4.1)
    y = Inches(2.3 + row * 1.6)

    add_shape_bg(slide, x, y, Inches(3.8), Inches(1.3), BG_CARD, 0.08)

    # Number
    num_bg = slide.shapes.add_shape(MSO_SHAPE.OVAL, x + Inches(0.15), y + Inches(0.3), Inches(0.6), Inches(0.6))
    num_bg.fill.solid()
    num_bg.fill.fore_color.rgb = GOLD
    num_bg.line.fill.background()
    add_text_box(slide, x + Inches(0.15), y + Inches(0.33), Inches(0.6), Inches(0.55),
                 str(i + 1), 18, BG_DARK, True, PP_ALIGN.CENTER)

    add_text_box(slide, x + Inches(0.9), y + Inches(0.15), Inches(2.7), Inches(0.4),
                 name, 16, WHITE, True)
    add_text_box(slide, x + Inches(0.9), y + Inches(0.55), Inches(2.7), Inches(0.7),
                 desc, 12, LIGHT_GRAY)

# Note at bottom
add_text_box(slide, Inches(0.8), Inches(7.0), Inches(11), Inches(0.4),
             "All distance features are normalized by shoulder width for scale-invariance across different image sizes",
             13, LIGHT_GRAY, False, PP_ALIGN.CENTER)


# ════════════════════════════════════════════
# SLIDE 7: Dual Analysis System
# ════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide)

add_text_box(slide, Inches(0.8), Inches(0.5), Inches(8), Inches(0.8),
             "ANALYSIS ENGINE", 14, GOLD, True)
add_text_box(slide, Inches(0.8), Inches(1.0), Inches(11), Inches(0.8),
             "Dual Analysis: ML + Rule-Based", 36, WHITE, True)
add_accent_line(slide, Inches(0.8), Inches(1.8), Inches(2))

# ML Side
add_shape_bg(slide, Inches(0.8), Inches(2.3), Inches(5.5), Inches(4.5), BG_CARD, 0.08)
bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(2.3), Inches(5.5), Pt(5))
bar.fill.solid()
bar.fill.fore_color.rgb = GREEN
bar.line.fill.background()

add_text_box(slide, Inches(1.2), Inches(2.55), Inches(4.5), Inches(0.5),
             "ML MODEL PREDICTION", 16, GREEN, True)

ml_items = [
    "Random Forest with 300 estimators",
    "Trained on 217 real extracted samples",
    "4-class classification with probabilities",
    "StandardScaler normalized features",
    "Cross-validated for robustness",
    "Outputs: class label + confidence %",
    "Shows probability for ALL classes",
]
add_bullet_list(slide, Inches(1.2), Inches(3.2), Inches(4.8), Inches(3.5), ml_items, 14, SOFT_WHITE)

# Rule Side
add_shape_bg(slide, Inches(7), Inches(2.3), Inches(5.5), Inches(4.5), BG_CARD, 0.08)
bar2 = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(7), Inches(2.3), Inches(5.5), Pt(5))
bar2.fill.solid()
bar2.fill.fore_color.rgb = ORANGE
bar2.line.fill.background()

add_text_box(slide, Inches(7.4), Inches(2.55), Inches(4.5), Inches(0.5),
             "RULE-BASED ANALYSIS", 16, ORANGE, True)

rule_items = [
    "Biomechanical threshold checks",
    "Head misalignment detection",
    "Footwork spread analysis",
    "Knee lock / excessive bend",
    "Body lean measurement",
    "Weight distribution check",
    "Interpretable issue descriptions",
]
add_bullet_list(slide, Inches(7.4), Inches(3.2), Inches(4.8), Inches(3.5), rule_items, 14, SOFT_WHITE)


# ════════════════════════════════════════════
# SLIDE 8: Live Demo / Results
# ════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide)

add_text_box(slide, Inches(0.8), Inches(0.5), Inches(8), Inches(0.8),
             "LIVE RESULTS", 14, GOLD, True)
add_text_box(slide, Inches(0.8), Inches(1.0), Inches(11), Inches(0.8),
             "API Test Output - Real Prediction", 36, WHITE, True)
add_accent_line(slide, Inches(0.8), Inches(1.8), Inches(2))

# Results card
add_shape_bg(slide, Inches(0.8), Inches(2.3), Inches(6), Inches(4.8), BG_CARD, 0.06)

add_text_box(slide, Inches(1.2), Inches(2.5), Inches(3), Inches(0.5),
             "Prediction: Good Technique", 20, GREEN, True)

# Confidence badge
add_shape_bg(slide, Inches(4.5), Inches(2.5), Inches(1.5), Inches(0.45), RGBColor(0x14, 0x53, 0x2D), 0.3)
add_text_box(slide, Inches(4.5), Inches(2.5), Inches(1.5), Inches(0.45),
             "46.7%", 16, GREEN, True, PP_ALIGN.CENTER)

# Probability bars (text representation)
probs = [
    ("correct", "46.7%", 0.467, GREEN),
    ("away_from_body", "24.2%", 0.242, BLUE),
    ("head_falling", "17.6%", 0.176, ORANGE),
    ("poor_footwork", "11.4%", 0.114, RED),
]

for i, (label, pct, val, color) in enumerate(probs):
    y_pos = Inches(3.2 + i * 0.55)
    add_text_box(slide, Inches(1.2), y_pos, Inches(1.5), Inches(0.4),
                 label.replace("_", " "), 12, LIGHT_GRAY)

    # Bar background
    bar_bg = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(2.8), y_pos + Pt(5), Inches(3), Inches(0.25))
    bar_bg.fill.solid()
    bar_bg.fill.fore_color.rgb = RGBColor(0x1E, 0x29, 0x3B)
    bar_bg.line.fill.background()

    # Bar fill
    bar_fill = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(2.8), y_pos + Pt(5), Inches(3 * val), Inches(0.25))
    bar_fill.fill.solid()
    bar_fill.fill.fore_color.rgb = color
    bar_fill.line.fill.background()

    add_text_box(slide, Inches(5.9), y_pos, Inches(0.6), Inches(0.4), pct, 12, WHITE, True)

# Rule analysis result
add_text_box(slide, Inches(1.2), Inches(5.5), Inches(5), Inches(0.3),
             "Rule Analysis:", 14, GOLD, True)
add_text_box(slide, Inches(1.2), Inches(5.9), Inches(5), Inches(0.5),
             "[MEDIUM] Locked Knees: Avg knee angle 172.4 deg", 13, ORANGE)
add_text_box(slide, Inches(1.2), Inches(6.3), Inches(5), Inches(0.5),
             "Annotated pose image returned (64KB)", 13, LIGHT_GRAY)

# Feature values card
add_shape_bg(slide, Inches(7.2), Inches(2.3), Inches(5.3), Inches(4.8), BG_CARD, 0.06)
add_text_box(slide, Inches(7.6), Inches(2.5), Inches(4), Inches(0.5),
             "Extracted Features", 18, GOLD, True)

feat_data = [
    ("Head Angle", "61.19 deg"),
    ("Foot Distance", "1.73"),
    ("Left Knee Angle", "174.01 deg"),
    ("Right Knee Angle", "170.84 deg"),
    ("Body Tilt", "2.13"),
    ("Left Elbow Angle", "148.63 deg"),
    ("Right Elbow Angle", "179.79 deg"),
    ("Hip Alignment", "0.56"),
    ("Weight Distribution", "0.30"),
]

for i, (name, val) in enumerate(feat_data):
    y_pos = Inches(3.1 + i * 0.42)
    add_text_box(slide, Inches(7.6), y_pos, Inches(2.5), Inches(0.35),
                 name, 12, LIGHT_GRAY)
    add_text_box(slide, Inches(10.5), y_pos, Inches(1.5), Inches(0.35),
                 val, 12, WHITE, True, PP_ALIGN.RIGHT)


# ════════════════════════════════════════════
# SLIDE 9: UI Showcase
# ════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide)

add_text_box(slide, Inches(0.8), Inches(0.5), Inches(8), Inches(0.8),
             "USER INTERFACE", 14, GOLD, True)
add_text_box(slide, Inches(0.8), Inches(1.0), Inches(11), Inches(0.8),
             "Premium Dark-Theme Dashboard", 36, WHITE, True)
add_accent_line(slide, Inches(0.8), Inches(1.8), Inches(2))

# UI feature cards
ui_features = [
    ("Drag & Drop Upload", "Simple image upload with\npreview and remove option"),
    ("Real-Time Analysis", "Click 'Analyze' for instant\nAI-powered stance feedback"),
    ("Probability Dashboard", "Visual bars showing\nconfidence for each class"),
    ("Pose Overlay", "Side-by-side original vs\nskeleton annotated view"),
    ("Coaching Tips", "Actionable improvement\nadvice for each weakness"),
    ("Responsive Design", "Works on desktop, tablet\nand mobile screens"),
]

for i, (title, desc) in enumerate(ui_features):
    col = i % 3
    row = i // 3
    x = Inches(0.8 + col * 4.1)
    y = Inches(2.3 + row * 2.3)

    add_shape_bg(slide, x, y, Inches(3.8), Inches(1.9), BG_CARD, 0.08)
    add_text_box(slide, x + Inches(0.3), y + Inches(0.25), Inches(3.2), Inches(0.4),
                 title, 17, WHITE, True)
    add_text_box(slide, x + Inches(0.3), y + Inches(0.75), Inches(3.2), Inches(1),
                 desc, 13, LIGHT_GRAY)

add_text_box(slide, Inches(0.8), Inches(7.0), Inches(11), Inches(0.4),
             "LIVE DEMO: http://localhost:5000  |  Glassmorphism  |  Micro-Animations  |  Inter Font",
             13, LIGHT_GRAY, False, PP_ALIGN.CENTER)


# ════════════════════════════════════════════
# SLIDE 10: Future Scope
# ════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide)

add_text_box(slide, Inches(0.8), Inches(0.5), Inches(8), Inches(0.8),
             "FUTURE SCOPE", 14, GOLD, True)
add_text_box(slide, Inches(0.8), Inches(1.0), Inches(11), Inches(0.8),
             "Roadmap & Scalability", 36, WHITE, True)
add_accent_line(slide, Inches(0.8), Inches(1.8), Inches(2))

roadmap = [
    ("Phase 1 - Now", [
        "Image-based stance classification",
        "4 technique classes with coaching tips",
        "Rule-based + ML dual analysis",
    ], GREEN),
    ("Phase 2 - Next", [
        "Video analysis (frame-by-frame)",
        "Real-time webcam analysis",
        "Expanded to 8+ technique categories",
    ], BLUE),
    ("Phase 3 - Vision", [
        "Deep learning (CNN/Transformer)",
        "Mobile app (React Native)",
        "Coach dashboard with player profiles",
    ], ORANGE),
    ("Phase 4 - Scale", [
        "Multi-sport support (tennis, golf)",
        "AR overlay during practice",
        "API for third-party integration",
    ], GOLD),
]

for i, (phase, items, color) in enumerate(roadmap):
    x = Inches(0.8 + i * 3.1)
    y = Inches(2.3)

    add_shape_bg(slide, x, y, Inches(2.8), Inches(4.5), BG_CARD, 0.08)

    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, y, Inches(2.8), Pt(5))
    bar.fill.solid()
    bar.fill.fore_color.rgb = color
    bar.line.fill.background()

    add_text_box(slide, x + Inches(0.2), y + Inches(0.3), Inches(2.4), Inches(0.5),
                 phase, 16, color, True, PP_ALIGN.CENTER)

    for j, item in enumerate(items):
        add_text_box(slide, x + Inches(0.25), y + Inches(1.0 + j * 0.9), Inches(2.3), Inches(0.8),
                     item, 13, SOFT_WHITE)


# ════════════════════════════════════════════
# SLIDE 11: Thank You
# ════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide)

add_shape_bg(slide, Inches(0), Inches(0), W, Pt(6), GOLD)

add_text_box(slide, Inches(1.5), Inches(2.0), Inches(10), Inches(1),
             "Thank You!", 56, GOLD, True, PP_ALIGN.CENTER)

add_text_box(slide, Inches(1.5), Inches(3.2), Inches(10), Inches(0.8),
             "CricketAI - Perfecting Cricket Technique with AI", 24, SOFT_WHITE, False, PP_ALIGN.CENTER)

add_accent_line(slide, Inches(5), Inches(4.0), Inches(3.333))

add_text_box(slide, Inches(1.5), Inches(4.5), Inches(10), Inches(0.6),
             "Questions?  |  Live Demo Available", 20, LIGHT_GRAY, False, PP_ALIGN.CENTER)

# Tech badges
techs = ["Python", "Flask", "MediaPipe", "scikit-learn", "OpenCV"]
for i, tech in enumerate(techs):
    x = Inches(3 + i * 1.5)
    add_shape_bg(slide, x, Inches(5.5), Inches(1.3), Inches(0.5), BG_CARD, 0.3)
    add_text_box(slide, x, Inches(5.5), Inches(1.3), Inches(0.5),
                 tech, 12, GOLD, True, PP_ALIGN.CENTER)

add_shape_bg(slide, Inches(0), Inches(7.3), W, Pt(6), GOLD)


# ════════════════════════════════════════════
# SAVE
# ════════════════════════════════════════════
output_path = r"d:\new\CricketAI_Hackathon_Presentation.pptx"
prs.save(output_path)
print(f"Presentation saved to: {output_path}")
print(f"Total slides: {len(prs.slides)}")
