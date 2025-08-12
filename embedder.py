from sentence_transformers import SentenceTransformer

model = SentenceTransformer('all-distilroberta-v1')

def get_embeddings(texts):
    return model.encode(texts, convert_to_tensor=True)
