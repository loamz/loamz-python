from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.gateway_endpoint import GatewayEndpoint
from ...models.new_gateway_endpoint import NewGatewayEndpoint
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    ws: str,
    *,
    body: NewGatewayEndpoint,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspaces/{ws}/gateway/endpoints".format(
            ws=quote(str(ws), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> GatewayEndpoint | Problem | None:
    if response.status_code == 201:
        response_201 = GatewayEndpoint.from_dict(response.json())

        return response_201

    if response.status_code == 404:
        response_404 = Problem.from_dict(response.json())

        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[GatewayEndpoint | Problem]:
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
    body: NewGatewayEndpoint,
) -> Response[GatewayEndpoint | Problem]:
    """Create an endpoint (workspace admins)

     `{name, description?, kind: chat|embedding, models: [{provider, model, secret, weight?,
    fallback_order?}]}`. The named provider keys must exist. A refusal leaves nothing behind in MLflow.

    Args:
        ws (str):
        body (NewGatewayEndpoint):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GatewayEndpoint | Problem]
    """

    kwargs = _get_kwargs(
        ws=ws,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    ws: str,
    *,
    client: AuthenticatedClient | Client,
    body: NewGatewayEndpoint,
) -> GatewayEndpoint | Problem | None:
    """Create an endpoint (workspace admins)

     `{name, description?, kind: chat|embedding, models: [{provider, model, secret, weight?,
    fallback_order?}]}`. The named provider keys must exist. A refusal leaves nothing behind in MLflow.

    Args:
        ws (str):
        body (NewGatewayEndpoint):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GatewayEndpoint | Problem
    """

    return sync_detailed(
        ws=ws,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    ws: str,
    *,
    client: AuthenticatedClient | Client,
    body: NewGatewayEndpoint,
) -> Response[GatewayEndpoint | Problem]:
    """Create an endpoint (workspace admins)

     `{name, description?, kind: chat|embedding, models: [{provider, model, secret, weight?,
    fallback_order?}]}`. The named provider keys must exist. A refusal leaves nothing behind in MLflow.

    Args:
        ws (str):
        body (NewGatewayEndpoint):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GatewayEndpoint | Problem]
    """

    kwargs = _get_kwargs(
        ws=ws,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    ws: str,
    *,
    client: AuthenticatedClient | Client,
    body: NewGatewayEndpoint,
) -> GatewayEndpoint | Problem | None:
    """Create an endpoint (workspace admins)

     `{name, description?, kind: chat|embedding, models: [{provider, model, secret, weight?,
    fallback_order?}]}`. The named provider keys must exist. A refusal leaves nothing behind in MLflow.

    Args:
        ws (str):
        body (NewGatewayEndpoint):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GatewayEndpoint | Problem
    """

    return (
        await asyncio_detailed(
            ws=ws,
            client=client,
            body=body,
        )
    ).parsed
