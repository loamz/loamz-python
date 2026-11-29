from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.problem import Problem
from ...models.section import Section
from ...types import UNSET, Response


def _get_kwargs(
    ws: str,
    id: str,
    *,
    path: str,
    node_id: str,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["path"] = path

    params["node_id"] = node_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/workspaces/{ws}/knowledge/{id}/section".format(
            ws=quote(str(ws), safe=""),
            id=quote(str(id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Problem | Section | None:
    if response.status_code == 200:
        response_200 = Section.from_dict(response.json())

        return response_200

    if response.status_code == 404:
        response_404 = Problem.from_dict(response.json())

        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Problem | Section]:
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
    path: str,
    node_id: str,
) -> Response[Problem | Section]:
    """Read one section of a knowledge base

    Args:
        ws (str):
        id (str):
        path (str):
        node_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | Section]
    """

    kwargs = _get_kwargs(
        ws=ws,
        id=id,
        path=path,
        node_id=node_id,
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
    path: str,
    node_id: str,
) -> Problem | Section | None:
    """Read one section of a knowledge base

    Args:
        ws (str):
        id (str):
        path (str):
        node_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | Section
    """

    return sync_detailed(
        ws=ws,
        id=id,
        client=client,
        path=path,
        node_id=node_id,
    ).parsed


async def asyncio_detailed(
    ws: str,
    id: str,
    *,
    client: AuthenticatedClient | Client,
    path: str,
    node_id: str,
) -> Response[Problem | Section]:
    """Read one section of a knowledge base

    Args:
        ws (str):
        id (str):
        path (str):
        node_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | Section]
    """

    kwargs = _get_kwargs(
        ws=ws,
        id=id,
        path=path,
        node_id=node_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    ws: str,
    id: str,
    *,
    client: AuthenticatedClient | Client,
    path: str,
    node_id: str,
) -> Problem | Section | None:
    """Read one section of a knowledge base

    Args:
        ws (str):
        id (str):
        path (str):
        node_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | Section
    """

    return (
        await asyncio_detailed(
            ws=ws,
            id=id,
            client=client,
            path=path,
            node_id=node_id,
        )
    ).parsed
