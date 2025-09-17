import streamlit as st
import pickle
st.markdown("""
    <style>
    .navbar-custom {
        background-color: #4B0082;
        padding: 32px 0 24px 0;
        border-radius: 0 0 18px 18px;
        margin-bottom: 28px;
        text-align: center;
        box-shadow: 0 2px 12px rgba(0,0,0,0.07);
    }
    .navbar-custom .navbar-title {
        color: #fff;
        font-size: 2.5em;
        letter-spacing: 1px;
        font-weight: bold;
        font-family: 'Segoe UI', sans-serif;
    }
    </style>
    <div class="navbar-custom">
        <span class="navbar-title">Book Recommendation Web Platform</span>
    </div>
""", unsafe_allow_html=True)

from recommend_model import recommend, pt

popular_df = pickle.load(open('popular.pkl', 'rb'))

# --- Top Navigation using Tabs ---
tab1, tab2 = st.tabs(["📖 Book Recommendation", "🔥 Top 50 Books"])

with tab1:
    st.title("📚 Book Recommendation System")
    book_list = pt.index.tolist()
    book = st.selectbox("Select a book to get recommendations:", book_list)
    if st.button('Recommend'):
        recs = recommend(book)
        if recs:
            st.subheader("Recommended Books:")
            for r in recs:
                st.markdown(f"**{r['title']}**  \nAuthor: {r['author']}")
                st.image(r['image'] if r['image'].startswith('http') else "", width=120)
                st.write("---")
        else:
            st.error("Book not found or no recommendations available!")

with tab2:
    st.title("🔥 Top 50 Most Popular Books")
    top_books = popular_df.head(50)
    for i in range(0, len(top_books), 4):
        cols = st.columns(4)
        for j in range(4):
            if i + j < len(top_books):
                row = top_books.iloc[i + j]
                with cols[j]:
                    st.image(row['Image-URL-M'] if isinstance(row['Image-URL-M'], str) and row['Image-URL-M'].startswith('http') else "", width=120)
                    st.markdown(f"**{row['Book-Title']}**")
                    st.markdown(f"Author: {row['Book-Author']}")
                    st.write(f"⭐ {row['avg_rating']:.2f} | Ratings: {row['ratings']}")



