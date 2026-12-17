
import streamlit as st
import plotly.graph_objects as go
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from risk_prediction import calculate_risk
from frontend.impact_map import render_impact_map
from log_processor import process_logs
from ai_analysis import analyze_deployment as run_ai_analysis
from hindsight_memory import retain_failure

def render_dashboard():

    st.markdown("# 🛡️ DeployWise AI")
    st.markdown("### Intelligent DevOps Pipeline Agent")
    st.caption("Remember failures. Predict risks. Deploy smarter.")

    with st.sidebar:
        st.title("DeployWise AI")
        st.divider()

        st.markdown("### Navigation")
        st.write("📊 Deployment Dashboard")
        st.write("🧠 Hindsight Memory")
        st.write("🔍 Risk Intelligence")
        st.write("🔗 Impact Analysis")

        st.divider()
        st.caption("AI-Powered DevOps Intelligence")

    st.divider()

    st.header("🚀 Deployment Information")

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
            placeholder="Describe deployment changes..."
        )

        uploaded_file = st.file_uploader(
            "Upload Deployment Logs",
            type=["txt", "log"]
        )

        submitted = st.form_submit_button(
            "🔍 Analyze Deployment Risk",
            use_container_width=True,
            type="primary"
        )

    if submitted:

        if not service.strip() or not version.strip():
            st.error("Enter service name and version.")
            return None

        if uploaded_file is None:
            st.error("Please upload a deployment log.")
            return None

        log_text = uploaded_file.getvalue().decode(
            "utf-8", errors="replace"
        )

        if not log_text.strip():
            st.error("Uploaded file is empty.")
            return None

        return {
            "service": service,
            "version": version,
            "environment": environment,
            "changes": changes,
            "log_text": log_text
        }

    return None


def display_result(
    parsed,
    risk,
    recommendations=None,
    service="Unknown Service"
):

    st.divider()
    st.header("📊 Deployment Risk Intelligence")

    score = risk["score"]
    level = risk["level"]

    colors = {
        "High": "#EF4444",
        "Medium": "#EAB308",
        "Low": "#22C55E"
    }

    color = colors.get(level, "#38BDF8")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Risk Score", f"{score}/100")
    col2.metric("Risk Level", level)
    col3.metric("Errors", parsed["error_count"])
    col4.metric("Warnings", parsed["warning_count"])

    if level == "High":
        st.error("🚨 HIGH RISK — Review before deployment.")

    elif level == "Medium":
        st.warning("⚠️ MEDIUM RISK — Additional checks required.")

    else:
        st.success("LOW RISK — No major risk signals detected.")

    left, right = st.columns(2)

    with left:

        st.subheader("Deployment Risk Gauge")

        fig = go.Figure(
            go.Indicator(
                mode="gauge+number",
                value=score,
                number={
                    "suffix": "/100",
                    "font": {"color": color}
                },
                gauge={
                    "axis": {"range": [0, 100]},
                    "bar": {"color": color},
                    "bgcolor": "#151E30",
                    "borderwidth": 0,
                    "steps": [
                        {
                            "range": [0, 30],
                            "color": "#14532D"
                        },
                        {
                            "range": [30, 60],
                            "color": "#713F12"
                        },
                        {
                            "range": [60, 100],
                            "color": "#7F1D1D"
                        }
                    ]
                }
            )
        )

        fig.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            font={"color": "#F1F5F9"},
            height=300,
            margin=dict(l=25, r=25, t=25, b=25)
        )

        st.plotly_chart(
            fig,
            use_container_width=True,
            key="risk_chart"
        )

    with right:

        st.subheader("⚠️ Identified Risk Factors")

        if risk["reasons"]:
            for reason in risk["reasons"]:
                st.warning(reason)
        else:
            st.success("No significant risk factors detected.")

    st.divider()

    st.subheader("🧠 Hindsight Memory Intelligence")

    st.metric(
        "Relevant Historical Failures",
        risk["similar_memory_count"]
    )

    st.caption(
        "Historical failure analysis requires Hindsight integration."
    )

    st.divider()

    st.subheader("🔗 Impact Analysis")

    render_impact_map(service, level)

    st.divider()

    st.subheader("💡 Recommended Actions")

    if recommendations:
        st.write(recommendations)

    else:
        st.write("1. Review deployment error logs.")
        st.write("2. Verify infrastructure changes.")
        st.write("3. Check affected service health.")
        st.write("4. Validate the deployment before production.")

    st.caption(
        "Prototype risk score, not a statistical failure probability."
    )


def render_feedback():

    st.divider()
    st.subheader("📝 Deployment Outcome Feedback")

    with st.form("feedback_form"):

        outcome = st.selectbox(
            "Actual Deployment Outcome",
            ["Success", "Failure", "Rolled Back"]
        )

        root_cause = st.text_area(
            "Actual Root Cause"
        )

        resolution = st.text_area(
            "Resolution / Fix Applied"
        )

        submitted = st.form_submit_button(
            "Submit Deployment Feedback"
        )

    if submitted:

        feedback = {
            "outcome": outcome,
            "root_cause": root_cause,
            "resolution": resolution
        }

        st.session_state["preview_feedback"] = feedback

        st.info(
            "Feedback captured locally. "
            "Hindsight storage is not connected yet."
        )

        return feedback

    return None


if __name__ == "__main__":

    st.set_page_config(
        page_title="DeployWise AI",
        page_icon="🛡️",
        layout="wide"
    )

    data = render_dashboard()
    if data:

        parsed_logs = process_logs(data["log_text"])

        parsed = {
            "error_count": len(parsed_logs["errors"]),
            "warning_count": len(parsed_logs["warnings"]),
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

        st.session_state["analysis"] = {
            "data": data,
            "parsed": parsed,
            "risk": risk
        }

    if "analysis" in st.session_state:

        result = st.session_state["analysis"]

        st.success("Deployment analysis completed!")

        # Display dashboard only once
        display_result(
            result["parsed"],
            result["risk"],
            service=result["data"]["service"]
        )

        with st.expander("📄 View Deployment Logs"):
            st.code(
                result["data"]["log_text"],
                language="text"
            )

        render_feedback()
