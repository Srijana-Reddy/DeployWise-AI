
import streamlit as st
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from risk_prediction import calculate_risk


def render_dashboard():
    st.set_page_config(
        page_title="DeployWise AI",
        page_icon="🚀",
        layout="wide"
    )

    st.title("🚀 DeployWise AI")
    st.subheader("Intelligent DevOps Pipeline Agent")

    st.caption(
        "Remember failures. Predict risks. Deploy smarter."
    )

    st.divider()

    with st.sidebar:
        st.header("DeployWise AI")
        st.info("AI-Powered Deployment Risk Analysis")
        st.write("Powered by Hindsight Memory")

    st.header("Deployment Information")

    with st.form("deployment_form"):
        col1, col2 = st.columns(2)

        with col1:
            service = st.text_input(
                "Service Name",
                placeholder="payment-service"
            )

        with col2:
            version = st.text_input(
                "Deployment Version",
                placeholder="v2.1.0"
            )

        environment = st.selectbox(
            "Environment",
            ["Development", "Staging", "Production"]
        )

        changes = st.text_area(
            "Infrastructure Changes",
            placeholder="Describe the deployment changes..."
        )

        uploaded_file = st.file_uploader(
            "Upload Deployment Logs",
            type=["txt", "log"]
        )

        submitted = st.form_submit_button(
            "Analyze Deployment Risk",
            use_container_width=True
        )

    if submitted:
        if not service.strip() or not version.strip():
            st.error("Please enter service name and version.")
            return None

        if uploaded_file is None:
            st.error("Please upload a deployment log file.")
            return None

        log_text = uploaded_file.getvalue().decode(
            "utf-8", errors="replace"
        )

        if not log_text.strip():
            st.error("The uploaded log file is empty.")
            return None

        st.success("Deployment information received!")

        return {
            "service": service,
            "version": version,
            "environment": environment,
            "changes": changes,
            "log_text": log_text
        }

    return None

def display_result(parsed, risk, recommendations=None):

    st.divider()
    st.header("Deployment Risk Assessment")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Risk Score", f"{risk['score']}/100")
    col2.metric("Risk Level", risk["level"])
    col3.metric("Errors", parsed["error_count"])
    col4.metric("Warnings", parsed["warning_count"])

    st.progress(risk["score"] / 100)

    if risk["level"] == "High":
        st.error("HIGH RISK - Review before deployment")

    elif risk["level"] == "Medium":
        st.warning("MEDIUM RISK - Additional checks required")

    else:
        st.success("LOW RISK - No major risk signals detected")

    st.subheader("Identified Risk Factors")

    if risk["reasons"]:
        for reason in risk["reasons"]:
            st.write("•", reason)
    else:
        st.write("No significant risk factors detected.")

    st.subheader("Historical Failure Memory")

    st.metric(
        "Relevant Past Failures",
        risk["similar_memory_count"]
    )

    st.subheader("Recommended Actions")

    if recommendations:
        st.write(recommendations)
    else:
        st.info("Review deployment logs and verify infrastructure changes.")

    st.caption(
        "Prototype risk score, not a statistical failure probability."
    )


if __name__ == "__main__":

    data = render_dashboard()

    if data:

        lines = data["log_text"].lower().splitlines()

        parsed = {
            "error_count": sum(
                1 for line in lines if "error" in line
            ),
            "warning_count": sum(
                1 for line in lines if "warning" in line
            ),
            "deployment_failed_signal": any(
                keyword in data["log_text"].lower()
                for keyword in [
                    "deployment failed",
                    "rolled back",
                    "health check failed",
                    "build failed"
                ]
            )
        }

        risk = calculate_risk(
            parsed,
            [],
            data["changes"]
        )

        display_result(parsed, risk)

        with st.expander("View Uploaded Deployment Logs"):
            st.code(data["log_text"], language="text")




