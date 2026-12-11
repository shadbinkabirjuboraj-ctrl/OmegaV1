from sentence_transformers import SentenceTransformer, util

model = SentenceTransformer('all-MiniLM-l6-v2')

sentences = [
    "I love cats",
    "Kittens are great",
    "The stock market fell",
    "Dogs are friendly",
    "Python is a programming language"
]

vectors = model.encode(sentences)
similarity = util.cos_sim(vectors,vectors)
print(vectors.shape)
print(similarity)