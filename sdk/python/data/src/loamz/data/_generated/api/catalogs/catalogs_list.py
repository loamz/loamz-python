from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.catalog_entries import CatalogEntries
from ...models.problem import Problem
from ...types import UNSET, Response, Unset


def _get_kwargs(
    ws: str,
    *,
    parent_id: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["parent_id"] = parent_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/workspaces/{ws}/securables".format(
            ws=quote(str(ws), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> CatalogEntries | Problem | None:
    if response.status_code == 200:
        response_200 = CatalogEntries.from_dict(response.json())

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
) -> Response[CatalogEntries | Problem]:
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
    parent_id: str | Unset = UNSET,
) -> Response[CatalogEntries | Problem]:
    """List what is directly inside a parent (the metastore when `parent_id` is empty) that the caller may
    see from this workspace.

    Args:
        ws (str):
        parent_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CatalogEntries | Problem]
    """

    kwargs = _get_kwargs(
        ws=ws,
        parent_id=parent_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    ws: str,
    *,
    client: AuthenticatedClient | Client,
    parent_id: str | Unset = UNSET,
) -> CatalogEntries | Problem | None:
    """List what is directly inside a parent (the metastore when `parent_id` is empty) that the caller may
    see from this workspace.

    Args:
        ws (str):
        parent_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CatalogEntries | Problem
    """

    return sync_detailed(
        ws=ws,
        client=client,
        parent_id=parent_id,
    ).parsed


async def asyncio_detailed(
    ws: str,
    *,
    client: AuthenticatedClient | Client,
    parent_id: str | Unset = UNSET,
) -> Response[CatalogEntries | Problem]:
    """List what is directly inside a parent (the metastore when `parent_id` is empty) that the caller may
    see from this workspace.

    Args:
        ws (str):
        parent_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CatalogEntries | Problem]
    """

    kwargs = _get_kwargs(
        ws=ws,
        parent_id=parent_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    ws: str,
    *,
    client: AuthenticatedClient | Client,
    parent_id: str | Unset = UNSET,
) -> CatalogEntries | Problem | None:
    """List what is directly inside a parent (the metastore when `parent_id` is empty) that the caller may
    see from this workspace.

    Args:
        ws (str):
        parent_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CatalogEntries | Problem
    """

    return (
        await asyncio_detailed(
            ws=ws,
            client=client,
            parent_id=parent_id,
        )
    ).parsed
