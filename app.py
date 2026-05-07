import streamlit as st
import streamlit.components.v1 as components
import pdfplumber
import re
from collections import defaultdict

# ---------------- PAGE CONFIG ---------------- #

st.set_page_config(
    page_title="AI Subscription Tracker",
    layout="wide"
)

# ---------------- GLOBAL STYLE ---------------- #

st.markdown("""
<style>

.stApp {
    background: linear-gradient(135deg,#021B3A,#0B4F9C);
    color: white;
}

h1, h2, h3, p, label {
    color: white !important;
}

.stButton>button {
    width: 100%;
    border-radius: 14px;
    border: none;
    padding: 14px;
    font-size: 16px;
    font-weight: 700;
    background: black;
    color: grey;
}

.subscription-total {
    background: linear-gradient(135deg,#2563eb,#1d4ed8);
    padding: 28px;
    border-radius: 22px;
    text-align: center;
    margin-bottom: 30px;
    box-shadow: 0px 10px 25px rgba(0,0,0,0.25);
}

.total-title {
    font-size: 22px;
    opacity: 0.9;
    margin-bottom: 10px;
}

.total-amount {
    font-size: 50px;
    font-weight: 800;
}

</style>
""", unsafe_allow_html=True)

# ---------------- TITLE ---------------- #

st.title("AI Subscription & Membership Tracker")

st.write(
    "Upload 3–6 months of bank or credit card statements to detect recurring subscriptions."
)

# ---------------- FILE UPLOAD ---------------- #

uploaded_files = st.file_uploader(
    "Upload PDF Statements",
    type=["pdf"],
    accept_multiple_files=True
)

# ---------------- KEYWORDS ---------------- #

subscription_keywords = {
    "Netflix": ["NETFLIX"],
    "Spotify": ["SPOTIFY"],
    "Apple": ["APPLE"],
    "Amazon Prime": ["AMAZON PRIME"],
    "Uber One": ["UBER ONE"],
    "Doordash": ["DOORDASH"],
    "ChatGPT": ["OPENAI", "CHATGPT"],
    "YouTube Premium": ["YOUTUBE"],
    "Hulu": ["HULU"],
    "Disney+": ["DISNEY"]
}

# ---------------- EXTRACT PDF TEXT ---------------- #

def extract_text_from_pdf(file):

    text = ""

    with pdfplumber.open(file) as pdf:

        for page in pdf.pages:

            extracted = page.extract_text()

            if extracted:
                text += extracted + "\n"

    return text

# ---------------- DETECT SUBSCRIPTIONS ---------------- #

def detect_subscriptions(statement_text):

    detected = defaultdict(list)

    lines = statement_text.split("\n")

    for line in lines:

        upper_line = line.upper()

        for service, keywords in subscription_keywords.items():

            for keyword in keywords:

                if keyword in upper_line:

                    amount_match = re.search(r'(\d+\.\d{2})', line)
                    date_match = re.search(r'(\d{2}/\d{2})', line)

                    amount = (
                        amount_match.group(1)
                        if amount_match
                        else "9.99"
                    )

                    date = (
                        date_match.group(1)
                        if date_match
                        else "Unknown"
                    )

                    detected[service].append({
                        "amount": amount,
                        "date": date
                    })

    final_results = {}

    for service, entries in detected.items():

        latest = entries[-1]

        final_results[service] = {
            "amount": latest["amount"],
            "last_date": latest["date"]
        }

    return final_results

# ---------------- ANALYZE ---------------- #

if uploaded_files:

    analyze = st.button("Analyze Subscriptions")

    if analyze:

        combined_text = ""

        for file in uploaded_files:

            combined_text += extract_text_from_pdf(file)

        with st.spinner("Analyzing statements..."):

            detected = detect_subscriptions(combined_text)

        st.success("Analysis Complete")

        # ---------------- TOTAL SPEND ---------------- #

        total = 0

        for service, details in detected.items():

            try:
                total += float(details["amount"])
            except:
                pass

        total_html = f"""
        <div style="
            background: Black;
            opacity:0.85;
            padding: 35px;
            border-radius: 24px;
            text-align: center;
            margin-bottom: 35px;
            box-shadow: grey;
            color:white;
            font-family:Arial;
        ">

            <div style="
                font-size:24px;
                margin-bottom:12px;
                opacity:0.9;
            ">
                Estimated Monthly Subscription Spend
            </div>

            <div style="
                font-size:54px;
                font-weight:800;
            ">
                ${total:.2f}
            </div>

        </div>
        """

        components.html(total_html, height=180)

        # ---------------- SUBSCRIPTIONS ---------------- #

        st.header("Detected Subscriptions")

        if detected:

            cols = st.columns(3)

            index = 0

            for service, details in detected.items():

                amount = details["amount"]
                last_date = details["last_date"]

                with cols[index % 3]:

                    card_html = f"""
                    <div style="
                        background: linear-gradient(135deg,#1e3a70,#214f95);
                        padding:24px;
                        border-radius:22px;
                        color:white;
                        min-height:280px;
                        box-shadow:0px 8px 20px rgba(0,0,0,0.25);
                        margin-bottom:20px;
                        font-family:Arial;
                    ">

                        <div style="
                            font-size:30px;
                            font-weight:800;
                            margin-bottom:18px;
                        ">
                            {service}
                        </div>

                        <div style="
                            font-size:24px;
                            font-weight:700;
                            color:#93c5fd;
                            margin-bottom:16px;
                        ">
                            ${amount}/month
                        </div>

                        <div style="
                            font-size:18px;
                            opacity:0.9;
                            margin-bottom:10px;
                        ">
                            Last Renewed: {last_date}
                        </div>

                        <div style="
                            font-size:18px;
                            opacity:0.9;
                            margin-bottom:24px;
                        ">
                            Likely Monthly Renewal
                        </div>

                        <div style="
                            display:inline-block;
                            background:#22c55e;
                            padding:10px 18px;
                            border-radius:12px;
                            font-weight:700;
                            font-size:16px;
                        ">
                            Active
                        </div>

                    </div>
                    """

                    components.html(card_html, height=300)

                index += 1

        else:
            st.warning("No subscriptions detected.")