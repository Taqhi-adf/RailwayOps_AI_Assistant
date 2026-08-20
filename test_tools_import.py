# ============================================================
# Tool Import Tests
# ============================================================


def test_tools_loading():

    from app.tools.railway_tools import (
        search_railway_knowledge,
        get_open_incidents,
    )

    from app.tools.sql_tool import (
        execute_natural_language_sql,
    )

    assert (
        search_railway_knowledge.name
        == "search_railway_knowledge"
    )

    assert (
        get_open_incidents.name
        == "get_open_incidents"
    )

    assert (
        execute_natural_language_sql.name
        == "execute_natural_language_sql"
    )