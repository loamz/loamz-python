from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.catalog_entry import CatalogEntry
from ...models.create_securable import CreateSecurable
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    ws: str,
    *,
    body: CreateSecurable,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspaces/{ws}/securables".format(
            ws=quote(str(ws), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> CatalogEntry | Problem | None:
    if response.status_code == 201:
        response_201 = CatalogEntry.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = Problem.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = Problem.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = Problem.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = Problem.from_dict(response.json())

        return response_404

    if response.status_code == 409:
        response_409 = Problem.from_dict(response.json())

        return response_409

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[CatalogEntry | Problem]:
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
    body: CreateSecurable,
) -> Response[CatalogEntry | Problem]:
    """Create a catalog, schema, table, volume, view, function, serving endpoint, feature view or knowledge
    base. Needs the matching CREATE privilege on the parent (CREATE CATALOG on the metastore). The
    creator owns it.

    Args:
        ws (str):
        body (CreateSecurable):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CatalogEntry | Problem]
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
    body: CreateSecurable,
) -> CatalogEntry | Problem | None:
    """Create a catalog, schema, table, volume, view, function, serving endpoint, feature view or knowledge
    base. Needs the matching CREATE privilege on the parent (CREATE CATALOG on the metastore). The
    creator owns it.

    Args:
        ws (str):
        body (CreateSecurable):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CatalogEntry | Problem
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
    body: CreateSecurable,
) -> Response[CatalogEntry | Problem]:
    """Create a catalog, schema, table, volume, view, function, serving endpoint, feature view or knowledge
    base. Needs the matching CREATE privilege on the parent (CREATE CATALOG on the metastore). The
    creator owns it.

    Args:
        ws (str):
        body (CreateSecurable):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CatalogEntry | Problem]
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
    body: CreateSecurable,
) -> CatalogEntry | Problem | None:
    """Create a catalog, schema, table, volume, view, function, serving endpoint, feature view or knowledge
    base. Needs the matching CREATE privilege on the parent (CREATE CATALOG on the metastore). The
    creator owns it.

    Args:
        ws (str):
        body (CreateSecurable):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CatalogEntry | Problem
    """

    return (
        await asyncio_detailed(
            ws=ws,
            client=client,
            body=body,
        )
    ).parsed
