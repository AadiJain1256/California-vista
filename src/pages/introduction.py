import streamlit as st

# =====================================================
# 1. CUSTOM CSS
# =====================================================

st.markdown("""
<style>

/* =========================================
   SEAMLESS GLOBAL BACKGROUND
========================================= */

html,
body,
.stApp,
[data-testid="stAppViewContainer"],
[data-testid="stMain"],
[data-testid="stMainBlockContainer"] {

    background: linear-gradient(
        135deg,
        #F5F1E9 0%,
        #F8F6F1 50%,
        #F1F2EF 100%
    ) !important;

    color: #172B40 !important;
}

/* Remove contrasting inner backgrounds */

[data-testid="stMain"] > div {
    background: transparent !important;
}

[data-testid="stVerticalBlock"],
[data-testid="stHorizontalBlock"] {
    background: transparent !important;
}

/* Consistent page width */

.block-container {
    max-width: 1500px !important;
    width: 96% !important;
    padding: 25px 0 50px 0 !important;
    margin: auto !important;
}
/* Remove backgrounds from inner containers */

[data-testid="stMainBlockContainer"],
[data-testid="stVerticalBlock"],
[data-testid="stHorizontalBlock"] {
    background-color: transparent !important;
}

.block-container {
    max-width: 1500px !important;
    width: 96% !important;
    padding: 25px 0 50px 0 !important;
    margin: auto !important;
}

#MainMenu,
footer {
    visibility: hidden;
}

* {
    box-sizing: border-box;
}

html, body {
    overflow-x: hidden;
}


/* =========================================
   HERO SECTION
========================================= */

.hero {
    width: 100%;
    min-height: 430px;

    display: flex;
    align-items: center;

    padding: clamp(25px, 5vw, 65px);

    border-radius: 22px;
    overflow: hidden;

    background-image:
        linear-gradient(
            90deg,
            rgba(15, 32, 49, 0.96) 0%,
            rgba(15, 32, 49, 0.78) 42%,
            rgba(15, 32, 49, 0.12) 100%
        ),
        url("https://images.unsplash.com/photo-1600585154340-be6161a56a0c?w=1600");

    background-repeat: no-repeat;
    background-size: cover !important;
    background-position: center 70% !important;

    margin-bottom: 50px;
}

.hero-content {
    width: 100%;
    max-width: 700px;
    position: relative;
    z-index: 1;
}

.hero-tag {
    display: inline-block;

    background: rgba(217,119,69,0.17);
    color: #F4B18A;

    border: 1px solid rgba(244,177,138,0.4);

    padding: 9px 16px;
    border-radius: 30px;

    font-size: 11px;
    font-weight: 800;
    letter-spacing: 1.5px;
}

.hero h1 {
    color: white;

    font-size: clamp(34px, 4.5vw, 60px);
    font-weight: 900;

    line-height: 1.12;
    letter-spacing: -2px;

    margin: 22px 0;
}

.hero h1 span {
    color: #EBA47B;
}

.hero p {
    color: #E0E7ED;

    font-size: clamp(14px, 1.3vw, 17px);
    line-height: 1.8;

    max-width: 560px;
}

.hero-note {
    color: #F0B18B;

    font-size: 11px;
    font-weight: 800;
    letter-spacing: 1.5px;

    margin-top: 25px;
}


/* =========================================
   SECTION HEADINGS
========================================= */

.section-label {
    color: #D97745;

    font-size: 11px;
    font-weight: 900;
    letter-spacing: 2px;

    margin-bottom: 8px;
}

.section-heading {
    color: #172B40;

    font-size: clamp(23px, 2.5vw, 30px);
    font-weight: 900;

    letter-spacing: -0.8px;

    margin-bottom: 10px;
}

.section-description {
    color: #788491;

    font-size: 14px;
    line-height: 1.9;
}


/* =========================================
   INFORMATION CARDS
========================================= */

.info-card {
    background: #FFFFFF;

    border: 1px solid #E5E2DB;
    border-radius: 16px;

    padding: 25px;

    min-height: 190px;

    box-shadow: 0 5px 18px rgba(23,43,64,0.05);

    transition: all 0.25s ease;
}

.info-card:hover {
    transform: translateY(-4px);

    box-shadow: 0 12px 25px rgba(23,43,64,0.09);

    border-color: #D97745;
}

.card-number {
    color: #D97745;

    font-size: 12px;
    font-weight: 900;
    letter-spacing: 1.5px;
}

.info-card h3 {
    color: #172B40;

    font-size: 19px;
    font-weight: 800;

    margin-top: 15px;
}

.info-card p {
    color: #788491;

    font-size: 13px;
    line-height: 1.8;
}


/* =========================================
   MODEL METRICS
========================================= */

.metric-card {
    background: #FFFFFF;

    border: 1px solid #E5E2DB;
    border-radius: 14px;

    padding: 22px;

    min-height: 115px;

    box-shadow: 0 5px 18px rgba(23,43,64,0.05);
}

.metric-title {
    color: #85919A;

    font-size: 11px;
    font-weight: 800;
    letter-spacing: 1px;
}

.metric-value {
    color: #172B40;

    font-size: clamp(18px, 2vw, 25px);
    font-weight: 900;

    margin-top: 12px;
}


/* =========================================
   TECHNOLOGY CARDS
========================================= */

.tech-card {
    background: #FFFFFF;

    border: 1px solid #E5E2DB;
    border-radius: 12px;

    padding: 17px 10px;

    text-align: center;

    color: #172B40;
    font-size: 14px;
    font-weight: 750;

    transition: 0.2s ease;
}

.tech-card:hover {
    border-color: #D97745;
    background: #FFF9F5;
}


/* =========================================
   CALL TO ACTION
========================================= */

.cta {
    background: linear-gradient(
        120deg,
        #142B40,
        #28536A
    );

    border-radius: 20px;

    padding: 40px 25px;

    text-align: center;

    margin-top: 45px;
}

.cta h2 {
    color: white;

    font-size: clamp(22px, 3vw, 30px);
    font-weight: 850;
}

.cta p {
    color: #DCE5EA;

    font-size: 14px;
    line-height: 1.8;
}


/* =========================================
   BUTTON
========================================= */

.stButton > button {
    background: linear-gradient(
        110deg,
        #D97745,
        #BB5D38
    );

    color: white;

    border: none;
    border-radius: 10px;

    padding: 13px;

    font-weight: 800;
    font-size: 14px;

    min-height: 50px;

    transition: all 0.25s ease;
}

.stButton > button:hover {
    background: #E58A57;
    color: white;

    transform: translateY(-2px);
}


/* =========================================
   FOOTER
========================================= */

.footer {
    text-align: center;

    border-top: 1px solid #E5E2DB;

    margin-top: 60px;
    padding: 25px 10px;

    color: #84909A;
    font-size: 12px;
    line-height: 2;
}

.footer strong {
    color: #172B40;

    font-size: 17px;
    letter-spacing: 1px;
}


/* =========================================
   TABLET RESPONSIVENESS
========================================= */

@media screen and (max-width: 1024px) {

    .block-container {
        width: 96% !important;
    }

    .hero {
        min-height: 390px;
        background-position: 65% 70% !important;
    }

    .info-card {
        padding: 20px;
    }
}


/* =========================================
   MOBILE RESPONSIVENESS
========================================= */

@media screen and (max-width: 768px) {

    .block-container {
        width: 94% !important;
        padding: 15px 0 30px 0 !important;
    }

    .hero {
        min-height: 360px;
        padding: 25px;
        border-radius: 15px;

        background-position: 62% center !important;

        margin-bottom: 35px;
    }

    .hero h1 {
        font-size: 36px;
        letter-spacing: -1px;
    }

    .hero p {
        font-size: 14px;
        line-height: 1.7;
    }

    .hero-tag {
        font-size: 9px;
        letter-spacing: 1px;
    }

    .hero-note {
        font-size: 9px;
    }

    .info-card {
        min-height: auto;
        padding: 20px;
    }

    .metric-card {
        min-height: 90px;
        padding: 16px;
    }

    .metric-value {
        font-size: 19px;
    }

    .cta {
        padding: 28px 18px;
    }
}


/* =========================================
   SMALL MOBILE
========================================= */

@media screen and (max-width: 480px) {

    .block-container {
        width: 92% !important;
    }

    .hero {
        min-height: 340px;
        padding: 20px;

        background-position: 60% center !important;
    }

    .hero h1 {
        font-size: 31px;
    }

    .hero p {
        font-size: 13px;
    }

    .section-heading {
        font-size: 22px;
    }

    .section-description {
        font-size: 13px;
    }

    .footer {
        padding: 20px 10px;
    }
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# 2. HERO SECTION
# =====================================================

st.html("""
<div class="hero">

    <div class="hero-content">

        <div class="hero-tag">
            ✦ AI POWERED REAL ESTATE INTELLIGENCE
        </div>

        <h1>
            Discover the value<br>
            behind <span>every home.</span>
        </h1>

        <p>
            Explore California housing values through
            machine learning. Understand property
            characteristics and generate data-driven
            house price predictions.
        </p>

        <div class="hero-note">
            POWERED BY RANDOM FOREST REGRESSION
        </div>

    </div>

</div>
""")


# =====================================================
# 3. ABOUT THE PROJECT
# =====================================================

st.html("""
<div class="section-label">
    ABOUT THE PROJECT
</div>

<div class="section-heading">
    Smarter insights. Better understanding.
</div>

<div class="section-description">

California Vista is a machine learning-based house price
prediction application built using the California Housing
dataset. It uses a trained Random Forest Regression model
to estimate median house values based on geographical,
property and demographic characteristics.

<br><br>

The complete preprocessing and prediction workflow is
integrated into a single Scikit-learn Pipeline.

</div>
""")


# =====================================================
# 4. HOW IT WORKS
# =====================================================

st.markdown("<br><br>", unsafe_allow_html=True)

st.html("""
<div class="section-label">
    THE PROCESS
</div>

<div class="section-heading">
    How California Vista works.
</div>

<div class="section-description">
    Three simple steps turn property information into
    a machine learning prediction.
</div>
""")

c1, c2, c3 = st.columns(3)

cards = [
    (
        "01",
        "Enter Property Details",
        "Provide geographical location, housing statistics, "
        "population and median income."
    ),
    (
        "02",
        "AI Model Analysis",
        "The trained Random Forest Pipeline processes "
        "your information and generates a prediction."
    ),
    (
        "03",
        "Explore Your Estimate",
        "Receive an estimated median house value based "
        "on patterns learned from the training dataset."
    )
]

for col, (number, title, description) in zip(
    [c1, c2, c3],
    cards
):
    with col:
        st.html(f"""
        <div class="info-card">

            <div class="card-number">
                {number}
            </div>

            <h3>{title}</h3>

            <p>{description}</p>

        </div>
        """)


# =====================================================
# 5. MODEL PERFORMANCE
# =====================================================

st.markdown("<br><br>", unsafe_allow_html=True)

st.html("""
<div class="section-label">
    MODEL PERFORMANCE
</div>

<div class="section-heading">
    The model behind the predictions.
</div>

<div class="section-description">
    Performance measured on the held-out test dataset.
</div>
""")

m1, m2, m3 = st.columns(3)

model_metrics = [
    ("ALGORITHM", "Random Forest"),
    ("TEST MAE", "$31,462.15"),
    ("TEST RMSE", "$48,758.84")
]

for col, (title, value) in zip(
    [m1, m2, m3],
    model_metrics
):
    with col:
        st.html(f"""
        <div class="metric-card">

            <div class="metric-title">
                {title}
            </div>

            <div class="metric-value">
                {value}
            </div>

        </div>
        """)


# =====================================================
# 6. TECHNOLOGY STACK
# =====================================================

st.markdown("<br><br>", unsafe_allow_html=True)

st.html("""
<div class="section-label">
    TECHNOLOGY
</div>

<div class="section-heading">
    Built with modern machine learning tools.
</div>
""")

technologies = [
    "Python",
    "Pandas",
    "NumPy",
    "Scikit-learn",
    "Random Forest",
    "Streamlit",
    "Joblib"
]

tech_columns = st.columns(4)

for index, technology in enumerate(technologies):

    with tech_columns[index % 4]:

        st.html(f"""
        <div class="tech-card">
            {technology}
        </div>
        """)

        st.write("")


# =====================================================
# 7. CALL TO ACTION
# =====================================================

st.html("""
<div class="cta">

    <h2>
        Ready to explore your property's value?
    </h2>

    <p>
        Enter your property characteristics and
        generate an AI-powered house price estimate.
    </p>

</div>
""")

if st.button(
    "EXPLORE PROPERTY PREDICTION",
    use_container_width=True
):
    st.switch_page("pages/prediction.py")


# =====================================================
# 8. FOOTER
# =====================================================

st.html("""
<div class="footer">

    <strong>CALIFORNIA VISTA.</strong>

    <p>
        Intelligent property valuation powered by machine learning.
    </p>

    <p>
        Python · Pandas · Scikit-learn · Streamlit
    </p>

    <p>
        California Housing Price Prediction Project
    </p>

</div>
""")