from flask import Flask, render_template, request, send_file
from werkzeug.utils import secure_filename
from pathlib import Path
import hashlib
import io
from datetime import datetime


# ==========================================
# 1. FLASK CONFIGURATION
# ==========================================

app = Flask(__name__)

app.config["MAX_CONTENT_LENGTH"] = 15 * 1024 * 1024

ALLOWED_EXTENSIONS = {"pdf", "png", "jpg", "jpeg", "webp"}


# ==========================================
# 2. SUSPICIOUS SAMPLE DATABASE
# ==========================================

SAMPLE_HASHES = {

    # Suspicious Document 1
    "1e017b96e07e89679f21b308b981deddba07a688c4a41f7dc925fa68f8afc50a":
        "Suspicious Demonstration Sample 1",

    # Suspicious Document 2
    "53d80cbd0891e449bba8b12fc15ca970f2549efbf36e76afcd8f2087a65a2d09":
        "Suspicious Demonstration Sample 2"

}


# ==========================================
# 3. FILE VALIDATION
# ==========================================

def allowed_file(filename):

    if "." not in filename:
        return False

    extension = filename.rsplit(".", 1)[1].lower()

    return extension in ALLOWED_EXTENSIONS


# ==========================================
# 4. SHA-256 FINGERPRINT GENERATOR
# ==========================================

def sha256_file(file_storage):

    digest = hashlib.sha256()

    file_storage.stream.seek(0)

    for chunk in iter(
        lambda: file_storage.stream.read(8192),
        b""
    ):

        digest.update(chunk)

    file_storage.stream.seek(0)

    return digest.hexdigest().lower()


# ==========================================
# 5. HOMEPAGE
# ==========================================

@app.route("/", methods=["GET"])
def home():

    return render_template("index.html")


# ==========================================
# 6. FILE ANALYSIS
# ==========================================

@app.route("/analyze", methods=["POST"])
def analyze():

    uploaded = request.files.get("file")

    if not uploaded or not uploaded.filename:

        return render_template(
            "index.html",
            error="Please choose a file first."
        )

    filename = secure_filename(uploaded.filename)

    if not filename:

        return render_template(
            "index.html",
            error="Invalid filename."
        )

    if not allowed_file(filename):

        return render_template(
            "index.html",
            error="Unsupported file type. Upload PDF, PNG, JPG, JPEG, or WEBP."
        )

    # Check file size and empty files
    uploaded.stream.seek(0, 2)

    file_size = uploaded.stream.tell()

    uploaded.stream.seek(0)

    if file_size == 0:

        return render_template(
            "index.html",
            error="The uploaded file is empty."
        )

    # Generate fingerprint
    file_hash = sha256_file(uploaded)

    # Match fingerprint
    matched_label = SAMPLE_HASHES.get(file_hash)

    # DEBUG INFORMATION
    print("\n========== TRUTHLENS DEBUG ==========")
    print("UPLOADED FILE:", filename)
    print("UPLOADED HASH:", file_hash)
    print("MATCHED SAMPLE:", matched_label)
    print("=====================================\n")

    # ======================================
    # 7. RESULT GENERATION
    # ======================================

    if matched_label:

        status = "Known Suspicious Demo Sample"

        badge = "warning"

        score = 18

        explanation = (
            "This file's SHA-256 fingerprint exactly matches "
            + matched_label
            + " registered in the TruthLens demonstration dataset."
        )

        confidence = "High match confidence for this exact sample"

    else:

        status = "No Known Warning in Demo Dataset"

        badge = "clear"

        score = 97

        explanation = (
            "This file did not match any registered suspicious "
            "demonstration samples. This does not prove that "
            "the file is genuine or safe."
        )

        confidence = "Limited — reference matching only"

    # ======================================
    # 8. RESULT DATA
    # ======================================

    result = {

        "filename": filename,

        "file_type": Path(filename).suffix.lower().lstrip(".").upper(),

        "status": status,

        "badge": badge,

        "score": score,

        "explanation": explanation,

        "confidence": confidence,

        "hash": file_hash,

        "timestamp": datetime.now().strftime(
            "%d %b %Y, %I:%M %p"
        )

    }

    return render_template(
        "result.html",
        result=result
    )


# ==========================================
# 9. DOWNLOAD REPORT
# ==========================================

@app.route("/download", methods=["POST"])
def download():

    content = request.form.get(
        "content",
        "TruthLens Matrix Demonstration Result"
    )

    buffer = io.BytesIO(content.encode("utf-8"))

    buffer.seek(0)

    return send_file(
        buffer,
        as_attachment=True,
        download_name="TruthLens_Matrix_Result.txt",
        mimetype="text/plain"
    )


# ==========================================
# 10. ERROR HANDLING
# ==========================================

@app.errorhandler(413)
def too_large(error):

    return render_template(
        "index.html",
        error="File is too large. Maximum upload size is 15 MB."
    ), 413


# ==========================================
# 11. START APPLICATION
# ==========================================

if __name__ == "__main__":

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False
    )