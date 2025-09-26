import streamlit as st
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud
from framework_assignment import load_and_clean_data, get_papers_per_year,get_top_journals,get_top_sources,get_common_title_words

df = load_and_clean_data()

st.title("COVID-19 Research Paper Analysis")
st.write("This application analyzes a dataset of COVID-19 research papers.")

st.dataframe(df.head())

# Publications over time
papers_per_year = get_papers_per_year(df)
if papers_per_year is not None:
    st.subheader("Publications Over Time")
    st.line_chart(papers_per_year)

# Top Journals
top_journals = get_top_journals(df)
if top_journals is not None:
    st.subheader("Top Journals Publishing")
    st.bar_chart(top_journals)

# Top words in titles
common_words = get_common_title_words(df)
if common_words:
    words, counts = zip(*common_words)
    fig, ax = plt.subplots(figsize=(10, 6))
    sns.barplot(x=list(counts), y=list(words), palette="coolwarm", ax=ax)
    ax.set_title("Most Frequent Words in Titles")
    st.pyplot(fig)

    # Word cloud
    all_titles = ' '.join(df['title'].dropna().astype(str))
    wordcloud = WordCloud(width=800, height=400, background_color='white').generate(all_titles)
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.imshow(wordcloud, interpolation='bilinear')
    ax.axis("off")
    st.subheader("Word Cloud of Paper Titles")
    st.pyplot(fig)

# Top sources
top_sources = get_top_sources(df)
if top_sources is not None:
    st.subheader("Top Sources of Papers")
    fig, ax = plt.subplots(figsize=(10, 6))
    sns.barplot(x=top_sources.values, y=top_sources.index, palette="cubehelix", ax=ax)
    st.pyplot(fig)
