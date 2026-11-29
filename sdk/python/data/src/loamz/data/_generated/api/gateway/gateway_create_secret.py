from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.gateway_secret import GatewaySecret
from ...models.new_gateway_secret import NewGatewaySecret
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    ws: str,
    *,
    body: NewGatewaySecret,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspaces/{ws}/gateway/secrets".format(
            ws=quote(str(ws), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> GatewaySecret | Problem | None:
    if response.status_code == 201:
        response_201 = GatewaySecret.from_dict(response.json())

        return response_201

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
    *,
    client: AuthenticatedClient | Client,
    body: NewGatewaySecret,
) -> Response[GatewaySecret | Problem]:
    """Store a provider key (workspace admins)

     `{name, provider, api_key, api_base?}`; the key is write-only and encrypted by MLflow with the
    passphrase from OpenBao. Answers 503 until `LOAMZ_DATA_GATEWAY_KEK_REF` is set. `api_base` must be
    https.

    Args:
        ws (str):
        body (NewGatewaySecret):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GatewaySecret | Problem]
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
    body: NewGatewaySecret,
) -> GatewaySecret | Problem | None:
    """Store a provider key (workspace admins)

     `{name, provider, api_key, api_base?}`; the key is write-only and encrypted by MLflow with the
    passphrase from OpenBao. Answers 503 until `LOAMZ_DATA_GATEWAY_KEK_REF` is set. `api_base` must be
    https.

    Args:
        ws (str):
        body (NewGatewaySecret):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GatewaySecret | Problem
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
    body: NewGatewaySecret,
) -> Response[GatewaySecret | Problem]:
    """Store a provider key (workspace admins)

     `{name, provider, api_key, api_base?}`; the key is write-only and encrypted by MLflow with the
    passphrase from OpenBao. Answers 503 until `LOAMZ_DATA_GATEWAY_KEK_REF` is set. `api_base` must be
    https.

    Args:
        ws (str):
        body (NewGatewaySecret):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GatewaySecret | Problem]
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
    body: NewGatewaySecret,
) -> GatewaySecret | Problem | None:
    """Store a provider key (workspace admins)

     `{name, provider, api_key, api_base?}`; the key is write-only and encrypted by MLflow with the
    passphrase from OpenBao. Answers 503 until `LOAMZ_DATA_GATEWAY_KEK_REF` is set. `api_base` must be
    https.

    Args:
        ws (str):
        body (NewGatewaySecret):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GatewaySecret | Problem
    """

    return (
        await asyncio_detailed(
            ws=ws,
            client=client,
            body=body,
        )
    ).parsed
