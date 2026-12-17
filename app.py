
import streamlit as st
from dotenv import load_dotenv
import os
import importlib
import pandas as pd

# --------------------------------------------------
# LOAD ENVIRONMENT VARIABLES
# --------------------------------------------------

load_dotenv()
# Load Streamlit Cloud secrets into environment variables
for key in [
    "HINDSIGHT_API_KEY",
    "HINDSIGHT_BASE_URL",
    "HINDSIGHT_BANK_ID",
    "GROQ_API_KEY",
    "GROQ_MODEL"
]:
    try:
        if key in st.secrets:
            os.environ[key] = str(st.secrets[key])
    except Exception:
        pass

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="DeployWise AI",
    page_icon="🚀",
    layout="wide"
)

# --------------------------------------------------
# APPLICATION TITLE
# --------------------------------------------------

st.title("🚀 DeployWise AI")
st.subheader("AI-Powered DevOps Pipeline Agent")

st.write(
    "Learn from previous deployment failures "
    "and identify potential risks before production."
)

# --------------------------------------------------
# DEPLOYMENT INFORMATION
# --------------------------------------------------

st.sidebar.header("Deployment Information")

service = st.sidebar.text_input(
    "Service Name",
    "payment-service"
)

version = st.sidebar.text_input(
    "Deployment Version",
    "v1.0.0"
)

environment = st.sidebar.selectbox(
    "Environment",
    ["Development", "Staging", "Production"]
)

changes = st.sidebar.text_area(
    "Infrastructure Changes",
    "Database configuration updated"
)

# --------------------------------------------------
# UPLOAD DEPLOYMENT LOG
# --------------------------------------------------

st.divider()
st.subheader("📄 Upload Deployment Log")

uploaded_file = st.file_uploader(
    "Upload deployment log",
    type=["txt", "log"]
)

# --------------------------------------------------
# MODULE INTEGRATION STATUS
# --------------------------------------------------

modules = {
    "Hindsight Memory": "hindsight_memory",
    "Log Processor": "log_processor",
    "AI Analysis": "ai_analysis",
    "Risk Prediction": "risk_prediction"
}

st.divider()
st.subheader("🔧 Team Module Integration Status")

for name, module_name in modules.items():

    try:
        importlib.import_module(module_name)
        st.success(f"✅ {name}: File available")

    except Exception as e:
        st.warning(f"⚠️ {name}: Not ready - {e}")

st.divider()

# --------------------------------------------------
# DEPLOYMENT ANALYSIS
# --------------------------------------------------

if uploaded_file:

    raw_log = uploaded_file.getvalue().decode(
        "utf-8",
        errors="replace"
    )

    st.subheader("📋 Uploaded Log Preview")
    st.code(raw_log[:3000])

    if st.button("🚀 Analyze Deployment", type="primary"):

        if not service.strip() or not version.strip():
            st.error("Please enter service name and version.")
            st.stop()

        try:

            from log_processor import process_log
            from hindsight_memory import HindsightMemory
            from ai_analysis import analyze_deployment
            from risk_prediction import calculate_risk

            # STEP 1: PROCESS DEPLOYMENT LOGS

            with st.spinner("Processing deployment logs..."):

                parsed = process_log(raw_log)

            # STEP 2: RECALL PREVIOUS EXPERIENCES

            with st.spinner("Recalling past deployment experiences..."):

                memory = HindsightMemory()

                memories = memory.recall(
                    f"Previous deployment incidents for {service}. "
                    f"Current changes: {changes}. "
                    f"Errors: {parsed['errors']}"
                )

            # STEP 3: ML-BASED RISK PREDICTION

            with st.spinner("Predicting deployment risk using ML..."):

                risk = calculate_risk(
                    parsed,
                    memories,
                    changes
                )

            # STEP 4: PREPARE DEPLOYMENT CONTEXT

            context = {
                "service": service,
                "version": version,
                "environment": environment,
                "changes": changes,
                "parsed_log": parsed
            }

            # STEP 5: GENERATE AI ANALYSIS

            with st.spinner("Generating deployment analysis..."):

                analysis = analyze_deployment(
                    context,
                    memories,
                    risk
                )

            # --------------------------------------------------
            # DISPLAY DEPLOYMENT RISK
            # --------------------------------------------------

            st.divider()
            st.subheader("📊 Deployment Risk")

            col1, col2, col3, col4, col5 = st.columns(5)

            col1.metric(
                "Risk Score",
                f"{risk['score']}/100"
            )

            col2.metric(
                "Risk Level",
                risk["level"]
            )

            col3.metric(
                "Predicted Outcome",
                risk["predicted_status"]
            )

            col4.metric(
                "ML Model",
                "Logistic Regression"
            )

            col5.metric(
                "Past Memories",
                len(memories)
            )

            # --------------------------------------------------
            # FEATURE EXPLAINABILITY
            # --------------------------------------------------

            st.divider()
            st.subheader(
                "🔍 Why Did the Model Predict This Risk?"
            )

            st.write(
                "The following features influenced the "
                "Logistic Regression prediction."
            )

            st.caption(
                "Positive contribution increases estimated failure risk. "
                "Negative contribution decreases estimated failure risk. "
                "Values represent log-odds, not percentages."
            )

            feature_df = pd.DataFrame(risk["features"])

            st.dataframe(
                feature_df,
                width="stretch",
                hide_index=True
            )

            # --------------------------------------------------
            # VISUAL RISK DASHBOARD
            # --------------------------------------------------

            st.divider()
            st.subheader("📈 Visual Risk Dashboard")

            # 1. RISK SCORE VISUALIZATION

            st.markdown("### Deployment Risk Score")

            st.progress(
                int(risk["score"]),
                text=f"{risk['score']}% Estimated Failure Probability"
            )

            st.write(
                f"Risk Category: **{risk['level']}**"
            )

            # 2. FEATURE CONTRIBUTION CHART

            st.markdown("### Feature Contribution Analysis")

            if not feature_df.empty:

                chart_df = feature_df[
                    ["feature", "contribution"]
                ].copy()

                chart_df = chart_df.set_index("feature")

                st.bar_chart(
                    chart_df,
                    x_label="Features",
                    y_label="Log-odds contribution"
                )

                st.caption(
                    "Positive values increase estimated failure risk; "
                    "negative values decrease it."
                )

            # 3. LOG DISTRIBUTION CHART

            st.markdown("### Deployment Log Distribution")

            log_chart_df = pd.DataFrame({
                "Log Type": [
                    "Errors",
                    "Warnings",
                    "Information"
                ],
                "Count": [
                    len(parsed.get("errors", [])),
                    len(parsed.get("warnings", [])),
                    len(parsed.get("info", []))
                ]
            })

            st.bar_chart(
                log_chart_df.set_index("Log Type"),
                x_label="Log Type",
                y_label="Number of Messages"
            )

            # 4. PREDICTION SUMMARY

            st.markdown("### ML Prediction Summary")

            prediction_col1, prediction_col2 = st.columns(2)

            prediction_col1.metric(
                "Predicted Outcome",
                risk["predicted_status"]
            )

            prediction_col2.metric(
                "Estimated Failure Probability",
                f"{risk['score']}%"
            )

            # --------------------------------------------------
            # DEPLOYMENT LOG SUMMARY
            # --------------------------------------------------

            st.divider()
            st.subheader("📌 Deployment Log Summary")

            log_col1, log_col2, log_col3, log_col4 = st.columns(4)

            log_col1.metric(
                "Total Lines",
                parsed.get("total_lines", 0)
            )

            log_col2.metric(
                "Errors",
                parsed.get(
                    "error_count",
                    len(parsed.get("errors", []))
                )
            )

            log_col3.metric(
                "Warnings",
                parsed.get(
                    "warning_count",
                    len(parsed.get("warnings", []))
                )
            )

            log_col4.metric(
                "Info Messages",
                len(parsed.get("info", []))
            )

            # DISPLAY ERRORS

            with st.expander("🔴 View Errors"):
                st.write(parsed.get("errors", []))

            # DISPLAY WARNINGS

            with st.expander("🟡 View Warnings"):
                st.write(parsed.get("warnings", []))

            # DISPLAY INFORMATION MESSAGES

            with st.expander("🔵 View Info Messages"):
                st.write(parsed.get("info", []))

            # --------------------------------------------------
            # AI DEPLOYMENT ANALYSIS
            # --------------------------------------------------

            st.divider()
            st.subheader("🤖 AI Deployment Analysis")

            st.markdown(analysis)

            # --------------------------------------------------
            # PREVIOUS DEPLOYMENT MEMORIES
            # --------------------------------------------------

            with st.expander("🧠 Previous Deployment Memories"):

                if memories:
                    st.write(memories)

                else:
                    st.info(
                        "No matching previous deployment memories found."
                    )

            # --------------------------------------------------
            # SAVE RESULT IN SESSION STATE
            # --------------------------------------------------

            st.session_state["last_result"] = {
                "memory": memory,
                "context": context,
                "parsed": parsed,
                "risk": risk
            }

            st.success(
                "Deployment analysis completed successfully!"
            )

        except ImportError as e:

            st.error(
                f"Required module is missing: {e}"
            )

        except Exception as e:

            st.error(
                f"Analysis error: {e}"
            )

else:

    st.info(
        "Please upload a deployment log file to begin analysis."
    )

# --------------------------------------------------
# RECORD ACTUAL DEPLOYMENT OUTCOME
# --------------------------------------------------

if "last_result" in st.session_state:

    st.divider()
    st.subheader("📝 Record Actual Deployment Outcome")

    st.write(
        "After deployment, record the actual result. "
        "This experience will be saved for future reference."
    )

    outcome = st.selectbox(
        "Actual deployment outcome",
        [
            "Success",
            "Failure",
            "Rolled back",
            "Not deployed"
        ],
        key="actual_outcome"
    )

    root_cause = st.text_area(
        "Confirmed root cause",
        key="root_cause"
    )

    resolution = st.text_area(
        "Resolution",
        key="resolution"
    )

    if st.button("💾 Save Experience to Hindsight"):

        try:

            result = st.session_state["last_result"]

            # PREPARE EXPERIENCE FOR HINDSIGHT

            content = (
                f"Service: {result['context']['service']}. "
                f"Version: {result['context']['version']}. "
                f"Environment: {result['context']['environment']}. "
                f"Changes: {result['context']['changes']}. "
                f"Errors: {result['parsed']['errors']}. "
                f"Warnings: {result['parsed']['warnings']}. "
                f"Predicted Risk: {result['risk']['score']}/100. "
                f"Predicted Outcome: {result['risk']['predicted_status']}. "
                f"Actual Outcome: {outcome}. "
                f"Root cause: {root_cause}. "
                f"Resolution: {resolution}."
            )

            # SAVE EXPERIENCE

            result["memory"].retain(content)

            st.success(
                "Deployment experience saved successfully!"
            )

            # --------------------------------------------------
            # PREDICTED VS ACTUAL OUTCOME COMPARISON
            # --------------------------------------------------

            st.divider()
            st.subheader("📊 Predicted vs Actual Outcome")

            predicted = result["risk"]["predicted_status"]

            if outcome in ["Success", "Failure"]:

                compare_col1, compare_col2 = st.columns(2)

                compare_col1.metric(
                    "ML Predicted Outcome",
                    predicted
                )

                compare_col2.metric(
                    "Actual Deployment Outcome",
                    outcome
                )

                if predicted == outcome:

                    st.success(
                        "Prediction matched the actual outcome!"
                    )

                else:

                    st.warning(
                        "Prediction did not match the actual outcome."
                    )

            else:

                st.info(
                    "Outcome comparison is not available for "
                    "Rolled back or Not deployed."
                )

        except Exception as e:

            st.error(
                f"Memory saving error: {e}"
            )

# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "DeployWise AI is a human-supervised decision-support "
    "prototype. Its ML model currently uses synthetic demo data "
    "and its predictions are not validated for real deployments. "
    "It does not automatically deploy or rollback."
)
