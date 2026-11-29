from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.problem import Problem
from ...models.workspace_files import WorkspaceFiles
from ...types import Response


def _get_kwargs(
    ws: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/v1/workspaces/{ws}/workspace-files".format(
            ws=quote(str(ws), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Problem | WorkspaceFiles | None:
    if response.status_code == 200:
        response_200 = WorkspaceFiles.from_dict(response.json())

        return response_200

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
) -> Response[Problem | WorkspaceFiles]:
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
) -> Response[Problem | WorkspaceFiles]:
    """Make the caller's places for code in this workspace (idempotent) and say where they are.

     Makes what is missing of the reserved catalog `workspace` (schema `files`, the volume `shared` that
    every member reads and writes, and the caller's own `home_<id>`) and gives the caller what they need
    to reach them. People cannot create, hand over or drop what is in it.

    Args:
        ws (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | WorkspaceFiles]
    """

    kwargs = _get_kwargs(
        ws=ws,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    ws: str,
    *,
    client: AuthenticatedClient | Client,
) -> Problem | WorkspaceFiles | None:
    """Make the caller's places for code in this workspace (idempotent) and say where they are.

     Makes what is missing of the reserved catalog `workspace` (schema `files`, the volume `shared` that
    every member reads and writes, and the caller's own `home_<id>`) and gives the caller what they need
    to reach them. People cannot create, hand over or drop what is in it.

    Args:
        ws (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | WorkspaceFiles
    """

    return sync_detailed(
        ws=ws,
        client=client,
    ).parsed


async def asyncio_detailed(
    ws: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Problem | WorkspaceFiles]:
    """Make the caller's places for code in this workspace (idempotent) and say where they are.

     Makes what is missing of the reserved catalog `workspace` (schema `files`, the volume `shared` that
    every member reads and writes, and the caller's own `home_<id>`) and gives the caller what they need
    to reach them. People cannot create, hand over or drop what is in it.

    Args:
        ws (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | WorkspaceFiles]
    """

    kwargs = _get_kwargs(
        ws=ws,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    ws: str,
    *,
    client: AuthenticatedClient | Client,
) -> Problem | WorkspaceFiles | None:
    """Make the caller's places for code in this workspace (idempotent) and say where they are.

     Makes what is missing of the reserved catalog `workspace` (schema `files`, the volume `shared` that
    every member reads and writes, and the caller's own `home_<id>`) and gives the caller what they need
    to reach them. People cannot create, hand over or drop what is in it.

    Args:
        ws (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | WorkspaceFiles
    """

    return (
        await asyncio_detailed(
            ws=ws,
            client=client,
        )
    ).parsed
