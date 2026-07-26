from unittest.mock import patch

import server


@patch("server.get_connection")
@patch("server.embed")
def test_returns_matching_chunks_scoped_to_configured_organization(
    mock_embed, mock_get_connection, make_mock_connection
):
    mock_embed.return_value = [0.1, 0.2, 0.3]
    connection, cursor = make_mock_connection(
        rows=[("refunds are available within 30 days", "Support FAQ", 0.87)]
    )
    mock_get_connection.return_value = connection

    results = server.search_knowledge_base(query="refund policy", limit=5)

    assert results == [
        {"content": "refunds are available within 30 days", "source": "Support FAQ", "score": 0.87}
    ]

    executed_sql, params = cursor.execute.call_args[0]
    assert "chunks.organization_id = %s" in executed_sql
    assert server.ORGANIZATION_ID in params


@patch("server.get_connection")
@patch("server.embed")
def test_limit_is_clamped_to_max(mock_embed, mock_get_connection, make_mock_connection):
    mock_embed.return_value = [0.1, 0.2, 0.3]
    connection, cursor = make_mock_connection(rows=[])
    mock_get_connection.return_value = connection

    server.search_knowledge_base(query="anything", limit=10_000)

    _, params = cursor.execute.call_args[0]
    assert params[-1] == server.MAX_LIMIT


@patch("server.get_connection")
@patch("server.embed")
def test_query_is_embedded_before_searching(mock_embed, mock_get_connection, make_mock_connection):
    mock_embed.return_value = [0.4, 0.5, 0.6]
    connection, _cursor = make_mock_connection(rows=[])
    mock_get_connection.return_value = connection

    server.search_knowledge_base(query="what are your support hours", limit=5)

    mock_embed.assert_called_once_with("what are your support hours")
