
import streamlit as st
import plotly.graph_objects as go


def render_impact_map(service, risk_level):

    st.subheader("🔗 Downstream Impact Analysis")

    st.caption(
        "Identify services that may be affected "
        "if this deployment fails."
    )

    dependency_input = st.text_area(
        "Dependent Services",
        placeholder="order-service, checkout-service, billing-service",
        help="Enter services that depend on the deployed service.",
        key="dependent_services"
    )

    dependencies = list(dict.fromkeys(
        name.strip()
        for name in dependency_input.split(",")
        if name.strip()
        and name.strip().lower() != service.lower()
    ))

    if not dependencies:
        st.info(
            "Enter dependent service names separated by commas "
            "to generate the impact map."
        )
        return

    col1, col2 = st.columns(2)

    col1.metric(
        "Potentially Affected Services",
        len(dependencies)
    )

    col2.metric(
        "Deployment Risk",
        risk_level
    )

    risk_colors = {
        "High": "#EF4444",
        "Medium": "#EAB308",
        "Low": "#22C55E"
    }

    source_color = risk_colors.get(
        risk_level, "#38BDF8"
    )

    fig = go.Figure()

    count = len(dependencies)

    source_x = (count - 1) / 2

    for i in range(count):

        fig.add_trace(go.Scatter(
            x=[source_x, i],
            y=[2, 0],
            mode="lines",
            line=dict(
                color="#64748B",
                width=2
            ),
            hoverinfo="skip",
            showlegend=False
        ))

    fig.add_trace(go.Scatter(
        x=[source_x],
        y=[2],
        mode="markers+text",
        text=[service],
        textposition="top center",
        marker=dict(
            size=45,
            color=source_color
        ),
        hovertext=[
            f"Deployment risk: {risk_level}"
        ],
        hoverinfo="text",
        showlegend=False
    ))

    fig.add_trace(go.Scatter(
        x=list(range(count)),
        y=[0] * count,
        mode="markers+text",
        text=dependencies,
        textposition="bottom center",
        marker=dict(
            size=35,
            color="#F59E0B"
        ),
        hovertext=[
            f"{name}: Potential downstream impact"
            for name in dependencies
        ],
        hoverinfo="text",
        showlegend=False
    ))

    fig.update_layout(
        height=400,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(
            color="#F1F5F9",
            size=13
        ),
        xaxis=dict(
            visible=False,
            range=[-0.7, max(count - 1, 0) + 0.7]
        ),
        yaxis=dict(
            visible=False,
            range=[-0.8, 2.8]
        ),
        margin=dict(
            l=20,
            r=20,
            t=30,
            b=30
        )
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
        key="downstream_impact_graph"
        )

    if risk_level == "High":
        st.warning(
            "High-risk deployment. Review dependent "
            "services before proceeding."
        )

    st.markdown("#### Potentially affected services")

    for name in dependencies:
        st.write(f"🔸 {name}")

    st.caption(
        "Source: Manually entered direct dependencies. "
        "Potential impact only, not confirmed service failures."
    )
