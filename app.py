from flask import Flask, render_template, request, send_file
from summarizer import summarize_text
from quiz_summarizer import generate_questions
from utils import clean_text
from file_reader import read_file
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
import docx
import io

app = Flask(__name__)
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Production settings
app.config['ENV'] = os.getenv('FLASK_ENV', 'development')
app.config['DEBUG'] = os.getenv('DEBUG', 'False') == 'True'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

@app.route("/", methods=["GET", "POST"])
def index():
    summary = []
    questions = []
    text = ""
    error = ""

    if request.method == "POST":
        text = request.form.get("text", "").strip()

        # Handle file upload
        if "file" in request.files:
            file = request.files["file"]
            if file and file.filename != "":
                try:
                    # Secure the filename
                    filename = file.filename
                    if not filename.lower().endswith(('.pdf', '.docx', '.txt')):
                        error = "Only PDF, DOCX, and TXT files are supported."
                    else:
                        path = os.path.join(UPLOAD_FOLDER, filename)
                        file.save(path)
                        text = read_file(path)
                except Exception as e:
                    error = f"Error reading file: {str(e)}"

        # Generate summary and questions only if text is provided
        if text and len(text.strip()) > 50:  # Minimum text length
            try:
                cleaned = clean_text(text)
                raw_summary = summarize_text(cleaned)

                # ✅ FIX: sentence-wise bullet points
                summary = [s.strip() for s in raw_summary.split(".") if len(s.strip()) > 20]

                questions = generate_questions(raw_summary)
            except Exception as e:
                error = f"Error generating summary: {str(e)}"
        elif text and len(text.strip()) <= 50:
            error = "Please provide at least 50 characters of text for summarization."

    return render_template(
        "index.html",
        summary=summary,
        questions=questions,
        original_text=text,
        error=error
    )
def wrap_text(text, max_chars=90):
    words = text.split()
    lines = []
    current_line = ""

    for word in words:
        if len(current_line) + len(word) + 1 <= max_chars:
            current_line += " " + word if current_line else word
        else:
            lines.append(current_line)
            current_line = word

    if current_line:
        lines.append(current_line)

    return lines

@app.route("/export/pdf", methods=["GET", "POST"])
def export_pdf():
    summary = request.form.get("summary") or request.args.get("summary", "")

    buffer = io.BytesIO()
    pdf = canvas.Canvas(buffer, pagesize=A4)
    text = pdf.beginText(40, 800)
    text.setFont("Times-Roman", 12)

    for paragraph in summary.split("\n"):
        wrapped_lines = wrap_text(paragraph, max_chars=90)
        for line in wrapped_lines:
            text.textLine(line)
        text.textLine("")  # space between bullet points

    pdf.drawText(text)
    pdf.showPage()
    pdf.save()
    buffer.seek(0)

    return send_file(
        buffer,
        as_attachment=True,
        download_name="AI_Summary.pdf",
        mimetype="application/pdf"
    )


@app.route("/export/docx", methods=["GET", "POST"])
def export_docx():
    summary = request.form.get("summary") or request.args.get("summary", "")

    buffer = io.BytesIO()
    doc = docx.Document()
    doc.add_heading("AI Generated Summary", level=1)

    for paragraph in summary.split("\n"):
        doc.add_paragraph(paragraph)

    doc.save(buffer)
    buffer.seek(0)

    return send_file(
        buffer,
        as_attachment=True,
        download_name="AI_Summary.docx",
        mimetype="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
    )


if __name__ == "__main__":
    # Use environment variables for port and host
    port = int(os.getenv('PORT', 5000))
    debug = os.getenv('FLASK_ENV', 'development') == 'development'
    app.run(host='0.0.0.0', port=port, debug=debug)
