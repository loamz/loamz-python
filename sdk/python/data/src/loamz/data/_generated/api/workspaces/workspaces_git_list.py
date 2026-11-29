from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.git_credentials import GitCredentials
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    ws: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/workspaces/{ws}/git-credentials".format(
            ws=quote(str(ws), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> GitCredentials | Problem | None:
    if response.status_code == 200:
        response_200 = GitCredentials.from_dict(response.json())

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
) -> Response[GitCredentials | Problem]:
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
) -> Response[GitCredentials | Problem]:
    """The caller's saved git sign-ins in the workspace (hosts and user names, never tokens), and the hosts
    that are allowed.

    Args:
        ws (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GitCredentials | Problem]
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
) -> GitCredentials | Problem | None:
    """The caller's saved git sign-ins in the workspace (hosts and user names, never tokens), and the hosts
    that are allowed.

    Args:
        ws (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GitCredentials | Problem
    """

    return sync_detailed(
        ws=ws,
        client=client,
    ).parsed


async def asyncio_detailed(
    ws: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[GitCredentials | Problem]:
    """The caller's saved git sign-ins in the workspace (hosts and user names, never tokens), and the hosts
    that are allowed.

    Args:
        ws (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GitCredentials | Problem]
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
) -> GitCredentials | Problem | None:
    """The caller's saved git sign-ins in the workspace (hosts and user names, never tokens), and the hosts
    that are allowed.

    Args:
        ws (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GitCredentials | Problem
    """

    return (
        await asyncio_detailed(
            ws=ws,
            client=client,
        )
    ).parsed
