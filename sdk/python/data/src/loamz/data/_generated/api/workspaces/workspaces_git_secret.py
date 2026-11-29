from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.git_secret import GitSecret
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    ws: str,
    host: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/workspaces/{ws}/git-credentials/{host}/secret".format(
            ws=quote(str(ws), safe=""),
            host=quote(str(host), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> GitSecret | Problem | None:
    if response.status_code == 200:
        response_200 = GitSecret.from_dict(response.json())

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
) -> Response[GitSecret | Problem]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    ws: str,
    host: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[GitSecret | Problem]:
    """The user name and token git needs for a host, for the caller's own editor (`git-credential-loamz`).

     Audited every time. Only the person's editor token (or the person) gets an answer; an agent or a job
    acting for them does not.

    Args:
        ws (str):
        host (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GitSecret | Problem]
    """

    kwargs = _get_kwargs(
        ws=ws,
        host=host,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    ws: str,
    host: str,
    *,
    client: AuthenticatedClient | Client,
) -> GitSecret | Problem | None:
    """The user name and token git needs for a host, for the caller's own editor (`git-credential-loamz`).

     Audited every time. Only the person's editor token (or the person) gets an answer; an agent or a job
    acting for them does not.

    Args:
        ws (str):
        host (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GitSecret | Problem
    """

    return sync_detailed(
        ws=ws,
        host=host,
        client=client,
    ).parsed


async def asyncio_detailed(
    ws: str,
    host: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[GitSecret | Problem]:
    """The user name and token git needs for a host, for the caller's own editor (`git-credential-loamz`).

     Audited every time. Only the person's editor token (or the person) gets an answer; an agent or a job
    acting for them does not.

    Args:
        ws (str):
        host (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GitSecret | Problem]
    """

    kwargs = _get_kwargs(
        ws=ws,
        host=host,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    ws: str,
    host: str,
    *,
    client: AuthenticatedClient | Client,
) -> GitSecret | Problem | None:
    """The user name and token git needs for a host, for the caller's own editor (`git-credential-loamz`).

     Audited every time. Only the person's editor token (or the person) gets an answer; an agent or a job
    acting for them does not.

    Args:
        ws (str):
        host (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GitSecret | Problem
    """

    return (
        await asyncio_detailed(
            ws=ws,
            host=host,
            client=client,
        )
    ).parsed
