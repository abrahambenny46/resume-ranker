from flask import Flask, render_template, request, redirect
from app.utils.parser import extract_text
from app.model.embedder import get_embeddings
from app.model.ranker import rank_resumes
from app.model.explainer import explain_matches
import os

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'app/static/uploads/'

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        job_desc_file = request.files['job_description']
        resumes = request.files.getlist('resumes')

        jd_text = extract_text(job_desc_file)
        resume_texts = [(r.filename, extract_text(r)) for r in resumes]

        scores = rank_resumes(jd_text, resume_texts)
        explanations = {name: explain_matches(jd_text, text) for name, text in resume_texts}
        ranked = sorted(scores.items(), key=lambda x: x[1], reverse=True)

        return render_template("results.html", ranked=ranked, explanations=explanations)
    return render_template("index.html")
