from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.alerts import Alerts
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    ws: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/workspaces/{ws}/alerts".format(
            ws=quote(str(ws), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Alerts | Problem | None:
    if response.status_code == 200:
        response_200 = Alerts.from_dict(response.json())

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
) -> Response[Alerts | Problem]:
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
) -> Response[Alerts | Problem]:
    """Alerts visible to the caller (their own, or shared, or all for workspace admins). What an alert asks
    and answers (`sql`, `condition`, `last_*`) is left out, and `redacted` is true, unless the caller
    owns it or may read every table it asks now; `notify` is the owner's alone.

    Args:
        ws (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Alerts | Problem]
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
) -> Alerts | Problem | None:
    """Alerts visible to the caller (their own, or shared, or all for workspace admins). What an alert asks
    and answers (`sql`, `condition`, `last_*`) is left out, and `redacted` is true, unless the caller
    owns it or may read every table it asks now; `notify` is the owner's alone.

    Args:
        ws (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Alerts | Problem
    """

    return sync_detailed(
        ws=ws,
        client=client,
    ).parsed


async def asyncio_detailed(
    ws: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Alerts | Problem]:
    """Alerts visible to the caller (their own, or shared, or all for workspace admins). What an alert asks
    and answers (`sql`, `condition`, `last_*`) is left out, and `redacted` is true, unless the caller
    owns it or may read every table it asks now; `notify` is the owner's alone.

    Args:
        ws (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Alerts | Problem]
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
) -> Alerts | Problem | None:
    """Alerts visible to the caller (their own, or shared, or all for workspace admins). What an alert asks
    and answers (`sql`, `condition`, `last_*`) is left out, and `redacted` is true, unless the caller
    owns it or may read every table it asks now; `notify` is the owner's alone.

    Args:
        ws (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Alerts | Problem
    """

    return (
        await asyncio_detailed(
            ws=ws,
            client=client,
        )
    ).parsed
