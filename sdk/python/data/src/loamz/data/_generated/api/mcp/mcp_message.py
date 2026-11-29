from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.mcp_message import McpMessage
from ...models.mcp_reply import McpReply
from ...models.problem import Problem
from ...types import UNSET, Response, Unset


def _get_kwargs(
    ws: str,
    *,
    body: McpMessage,
    mcp_session_id: None | str | Unset = UNSET,
    mcp_protocol_version: None | str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(mcp_session_id, Unset):
        headers["Mcp-Session-Id"] = mcp_session_id

    if not isinstance(mcp_protocol_version, Unset):
        headers["MCP-Protocol-Version"] = mcp_protocol_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspaces/{ws}/mcp".format(
            ws=quote(str(ws), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | McpReply | Problem | None:
    if response.status_code == 200:
        response_200 = McpReply.from_dict(response.json())

        return response_200

    if response.status_code == 202:
        response_202 = cast(Any, None)
        return response_202

    if response.status_code == 401:
        response_401 = Problem.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    if response.status_code == 404:
        response_404 = Problem.from_dict(response.json())

        return response_404

    if response.status_code == 413:
        response_413 = cast(Any, None)
        return response_413

    if response.status_code == 429:
        response_429 = Problem.from_dict(response.json())

        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Any | McpReply | Problem]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    ws: str,
    *,
    client: AuthenticatedClient | Client,
    body: McpMessage,
    mcp_session_id: None | str | Unset = UNSET,
    mcp_protocol_version: None | str | Unset = UNSET,
) -> Response[Any | McpReply | Problem]:
    """Send an MCP message.

    Args:
        ws (str):
        mcp_session_id (None | str | Unset):
        mcp_protocol_version (None | str | Unset):
        body (McpMessage): An MCP request or notification using JSON-RPC 2.0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | McpReply | Problem]
    """

    kwargs = _get_kwargs(
        ws=ws,
        body=body,
        mcp_session_id=mcp_session_id,
        mcp_protocol_version=mcp_protocol_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    ws: str,
    *,
    client: AuthenticatedClient | Client,
    body: McpMessage,
    mcp_session_id: None | str | Unset = UNSET,
    mcp_protocol_version: None | str | Unset = UNSET,
) -> Any | McpReply | Problem | None:
    """Send an MCP message.

    Args:
        ws (str):
        mcp_session_id (None | str | Unset):
        mcp_protocol_version (None | str | Unset):
        body (McpMessage): An MCP request or notification using JSON-RPC 2.0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | McpReply | Problem
    """

    return sync_detailed(
        ws=ws,
        client=client,
        body=body,
        mcp_session_id=mcp_session_id,
        mcp_protocol_version=mcp_protocol_version,
    ).parsed


async def asyncio_detailed(
    ws: str,
    *,
    client: AuthenticatedClient | Client,
    body: McpMessage,
    mcp_session_id: None | str | Unset = UNSET,
    mcp_protocol_version: None | str | Unset = UNSET,
) -> Response[Any | McpReply | Problem]:
    """Send an MCP message.

    Args:
        ws (str):
        mcp_session_id (None | str | Unset):
        mcp_protocol_version (None | str | Unset):
        body (McpMessage): An MCP request or notification using JSON-RPC 2.0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | McpReply | Problem]
    """

    kwargs = _get_kwargs(
        ws=ws,
        body=body,
        mcp_session_id=mcp_session_id,
        mcp_protocol_version=mcp_protocol_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    ws: str,
    *,
    client: AuthenticatedClient | Client,
    body: McpMessage,
    mcp_session_id: None | str | Unset = UNSET,
    mcp_protocol_version: None | str | Unset = UNSET,
) -> Any | McpReply | Problem | None:
    """Send an MCP message.

    Args:
        ws (str):
        mcp_session_id (None | str | Unset):
        mcp_protocol_version (None | str | Unset):
        body (McpMessage): An MCP request or notification using JSON-RPC 2.0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | McpReply | Problem
    """

    return (
        await asyncio_detailed(
            ws=ws,
            client=client,
            body=body,
            mcp_session_id=mcp_session_id,
            mcp_protocol_version=mcp_protocol_version,
        )
    ).parsed
