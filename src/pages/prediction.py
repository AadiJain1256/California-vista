
import streamlit as st
import pandas as pd
import joblib

from pathlib import Path



# ==========================================================
# 1. LOAD TRAINED MODEL
# ==========================================================

import requests
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent

MODEL_PATH = BASE_DIR / "california_housing_model.pkl"

MODEL_URL = "https://github.com/AadiJain1256/California-vista/releases/download/v1.0.0/california_housing_model.pkl"


def download_model():

    try:
        response = requests.get(MODEL_URL, stream=True, timeout=300)
        response.raise_for_status()

        with open(MODEL_PATH, "wb") as file:
            for chunk in response.iter_content(chunk_size=1024 * 1024):
                if chunk:
                    file.write(chunk)

        if not MODEL_PATH.exists() or MODEL_PATH.stat().st_size == 0:
            raise RuntimeError("Downloaded model is missing or empty.")

    except Exception as e:
        if MODEL_PATH.exists():
            MODEL_PATH.unlink()

        st.error(f"Unable to download trained model: {e}")
        st.stop()


if not MODEL_PATH.exists():
    with st.spinner("Downloading trained model. Please wait..."):
        download_model()


@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)


model = load_model()


# ==========================================================
# 2. CUSTOM CSS
# ==========================================================

st.markdown("""
<style>

/* =========================================
   GLOBAL LAYOUT
========================================= */

.stApp {
    background-color: #F6F5F1;
    color: #172B40;
}

.block-container {
    max-width: 1500px !important;
    width: 96% !important;
    padding: 30px 0 50px 0 !important;
    margin: auto !important;
}

#MainMenu,
footer {
    visibility: hidden;
}

* {
    box-sizing: border-box;
}


/* =========================================
   PAGE HEADER
========================================= */

.page-header {
    background: linear-gradient(
        120deg,
        #142B40,
        #28536A
    );

    border-radius: 20px;
    padding: 40px;

    margin-bottom: 40px;

    position: relative;
    overflow: hidden;
}

.page-header::after {
    content: "";

    position: absolute;

    width: 250px;
    height: 250px;

    border: 1px solid rgba(255,255,255,0.10);
    border-radius: 50%;

    right: -70px;
    top: -100px;

    pointer-events: none;
}

.header-tag {
    display: inline-block;

    background: rgba(217,119,69,0.16);
    color: #F4B18A;

    border: 1px solid rgba(244,177,138,0.35);

    padding: 9px 16px;
    border-radius: 30px;

    font-size: 10px;
    font-weight: 850;
    letter-spacing: 1.5px;
}

.page-header h1 {
    color: #FFFFFF;

    font-size: clamp(30px, 4vw, 45px);
    font-weight: 900;

    letter-spacing: -1.5px;
    line-height: 1.2;

    margin: 20px 0 12px 0;
}

.page-header h1 span {
    color: #EBA47B;
}

.page-header p {
    color: #DCE5EA;

    font-size: 14px;
    line-height: 1.8;

    max-width: 650px;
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

    font-size: clamp(23px, 2.5vw, 29px);
    font-weight: 900;

    letter-spacing: -0.7px;

    margin-bottom: 8px;
}

.section-description {
    color: #788491;

    font-size: 14px;
    line-height: 1.8;

    margin-bottom: 22px;
}


/* =========================================
   INPUT CARDS
========================================= */

div[data-testid="stVerticalBlockBorderWrapper"] {
    background: #FFFFFF !important;

    border: 1px solid #E2E0D9 !important;
    border-radius: 16px !important;

    padding: 22px !important;

    box-shadow: 0 5px 18px rgba(23,43,64,0.045);
}


/* =========================================
   INPUT LABELS
========================================= */

label {
    color: #405267 !important;

    font-size: 13px !important;
    font-weight: 650 !important;
}


/* =========================================
   NUMBER INPUTS
========================================= */

div[data-baseweb="input"] > div {
    background: #F9F9F7 !important;

    border: 1px solid #DADDD8 !important;
    border-radius: 9px !important;
}

div[data-baseweb="input"] input {
    color: #172B40 !important;
    -webkit-text-fill-color: #172B40 !important;
}

/* =========================================
   OCEAN PROXIMITY - DROPDOWN FIX
========================================= */

/* Main dropdown */
div[data-baseweb="select"] > div {
    background-color: #FFFFFF !important;
    border: 1px solid #DADDD8 !important;
    border-radius: 9px !important;
}

/* Selected value */
div[data-baseweb="select"] {
    color: #172B40 !important;
}

div[data-baseweb="select"] * {
    color: #172B40 !important;
}

/* Dropdown popup */
div[data-baseweb="popover"] {
    background-color: #FFFFFF !important;
    border: 1px solid #E2E0D9 !important;
    border-radius: 10px !important;
}

/* Dropdown options container */
div[data-baseweb="popover"] ul {
    background-color: #FFFFFF !important;
}

/* Individual options */
div[data-baseweb="popover"] li {
    background-color: #FFFFFF !important;
    color: #172B40 !important;
}

/* Option text */
div[data-baseweb="popover"] li * {
    color: #172B40 !important;
}

/* Hover effect */
div[data-baseweb="popover"] li:hover {
    background-color: #F6F0E9 !important;
}

/* Selected option */
div[data-baseweb="popover"] li[aria-selected="true"] {
    background-color: #FCEBDD !important;
    color: #A95732 !important;
}
/* =========================================
   FORM BUTTON
========================================= */

div[data-testid="stFormSubmitButton"] {
    width: 100% !important;
}

div[data-testid="stFormSubmitButton"] button {
    width: 100% !important;

    min-height: 58px !important;

    background: linear-gradient(
        110deg,
        #D97745,
        #BB5D38
    ) !important;

    color: #FFFFFF !important;

    border: none !important;
    border-radius: 11px !important;

    font-size: 15px !important;
    font-weight: 850 !important;

    letter-spacing: 0.5px;

    box-shadow: 0 7px 18px rgba(217,119,69,0.20);

    transition: 0.25s ease;
}

div[data-testid="stFormSubmitButton"] button:hover {
    background: #E58A57 !important;
    color: #FFFFFF !important;

    transform: translateY(-2px);
}


/* =========================================
   INFORMATION BANNER
========================================= */

.info-banner {
    background: #FFF9F3;

    border: 1px solid #F0D8C7;
    border-left: 4px solid #D97745;

    border-radius: 12px;

    padding: 18px 22px;

    color: #79543E;

    font-size: 13px;
    line-height: 1.8;

    margin: 15px 0 20px 0;
}

.info-banner strong {
    color: #A95732;
}


/* =========================================
   RESULT CARD
========================================= */

.result-card {
    background: linear-gradient(
        125deg,
        #142B40,
        #28536A
    );

    border: 1px solid #53778A;
    border-radius: 20px;

    padding: 42px 25px;

    text-align: center;

    margin-top: 15px;

    box-shadow: 0 12px 30px rgba(23,43,64,0.13);
}

.result-tag {
    color: #F4B18A;

    font-size: 11px;
    font-weight: 850;

    letter-spacing: 2px;
}

.result-price {
    color: #FFFFFF;

    font-size: clamp(38px, 6vw, 58px);
    font-weight: 900;

    letter-spacing: -2px;

    margin: 20px 0;
}

.result-divider {
    width: 55px;
    height: 3px;

    background: #E8A078;

    border-radius: 5px;

    margin: 20px auto;
}

.result-caption {
    color: #DCE5EA;

    font-size: 14px;
    line-height: 1.8;
}


/* =========================================
   RESULT INFORMATION CARDS
========================================= */

.result-info {
    background: #FFFFFF;

    border: 1px solid #E5E2DB;
    border-radius: 14px;

    padding: 22px;

    margin-top: 15px;
}

.result-info-title {
    color: #D97745;

    font-size: 11px;
    font-weight: 850;

    letter-spacing: 1.3px;

    margin-bottom: 10px;
}

.result-info strong {
    color: #172B40;
    font-size: 16px;
}

.result-info p {
    color: #788491;

    font-size: 13px;
    line-height: 1.8;
}


/* =========================================
   FOOTER
========================================= */

.footer {
    text-align: center;

    border-top: 1px solid #E5E2DB;

    margin-top: 55px;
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

    .page-header {
        padding: 32px;
    }

}


/* =========================================
   MOBILE RESPONSIVENESS
========================================= */

@media screen and (max-width: 768px) {

    .block-container {
        width: 94% !important;
        padding: 18px 0 30px 0 !important;
    }

    .page-header {
        padding: 25px;
        border-radius: 15px;
    }

    .page-header h1 {
        font-size: 32px;
    }

    .page-header p {
        font-size: 13px;
    }

    .section-heading {
        font-size: 23px;
    }

    div[data-testid="stVerticalBlockBorderWrapper"] {
        padding: 17px !important;
    }

    .result-card {
        padding: 30px 15px;
    }

}


/* =========================================
   SMALL MOBILE
========================================= */

@media screen and (max-width: 480px) {

    .block-container {
        width: 92% !important;
    }

    .page-header {
        padding: 20px;
    }

    .page-header h1 {
        font-size: 28px;
    }

    .header-tag {
        font-size: 9px;
    }

    .section-heading {
        font-size: 21px;
    }

    .result-price {
        font-size: 38px;
    }

    .footer {
        padding: 20px 10px;
    }

}

</style>
""", unsafe_allow_html=True)


# ==========================================================
# 3. PAGE HEADER
# ==========================================================

st.html("""
<div class="page-header">

    <div class="header-tag">
        PROPERTY INTELLIGENCE · 01
    </div>

    <h1>
        Discover your property's<br>
        <span>estimated value.</span>
    </h1>

    <p>
        Explore California housing values using machine learning.
        Enter geographical, housing and demographic information
        to generate an estimated median house value.
    </p>

</div>
""")


# ==========================================================
# 4. PROPERTY PROFILE
# ==========================================================

st.html("""
<div class="section-label">
    PROPERTY ANALYSIS
</div>

<div class="section-heading">
    Tell us about the location.
</div>

<div class="section-description">
    Complete the following information to generate
    your machine learning-based valuation.
</div>
""")


# ==========================================================
# 5. INPUT FORM
# ==========================================================

with st.form("property_prediction_form"):

    # ----------------------------------------------
    # LOCATION & SURROUNDINGS
    # ----------------------------------------------

    st.markdown("### Location & Surroundings")

    with st.container(border=True):

        col1, col2, col3 = st.columns(3)

        with col1:

            longitude = st.number_input(
                "Longitude",
                min_value=-180.0,
                max_value=180.0,
                value=-122.23,
                step=0.01,
                format="%.4f"
            )

        with col2:

            latitude = st.number_input(
                "Latitude",
                min_value=-90.0,
                max_value=90.0,
                value=37.88,
                step=0.01,
                format="%.4f"
            )

        with col3:

            ocean_proximity = st.selectbox(
                "Ocean Proximity",
                options=[
                    "<1H OCEAN",
                    "INLAND",
                    "ISLAND",
                    "NEAR BAY",
                    "NEAR OCEAN"
                ],
                index=3
            )


    st.markdown("<br>", unsafe_allow_html=True)


    # ----------------------------------------------
    # HOUSING CHARACTERISTICS
    # ----------------------------------------------

    st.markdown("### Housing Characteristics")

    with st.container(border=True):

        col1, col2, col3 = st.columns(3)

        with col1:

            housing_median_age = st.number_input(
                "Housing Median Age",
                min_value=1.0,
                value=29.0,
                step=1.0
            )

        with col2:

            total_rooms = st.number_input(
                "Total Rooms",
                min_value=1.0,
                value=5000.0,
                step=100.0
            )

        with col3:

            total_bedrooms = st.number_input(
                "Total Bedrooms",
                min_value=1.0,
                value=1000.0,
                step=50.0
            )


    st.markdown("<br>", unsafe_allow_html=True)


    # ----------------------------------------------
    # COMMUNITY & INCOME
    # ----------------------------------------------

    st.markdown("### Community & Income")

    with st.container(border=True):

        col1, col2, col3 = st.columns(3)

        with col1:

            population = st.number_input(
                "Population",
                min_value=1.0,
                value=1000.0,
                step=100.0
            )

        with col2:

            households = st.number_input(
                "Households",
                min_value=1.0,
                value=500.0,
                step=50.0
            )

        with col3:

            median_income = st.number_input(
                "Median Income",
                min_value=0.0,
                value=5.0,
                step=0.1,
                format="%.2f"
            )


    # ----------------------------------------------
    # IMPORTANT INFORMATION
    # ----------------------------------------------

    st.html("""
    <div class="info-banner">

        <strong>Important:</strong>

        These features describe a California census block group,
        not an individual house.

        Median income is represented in units of $10,000.

    </div>
    """)


    # ----------------------------------------------
    # SUBMIT BUTTON
    # ----------------------------------------------

    submitted = st.form_submit_button(
        "GENERATE PROPERTY VALUATION",
        use_container_width=True
    )


# ==========================================================
# 6. PREDICTION
# ==========================================================

if submitted:

    # Basic input validation

    if total_bedrooms > total_rooms:

        st.error(
            "Total bedrooms cannot exceed total rooms."
        )

    elif households > population:

        st.error(
            "Households cannot exceed population."
        )

    else:

        # Create input DataFrame

        input_data = pd.DataFrame({

            "longitude": [longitude],

            "latitude": [latitude],

            "housing_median_age": [housing_median_age],

            "total_rooms": [total_rooms],

            "total_bedrooms": [total_bedrooms],

            "population": [population],

            "households": [households],

            "median_income": [median_income],

            "ocean_proximity": [ocean_proximity]

        })


        # Generate prediction

        try:

            with st.spinner(
                "Analyzing housing characteristics..."
            ):

                prediction = model.predict(input_data)[0]


            # --------------------------------------
            # RESULT HEADING
            # --------------------------------------

            st.markdown("<br><br>", unsafe_allow_html=True)

            st.html("""
            <div class="section-label">
                YOUR RESULTS
            </div>

            <div class="section-heading">
                Property valuation generated.
            </div>
            """)


            # --------------------------------------
            # RESULT CARD
            # --------------------------------------

            st.html(f"""
            <div class="result-card">

                <div class="result-tag">
                    CALIFORNIA VISTA · AI VALUATION
                </div>

                <div class="result-divider"></div>

                <div class="result-price">
                    ${prediction:,.2f}
                </div>

                <div class="result-caption">
                    Estimated median house value
                </div>

                <div class="result-divider"></div>

                <div class="result-caption">
                    Generated using your trained
                    Random Forest Regression Pipeline.
                </div>

            </div>
            """)


            # --------------------------------------
            # MODEL INFORMATION
            # --------------------------------------

            r1, r2 = st.columns(2)

            with r1:

                st.html("""
                <div class="result-info">

                    <div class="result-info-title">
                        MODEL
                    </div>

                    <strong>Random Forest Regressor</strong>

                    <p>
                        300 decision trees with integrated
                        preprocessing.
                    </p>

                </div>
                """)

            with r2:

                st.html("""
                <div class="result-info">

                    <div class="result-info-title">
                        TEST PERFORMANCE
                    </div>

                    <strong>MAE: $31,462.15</strong>

                    <p>
                        Test RMSE: $48,758.84
                    </p>

                </div>
                """)


            # --------------------------------------
            # DISCLAIMER
            # --------------------------------------

            st.warning(
                "This prediction is an estimate based on "
                "historical California housing data. It is "
                "not a professional property appraisal or "
                "a guaranteed current market price."
            )


        except Exception as error:

            st.error(
                f"Prediction failed: {error}"
            )


# ==========================================================
# 7. FOOTER
# ==========================================================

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
