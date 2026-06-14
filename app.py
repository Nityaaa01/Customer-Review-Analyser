import streamlit as st
import pandas as pd
from textblob import TextBlob
import plotly.express as px
import plotly.express as px

st.set_page_config(
    page_title="Customer Feedback Analyzer",
    layout="wide"
)

st.markdown("""
<h1 style="
text-align:center;
font-size:4rem;
font-weight:900;
background: linear-gradient(
90deg,
#38bdf8,
#818cf8,
#a855f7,
#ec4899);
-webkit-background-clip:text;
-webkit-text-fill-color:transparent;
">
InSyte
</h1>
""", unsafe_allow_html=True)

st.write(
    "Analyze customer reviews and discover actionable business insights."
)

st.subheader("Paste Reviews")

review_text = st.text_area(
    "Enter customer reviews (one review per line)"
)

uploaded_file = st.file_uploader(
    "Upload CSV File",
    type=["csv"]
)

analyze = st.button("Analyze Feedback")

def get_sentiment(text):
    score = TextBlob(str(text)).sentiment.polarity

    if score > 0:
        return "Positive"
    else:
        return "Negative"

df = None

if review_text:
    reviews = review_text.split("\n")
    df = pd.DataFrame({"review": reviews})   
if uploaded_file:
    df = pd.read_csv(uploaded_file)
if df is not None:

    df["Sentiment"] = df["review"].apply(get_sentiment)

    total_reviews = len(df)

    positive = len(
        df[df["Sentiment"] == "Positive"]
    )

    negative = len(
        df[df["Sentiment"] == "Negative"]
    )
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("📝 Reviews", total_reviews)
    col2.metric("😊 Positive", positive)
    col3.metric("😞 Negative", negative)
    col4.metric(
    "CSAT",
    f"{round((positive/total_reviews)*100)}%"
    )
    sentiment_counts = (
        df["Sentiment"]
        .value_counts()
        .reset_index(name="count")
    )

    

    fig = px.pie(
        sentiment_counts,
        names="Sentiment",
        values="count",
        title="Sentiment Distribution"
    )

    st.plotly_chart(fig)
    complaints = [
    "delivery",
    "support",
    "price",
    "quality",
    "packaging"
    ]
    st.subheader("Suggested Improvement Actions")
    st.success(
    "Improve delivery timelines"
    )
    st.success(
    "Increase support response speed"
    )
    st.success(
    "Strengthen quality checks"
    )
    score = round(
    (positive / total_reviews) * 100
    )
    st.subheader(
    "Customer Satisfaction Score"
    )
    st.metric(
    "Score",
    f"{score}/100"
    )
    with st.expander("View Uploaded Reviews"):
        st.dataframe(df)
st.markdown("""
<style>

.stApp {
    background:
        radial-gradient(circle at top left, #4f46e5 0%, transparent 35%),
        radial-gradient(circle at top right, #7c3aed 0%, transparent 35%),
        radial-gradient(circle at bottom, #06b6d4 0%, transparent 40%),
        #050816;
    color: white;
}

.main-title {
    font-size: 4.5rem;
    font-weight: 900;
    text-align: center;
    background: linear-gradient(
        90deg,
        #60a5fa,
        #818cf8,
        #a855f7,
        #ec4899
    );
    background-size: 300% auto;
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.glass {
    background: rgba(255,255,255,0.08);
    backdrop-filter: blur(20px);
    border-radius: 24px;
    padding: 25px;
    border: 1px solid rgba(255,255,255,0.15);
    box-shadow: 0 0 30px rgba(124,58,237,0.25);
}

[data-testid="stMetric"] {
    background: rgba(255,255,255,0.08);
    border-radius: 20px;
    padding: 15px;
    backdrop-filter: blur(15px);
    border: 1px solid rgba(255,255,255,0.1);
}

</style>
""", unsafe_allow_html=True)
