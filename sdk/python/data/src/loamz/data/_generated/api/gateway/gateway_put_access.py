from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.gateway_access import GatewayAccess
from ...models.gateway_access_request import GatewayAccessRequest
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    ws: str,
    id: str,
    *,
    body: GatewayAccessRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/v1/workspaces/{ws}/gateway/endpoints/{id}/access".format(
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
) -> GatewayAccess | Problem | None:
    if response.status_code == 200:
        response_200 = GatewayAccess.from_dict(response.json())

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
) -> Response[GatewayAccess | Problem]:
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
    body: GatewayAccessRequest,
) -> Response[GatewayAccess | Problem]:
    """Replace who may use an endpoint (workspace admins)

     `{principals: [{principal: user:<id>|group:<name>, can: use}]}`, at most 200. Synced to MLflow as
    USE on the endpoint's generated id.

    Args:
        ws (str):
        id (str):
        body (GatewayAccessRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GatewayAccess | Problem]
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
    body: GatewayAccessRequest,
) -> GatewayAccess | Problem | None:
    """Replace who may use an endpoint (workspace admins)

     `{principals: [{principal: user:<id>|group:<name>, can: use}]}`, at most 200. Synced to MLflow as
    USE on the endpoint's generated id.

    Args:
        ws (str):
        id (str):
        body (GatewayAccessRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GatewayAccess | Problem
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
    body: GatewayAccessRequest,
) -> Response[GatewayAccess | Problem]:
    """Replace who may use an endpoint (workspace admins)

     `{principals: [{principal: user:<id>|group:<name>, can: use}]}`, at most 200. Synced to MLflow as
    USE on the endpoint's generated id.

    Args:
        ws (str):
        id (str):
        body (GatewayAccessRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GatewayAccess | Problem]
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
    body: GatewayAccessRequest,
) -> GatewayAccess | Problem | None:
    """Replace who may use an endpoint (workspace admins)

     `{principals: [{principal: user:<id>|group:<name>, can: use}]}`, at most 200. Synced to MLflow as
    USE on the endpoint's generated id.

    Args:
        ws (str):
        id (str):
        body (GatewayAccessRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GatewayAccess | Problem
    """

    return (
        await asyncio_detailed(
            ws=ws,
            id=id,
            client=client,
            body=body,
        )
    ).parsed
