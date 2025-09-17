import pandas as pd
import pickle

pt = pickle.load(open('pt.pkl', 'rb'))
books = pickle.load(open('books.pkl', 'rb'))
similarity_scores = pickle.load(open('similarity_scores.pkl', 'rb'))

def recommend(book_name, num_recommendations=5):
    if book_name not in pt.index:
        return []
    idx = pt.index.get_loc(book_name)
    sim = list(enumerate(similarity_scores[idx]))
    sim = sorted(sim, key=lambda x: x[1], reverse=True)[1:num_recommendations+1]
    results = []
    for i, score in sim:
        title = pt.index[i]
        author = books[books['Book-Title'] == title]['Book-Author'].values[0]
        img_url = books[books['Book-Title'] == title]['Image-URL-M'].values[0]
        results.append({'title': title, 'author': author, 'image': img_url})
    return results
