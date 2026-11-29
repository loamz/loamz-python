from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.change_gateway_secret import ChangeGatewaySecret
from ...models.gateway_secret import GatewaySecret
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    ws: str,
    name: str,
    *,
    body: ChangeGatewaySecret,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/v1/workspaces/{ws}/gateway/secrets/{name}".format(
            ws=quote(str(ws), safe=""),
            name=quote(str(name), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> GatewaySecret | Problem | None:
    if response.status_code == 200:
        response_200 = GatewaySecret.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Problem.from_dict(response.json())

        return response_400

    if response.status_code == 404:
        response_404 = Problem.from_dict(response.json())

        return response_404

    if response.status_code == 503:
        response_503 = Problem.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[GatewaySecret | Problem]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    ws: str,
    name: str,
    *,
    client: AuthenticatedClient | Client,
    body: ChangeGatewaySecret,
) -> Response[GatewaySecret | Problem]:
    """Change a provider key or its address (workspace admins)

    Args:
        ws (str):
        name (str):
        body (ChangeGatewaySecret):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GatewaySecret | Problem]
    """

    kwargs = _get_kwargs(
        ws=ws,
        name=name,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    ws: str,
    name: str,
    *,
    client: AuthenticatedClient | Client,
    body: ChangeGatewaySecret,
) -> GatewaySecret | Problem | None:
    """Change a provider key or its address (workspace admins)

    Args:
        ws (str):
        name (str):
        body (ChangeGatewaySecret):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GatewaySecret | Problem
    """

    return sync_detailed(
        ws=ws,
        name=name,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    ws: str,
    name: str,
    *,
    client: AuthenticatedClient | Client,
    body: ChangeGatewaySecret,
) -> Response[GatewaySecret | Problem]:
    """Change a provider key or its address (workspace admins)

    Args:
        ws (str):
        name (str):
        body (ChangeGatewaySecret):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GatewaySecret | Problem]
    """

    kwargs = _get_kwargs(
        ws=ws,
        name=name,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    ws: str,
    name: str,
    *,
    client: AuthenticatedClient | Client,
    body: ChangeGatewaySecret,
) -> GatewaySecret | Problem | None:
    """Change a provider key or its address (workspace admins)

    Args:
        ws (str):
        name (str):
        body (ChangeGatewaySecret):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GatewaySecret | Problem
    """

    return (
        await asyncio_detailed(
            ws=ws,
            name=name,
            client=client,
            body=body,
        )
    ).parsed
