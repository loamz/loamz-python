from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.problem import Problem
from ...models.session_change import SessionChange
from ...types import Response


def _get_kwargs(
    ws: str,
    id: str,
    *,
    body: SessionChange,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/api/v1/workspaces/{ws}/sessions/{id}".format(
            ws=quote(str(ws), safe=""),
            id=quote(str(id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | Problem | None:
    if response.status_code == 204:
        response_204 = cast(Any, None)
        return response_204

    if response.status_code == 400:
        response_400 = Problem.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = Problem.from_dict(response.json())

        return response_401

    if response.status_code == 404:
        response_404 = Problem.from_dict(response.json())

        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Any | Problem]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    ws: str,
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: SessionChange,
) -> Response[Any | Problem]:
    """Rename a conversation, or change an always-on agent: its name, audience, and whether it is switched
    on.

     An always-on agent is changed by its owner and the admins. When anyone but an admin changes who may
    reach it, its tools are taken back until an admin allows them again.

    Args:
        ws (str):
        id (str):
        body (SessionChange): What to change; what is left out stays. A conversation has only a
            title.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Problem]
    """

    kwargs = _get_kwargs(
        ws=ws,
        id=id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    ws: str,
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: SessionChange,
) -> Any | Problem | None:
    """Rename a conversation, or change an always-on agent: its name, audience, and whether it is switched
    on.

     An always-on agent is changed by its owner and the admins. When anyone but an admin changes who may
    reach it, its tools are taken back until an admin allows them again.

    Args:
        ws (str):
        id (str):
        body (SessionChange): What to change; what is left out stays. A conversation has only a
            title.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Problem
    """

    return sync_detailed(
        ws=ws,
        id=id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    ws: str,
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: SessionChange,
) -> Response[Any | Problem]:
    """Rename a conversation, or change an always-on agent: its name, audience, and whether it is switched
    on.

     An always-on agent is changed by its owner and the admins. When anyone but an admin changes who may
    reach it, its tools are taken back until an admin allows them again.

    Args:
        ws (str):
        id (str):
        body (SessionChange): What to change; what is left out stays. A conversation has only a
            title.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Problem]
    """

    kwargs = _get_kwargs(
        ws=ws,
        id=id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    ws: str,
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: SessionChange,
) -> Any | Problem | None:
    """Rename a conversation, or change an always-on agent: its name, audience, and whether it is switched
    on.

     An always-on agent is changed by its owner and the admins. When anyone but an admin changes who may
    reach it, its tools are taken back until an admin allows them again.

    Args:
        ws (str):
        id (str):
        body (SessionChange): What to change; what is left out stays. A conversation has only a
            title.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Problem
    """

    return (
        await asyncio_detailed(
            ws=ws,
            id=id,
            client=client,
            body=body,
        )
    ).parsed
