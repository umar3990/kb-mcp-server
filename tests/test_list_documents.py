from unittest.mock import patch

import server


@patch("server.get_connection")
def test_returns_documents_scoped_to_configured_organization(mock_get_connection, make_mock_connection):
    connection, cursor = make_mock_connection(
        rows=[(1, "Support FAQ", 3), (2, "Employee Handbook", 7)]
    )
    mock_get_connection.return_value = connection

    results = server.list_documents()

    assert results == [
        {"id": 1, "title": "Support FAQ", "chunk_count": 3},
        {"id": 2, "title": "Employee Handbook", "chunk_count": 7},
    ]

    executed_sql, params = cursor.execute.call_args[0]
    assert "documents.organization_id = %s" in executed_sql
    assert "documents.status = 'completed'" in executed_sql
    assert params == (server.ORGANIZATION_ID,)


@patch("server.get_connection")
def test_returns_empty_list_when_no_documents_are_ready(mock_get_connection, make_mock_connection):
    connection, _cursor = make_mock_connection(rows=[])
    mock_get_connection.return_value = connection

    assert server.list_documents() == []
