from app.model.embedder import get_embeddings
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

def rank_resumes(jd_text, resume_texts):
    texts = [jd_text] + [r[1] for r in resume_texts]
    embeddings = get_embeddings(texts)
    jd_vector = embeddings[0]
    resume_vectors = embeddings[1:]

    scores = {resume_texts[i][0]: float(cosine_similarity(
        [jd_vector], [resume_vectors[i]])[0][0]) for i in range(len(resume_texts))}
    return scores
