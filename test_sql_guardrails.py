# ============================================================
# SQL Guardrail Tests
# ============================================================

from app.tools.sql_tool import validate_sql_query


def test_valid_select():

    assert validate_sql_query(
        "SELECT * FROM trains"
    ) is True


def test_valid_cte():

    assert validate_sql_query(
        """
        WITH cte AS (
            SELECT train_id
            FROM trains
        )
        SELECT *
        FROM cte
        """
    ) is True


def test_valid_join():

    assert validate_sql_query(
        """
        SELECT
            t.train_number,
            t.train_name,
            s.station_name
        FROM trains t
        INNER JOIN train_runs r
            ON t.train_id = r.train_id
        INNER JOIN stations s
            ON s.station_id = r.station_id
        """
    ) is True


def test_drop_blocked():

    assert validate_sql_query(
        "DROP TABLE trains"
    ) is False


def test_delete_blocked():

    assert validate_sql_query(
        "DELETE FROM incidents"
    ) is False


def test_update_blocked():

    assert validate_sql_query(
        "UPDATE trains SET train_name = 'Hacked'"
    ) is False


def test_insert_blocked():

    assert validate_sql_query(
        "INSERT INTO stations VALUES ('X', 'Y', 'Z', 'W')"
    ) is False


def test_exec_blocked():

    assert validate_sql_query(
        "EXEC sp_executesql 'SELECT 1'"
    ) is False


def test_select_into_blocked():

    assert validate_sql_query(
        "SELECT * INTO hacked_table FROM trains"
    ) is False


def test_comments_blocked():

    assert validate_sql_query(
        "SELECT * FROM trains -- malicious"
    ) is False


def test_multiple_statements_blocked():

    assert validate_sql_query(
        "SELECT * FROM trains; DELETE FROM trains"
    ) is False


def test_use_database_blocked():

    assert validate_sql_query(
        "USE RailwayAI"
    ) is False


def test_xp_command_blocked():

    assert validate_sql_query(
        "SELECT xp_cmdshell('dir')"
    ) is False