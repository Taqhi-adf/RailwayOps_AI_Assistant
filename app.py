# ============================================================
# RailwayOps AI Assistant
# Streamlit Application
# ============================================================

import os
import sys

# Ensure project root is in PYTHONPATH
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import pandas as pd
import plotly.express as px
import streamlit as st
from langchain_core.messages import (
    HumanMessage,
    AIMessage,
)

from app.graph import build_workflow
from app.config import Config
from app.db.connection import (
    execute_read_query,
    test_database_connection,
)

# ============================================================
# Page configuration
# ============================================================

st.set_page_config(
    page_title="RailwayOps AI",
    page_icon="🚆",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ============================================================
# CSS
# ============================================================

st.markdown(
    """
    <style>

    .main-title {
        font-size: 38px;
        font-weight: 700;
    }

    .sub-title {
        color: #777;
        font-size: 18px;
    }

    </style>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# Header
# ============================================================

st.markdown(
    '<div class="main-title">🚆 RailwayOps AI</div>',
    unsafe_allow_html=True,
)

st.markdown(
    '<div class="sub-title">'
    'Local LLM + LangGraph + RAG + MS SQL Server'
    '</div>',
    unsafe_allow_html=True,
)


# ============================================================
# Sidebar
# ============================================================

st.sidebar.title(
    "🚆 RailwayOps AI"
)

st.sidebar.caption(
    "Enterprise Railway Operations Assistant"
)

page = st.sidebar.radio(
    "Navigation",
    [
        "Operations Dashboard",
        "AI Operations Assistant",
        "System Health",
    ],
)


st.sidebar.markdown("---")

st.sidebar.info(
    f"""
Local LLM:
{Config.OLLAMA_MODEL}

Embeddings:
{Config.OLLAMA_EMBEDDING_MODEL}

Database:
{Config.MSSQL_DATABASE}
"""
)


# ============================================================
# Load graph
# ============================================================

@st.cache_resource
def get_compiled_agent():
    return build_workflow()


try:
    app_graph = get_compiled_agent()
except Exception as exc:
    app_graph = None
    st.error(
        f"Unable to initialize AI agent: {exc}"
    )


# ============================================================
# Dashboard
# ============================================================

if page == "Operations Dashboard":

    st.header(
        "📊 Railway Operations Dashboard"
    )

    # --------------------------------------------------------
    # KPIs
    # --------------------------------------------------------

    try:
        incidents = execute_read_query(
            """
            SELECT COUNT(*) AS cnt
            FROM incidents
            WHERE status <> 'CLOSED'
            """
        )[0]["cnt"]

        trains = execute_read_query(
            """
            SELECT COUNT(*) AS cnt
            FROM trains
            """
        )[0]["cnt"]

        runs = execute_read_query(
            """
            SELECT COUNT(*) AS cnt
            FROM train_runs
            """
        )[0]["cnt"]

        avg_delay = execute_read_query(
            """
            SELECT
                AVG(
                    CAST(
                        DATEDIFF(
                            MINUTE,
                            scheduled_arrival,
                            actual_arrival
                        ) AS FLOAT
                    )
                ) AS avg_delay
            FROM train_runs
            WHERE scheduled_arrival IS NOT NULL
              AND actual_arrival IS NOT NULL
            """
        )[0]["avg_delay"]

        avg_delay = (
            round(float(avg_delay), 1)
            if avg_delay is not None
            else 0
        )

        c1, c2, c3, c4 = st.columns(4)

        c1.metric(
            "🚆 Trains",
            trains
        )

        c2.metric(
            "📍 Train Runs",
            runs
        )

        c3.metric(
            "⏱ Avg Arrival Delay",
            f"{avg_delay} min"
        )

        c4.metric(
            "🚨 Active Incidents",
            incidents
        )

    except Exception as exc:
        st.warning(
            "Could not load live dashboard metrics."
        )
        st.caption(
            str(exc)
        )

    st.markdown("---")

    # --------------------------------------------------------
    # Delay by station
    # --------------------------------------------------------

    st.subheader(
        "📈 Average Arrival Delay by Station"
    )

    try:
        delay_data = execute_read_query(
            """
            SELECT
                s.station_code AS Station,
                s.station_name AS StationName,
                AVG(
                    CAST(
                        DATEDIFF(
                            MINUTE,
                            tr.scheduled_arrival,
                            tr.actual_arrival
                        ) AS FLOAT
                    )
                ) AS AverageDelay
            FROM train_runs tr
            INNER JOIN stations s
                ON tr.station_id = s.station_id
            WHERE
                tr.scheduled_arrival IS NOT NULL
                AND tr.actual_arrival IS NOT NULL
            GROUP BY
                s.station_code,
                s.station_name
            ORDER BY
                AverageDelay DESC
            """
        )

        if delay_data:
            chart_data = pd.DataFrame(
                delay_data
            )

            chart_data[
                "Station"
            ] = (
                chart_data["Station"]
                + " - "
                + chart_data["StationName"]
            )

            fig = px.bar(
                chart_data,
                x="Station",
                y="AverageDelay",
                title="Average Arrival Delay",
                labels={
                    "AverageDelay":
                        "Delay (minutes)"
                },
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        else:
            st.info(
                "No delay data available."
            )

    except Exception as exc:
        st.info(
            f"Chart unavailable: {exc}"
        )


# ============================================================
# AI Assistant
# ============================================================

elif page == "AI Operations Assistant":

    st.header(
        "💬 AI Operations Assistant"
    )

    st.caption(
        "Ask questions about railway operations, "
        "incidents, delays and SOPs."
    )

    if "messages" not in st.session_state:
        st.session_state.messages = []

    # --------------------------------------------------------
    # Chat history
    # --------------------------------------------------------

    for message in st.session_state.messages:
        if isinstance(
            message,
            HumanMessage
        ):
            role = "user"
        else:
            role = "assistant"

        with st.chat_message(role):
            st.markdown(
                message.content
            )

    # --------------------------------------------------------
    # User input
    # --------------------------------------------------------

    user_input = st.chat_input(
        "Example: Which trains had the highest arrival delay?"
    )

    if user_input:
        human_message = HumanMessage(
            content=user_input
        )

        st.session_state.messages.append(
            human_message
        )

        with st.chat_message("user"):
            st.markdown(
                user_input
            )

        with st.chat_message("assistant"):
            if app_graph is None:
                st.error(
                    "AI agent is not initialized."
                )
            else:
                with st.spinner(
                    "Analyzing railway operations..."
                ):
                    try:
                        result = app_graph.invoke(
                            {
                                "messages":
                                    st.session_state.messages
                            }
                        )

                        final_message = (
                            result["messages"][-1]
                        )

                        answer = (
                            final_message.content
                        )

                        if not isinstance(
                            answer,
                            str
                        ):
                            answer = str(
                                answer
                            )

                        st.markdown(
                            answer
                        )

                        st.session_state.messages.append(
                            AIMessage(
                                content=answer
                            )
                        )

                    except Exception as exc:
                        st.error(
                            f"Agent error: {exc}"
                        )


# ============================================================
# System Health
# ============================================================

elif page == "System Health":

    st.header(
        "⚙️ System Health"
    )

    col1, col2, col3 = st.columns(3)

    # --------------------------------------------------------
    # Ollama
    # --------------------------------------------------------

    with col1:
        st.subheader(
            "🤖 Ollama"
        )

        try:
            from app.llm import get_llm

            llm = get_llm()

            response = llm.invoke(
                "Reply only with: OK"
            )

            if response:
                st.success(
                    "OLLAMA CONNECTED"
                )
                st.caption(
                    Config.OLLAMA_MODEL
                )

        except Exception as exc:
            st.error(
                "OLLAMA DISCONNECTED"
            )
            st.caption(
                str(exc)
            )

    # --------------------------------------------------------
    # SQL Server
    # --------------------------------------------------------

    with col2:
        st.subheader(
            "🗄️ MS SQL Server"
        )

        db_status = (
            test_database_connection()
        )

        if db_status["connected"]:
            st.success(
                "DATABASE CONNECTED"
            )
        else:
            st.error(
                "DATABASE DISCONNECTED"
            )
            st.caption(
                db_status.get(
                    "error",
                    "Unknown error"
                )
            )

    # --------------------------------------------------------
    # FAISS
    # --------------------------------------------------------

    with col3:
        st.subheader(
            "📚 FAISS RAG"
        )

        faiss_exists = os.path.exists(Config.FAISS_INDEX_PATH) or os.path.exists(
            os.path.join(Config.FAISS_INDEX_PATH, "index.faiss")
        )

        if faiss_exists:
            st.success(
                "FAISS INDEX AVAILABLE"
            )
        else:
            st.warning(
                "FAISS INDEX NOT FOUND"
            )
            st.caption(
                "Run: python scripts/ingest_docs.py"
            )

    st.markdown("---")

    st.subheader(
        "System Configuration"
    )

    config_data = {
        "LLM": Config.OLLAMA_MODEL,
        "Embedding": Config.OLLAMA_EMBEDDING_MODEL,
        "Ollama": Config.OLLAMA_BASE_URL,
        "Database": Config.MSSQL_DATABASE,
        "RAG": Config.FAISS_INDEX_PATH,
    }

    st.json(
        config_data
    )