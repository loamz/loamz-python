from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.install_change import InstallChange
from ...models.installed import Installed
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    ws: str,
    item: str,
    *,
    body: InstallChange,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/api/v1/workspaces/{ws}/me/installs/{item}".format(
            ws=quote(str(ws), safe=""),
            item=quote(str(item), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Installed | Problem | None:
    if response.status_code == 200:
        response_200 = Installed.from_dict(response.json())

        return response_200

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
) -> Response[Installed | Problem]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    ws: str,
    item: str,
    *,
    client: AuthenticatedClient | Client,
    body: InstallChange,
) -> Response[Installed | Problem]:
    """Switches an added item on or off, or changes what it may do, without adding it again.

    Args:
        ws (str):
        item (str):
        body (InstallChange):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Installed | Problem]
    """

    kwargs = _get_kwargs(
        ws=ws,
        item=item,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    ws: str,
    item: str,
    *,
    client: AuthenticatedClient | Client,
    body: InstallChange,
) -> Installed | Problem | None:
    """Switches an added item on or off, or changes what it may do, without adding it again.

    Args:
        ws (str):
        item (str):
        body (InstallChange):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Installed | Problem
    """

    return sync_detailed(
        ws=ws,
        item=item,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    ws: str,
    item: str,
    *,
    client: AuthenticatedClient | Client,
    body: InstallChange,
) -> Response[Installed | Problem]:
    """Switches an added item on or off, or changes what it may do, without adding it again.

    Args:
        ws (str):
        item (str):
        body (InstallChange):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Installed | Problem]
    """

    kwargs = _get_kwargs(
        ws=ws,
        item=item,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    ws: str,
    item: str,
    *,
    client: AuthenticatedClient | Client,
    body: InstallChange,
) -> Installed | Problem | None:
    """Switches an added item on or off, or changes what it may do, without adding it again.

    Args:
        ws (str):
        item (str):
        body (InstallChange):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Installed | Problem
    """

    return (
        await asyncio_detailed(
            ws=ws,
            item=item,
            client=client,
            body=body,
        )
    ).parsed
