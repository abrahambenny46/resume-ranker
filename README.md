# 📄 Resume Ranker

An AI-powered system that **ranks resumes** based on their match with a given job description.  
Built with **Flask** for the UI and **BERT-based embeddings** for semantic similarity scoring.  
Optimized for CPU — no GPU required.

---

# 🚀 Features
- **Upload a job description** and multiple resumes.
- **Automatic ranking** of resumes using semantic similarity.
- **Simple and interactive web interface** using Flask.

---

## 🛠️ Tech Stack
- **Backend:** Flask, Python
- **NLP Model:** DistilBERT / Sentence-BERT (CPU optimized)
- **Similarity Metric:** Cosine Similarity
- **Frontend:** HTML,CSS

---

🧠 How It Works

Load Job Description → Text is embedded using DistilBERT.

Load Resumes → Each resume is converted into embeddings.

Similarity Scoring → Cosine similarity between job & resume embeddings.

Ranking → Resumes are sorted from best match to worst match.

Display Results → UI shows ranked candidates and highlights matched keywords.

🤝 Contributing

Pull requests are welcome. For major changes, please open an issue first to discuss what you would like to change.