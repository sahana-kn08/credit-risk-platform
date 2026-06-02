import streamlit as st
import pandas as pd
import joblib
import os
import sys
import plotly.express as px
# Project root path
ROOT_DIR = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        ".."
    )
)
sys.path.append(ROOT_DIR)

from src.talk_to_data.query_runner import run_query
from src.talk_to_data.prompt_templates import PROMPTS
from src.data.preprocessor import preprocess_data

# ==================================================
# Page Configuration
# ==================================================

st.set_page_config(
    page_title="Credit Risk Platform",
    layout="wide"
)

st.title("Credit Risk Platform")

# ==================================================
# Sidebar
# ==================================================

page = st.sidebar.selectbox(
    "Menu",
    [
        "Dashboard",
        "Prediction",
        "Talk To Data"
    ]
)

# ==================================================
# Dashboard
# ==================================================

if page == "Dashboard":

    st.header("Dashboard")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Customers",
        "307,511"
    )

    col2.metric(
        "Default Customers",
        "24,825"
    )

    col3.metric(
        "Non Default Customers",
        "282,686"
    )

    col4.metric(
        "Default Rate",
        "8.07%"
    )

    st.markdown("---")

    st.subheader("Dataset Summary")

    st.write("""
    • Total Records: 307,511

    • Features: 122

    • Default Customers: 24,825

    • Non-Default Customers: 282,686

    • Model Used: LightGBM Classifier

    • ROC-AUC Score: 0.7565
    """)
    st.markdown("---")

    st.subheader("Customer Distribution")

    customer_df = pd.DataFrame({
    "Category": ["Default", "Non Default"],
    "Count": [24825, 282686]
})

    fig = px.bar(
        customer_df,
        x="Category",
     y="Count",
        title="Default vs Non Default Customers"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )
    try:

        train_df = pd.read_csv(
            os.path.join(
             ROOT_DIR,
                "data",
                "application_train.csv"
         )
        )

        st.subheader(
            "Income Distribution"
        )

        fig_income = px.histogram(
         train_df,
         x="AMT_INCOME_TOTAL",
         nbins=50,
         title="Income Distribution"
        )

        st.plotly_chart(
            fig_income,
            use_container_width=True
        )

        st.subheader(
            "Credit Amount Distribution"
        )

        fig_credit = px.histogram(
            train_df,
            x="AMT_CREDIT",
            nbins=50,
            title="Credit Amount Distribution"
        )

        st.plotly_chart(
            fig_credit,
            use_container_width=True
        )

    except Exception:
        pass
# ==================================================
# Prediction Module
# ==================================================

elif page == "Prediction":

    st.header("Prediction Module")

    st.info(
        "Upload a customer dataset and generate credit risk predictions."
    )

    uploaded_file = st.file_uploader(
        "Upload CSV File",
        type=["csv"]
    )

    if uploaded_file is not None:

        try:

            df = pd.read_csv(uploaded_file)

            st.success(
                "File uploaded successfully!"
            )

            st.subheader("Dataset Preview")

            st.dataframe(
                df.head(),
                use_container_width=True
            )

            model_path = os.path.join(
                ROOT_DIR,
                "models",
                "credit_risk_model.pkl"
            )

            model = joblib.load(
                model_path
            )

            prediction_df = df.copy()

            if "SK_ID_CURR" in prediction_df.columns:

                customer_ids = prediction_df[
                    "SK_ID_CURR"
                ]

                prediction_df.drop(
                    "SK_ID_CURR",
                    axis=1,
                    inplace=True
                )

            else:

                customer_ids = range(
                    1,
                    len(prediction_df) + 1
                )

            if "TARGET" in prediction_df.columns:

                prediction_df.drop(
                    "TARGET",
                    axis=1,
                    inplace=True
                )

            prediction_df = preprocess_data(
                prediction_df
            )

            probabilities = model.predict_proba(
                prediction_df
            )[:, 1]

            result_df = pd.DataFrame({
                "Customer_ID": customer_ids,
                "Default_Probability": probabilities
            })

            result_df["Risk_Level"] = result_df[
                "Default_Probability"
            ].apply(
                lambda x:
                "High Risk"
                if x > 0.5
                else "Low Risk"
            )

            st.subheader(
                "Prediction Results"
            )

            st.dataframe(
                result_df.head(20),
                use_container_width=True
            )

            # ----------------------------
            # Metrics
            # ----------------------------

            high_risk = (
                result_df["Risk_Level"]
                == "High Risk"
            ).sum()

            low_risk = (
                result_df["Risk_Level"]
                == "Low Risk"
            ).sum()

            average_risk = round(
                result_df[
                    "Default_Probability"
                ].mean(),
                3
            )

            c1, c2, c3 = st.columns(3)

            c1.metric(
                "High Risk Customers",
                int(high_risk)
            )

            c2.metric(
                "Low Risk Customers",
                int(low_risk)
            )

            c3.metric(
                "Average Risk Score",
                average_risk
            )

            # ----------------------------
            # Risk Distribution
            # ----------------------------

            st.subheader(
                "Risk Distribution"
            )

            risk_counts = result_df[
                "Risk_Level"
            ].value_counts()

            col1, col2 = st.columns(2)

            with col1:

                st.bar_chart(
                    risk_counts
                )

            with col2:

                fig_pie = px.pie(
                    values=risk_counts.values,
                    names=risk_counts.index,
                    title="Risk Distribution"
                )

                st.plotly_chart(
                    fig_pie,
                    use_container_width=True
                )

            # ----------------------------
            # Top High Risk Customers
            # ----------------------------

            st.subheader(
                "Top High Risk Customers"
            )

            high_risk_df = result_df.sort_values(
                by="Default_Probability",
                ascending=False
            )

            st.dataframe(
                high_risk_df.head(10),
                use_container_width=True
            )

            # ----------------------------
            # Download Results
            # ----------------------------

            csv_data = result_df.to_csv(
                index=False
            )

            st.download_button(
                label="Download Predictions",
                data=csv_data,
                file_name="predictions.csv",
                mime="text/csv"
            )

        except Exception as e:

            st.error(
                f"Prediction Error: {e}"
            )
# ==================================================
# Talk To Data
# ==================================================

elif page == "Talk To Data":

    st.header("Talk To Data")

    st.info(
        "Ask business questions about the dataset."
    )

    question = st.text_input(
        "Ask a question",
        placeholder="Example: total customers"
    )

    if st.button(
        "Run Query"
    ):

        question = (
            question
            .lower()
            .strip()
        )

        if question == "total customers":

            sql = PROMPTS[
                "total_customers"
            ]

        elif question == "average credit":

            sql = PROMPTS[
                "average_credit"
            ]

        elif question == "average income":

            sql = PROMPTS[
                "average_income"
            ]

        elif question == "default customers":

            sql = PROMPTS[
                "default_count"
            ]

        elif question == "non default customers":

            sql = PROMPTS[
                "non_default_count"
            ]

        elif question == "default rate":

            sql = PROMPTS[
                "default_rate"
            ]

        else:

            st.error(
                """
Supported Questions

• total customers

• average credit

• average income

• default customers

• non default customers

• default rate
"""
            )

            st.stop()

        st.subheader(
            "Generated SQL"
        )

        st.code(
            sql,
            language="sql"
        )

        result = run_query(
            sql
        )

        st.subheader(
            "Query Result"
        )

        st.dataframe(
            result,
            use_container_width=True
        )