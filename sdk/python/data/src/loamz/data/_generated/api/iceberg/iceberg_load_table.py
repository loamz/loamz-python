from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.iceberg_error import IcebergError
from ...models.iceberg_table import IcebergTable
from ...types import Response


def _get_kwargs(
    ws: str,
    prefix: str,
    ns: str,
    t: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/workspaces/{ws}/iceberg/v1/{prefix}/namespaces/{ns}/tables/{t}".format(
            ws=quote(str(ws), safe=""),
            prefix=quote(str(prefix), safe=""),
            ns=quote(str(ns), safe=""),
            t=quote(str(t), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> IcebergError | IcebergTable | None:
    if response.status_code == 200:
        response_200 = IcebergTable.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = IcebergError.from_dict(response.json())

        return response_401

    if response.status_code == 404:
        response_404 = IcebergError.from_dict(response.json())

        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[IcebergError | IcebergTable]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    ws: str,
    prefix: str,
    ns: str,
    t: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[IcebergError | IcebergTable]:
    """Load a table, with its metadata and credentials for its folder only (read-only unless the caller has
    MODIFY). Needs SELECT.

    Args:
        ws (str):
        prefix (str):
        ns (str):
        t (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[IcebergError | IcebergTable]
    """

    kwargs = _get_kwargs(
        ws=ws,
        prefix=prefix,
        ns=ns,
        t=t,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    ws: str,
    prefix: str,
    ns: str,
    t: str,
    *,
    client: AuthenticatedClient | Client,
) -> IcebergError | IcebergTable | None:
    """Load a table, with its metadata and credentials for its folder only (read-only unless the caller has
    MODIFY). Needs SELECT.

    Args:
        ws (str):
        prefix (str):
        ns (str):
        t (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        IcebergError | IcebergTable
    """

    return sync_detailed(
        ws=ws,
        prefix=prefix,
        ns=ns,
        t=t,
        client=client,
    ).parsed


async def asyncio_detailed(
    ws: str,
    prefix: str,
    ns: str,
    t: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[IcebergError | IcebergTable]:
    """Load a table, with its metadata and credentials for its folder only (read-only unless the caller has
    MODIFY). Needs SELECT.

    Args:
        ws (str):
        prefix (str):
        ns (str):
        t (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[IcebergError | IcebergTable]
    """

    kwargs = _get_kwargs(
        ws=ws,
        prefix=prefix,
        ns=ns,
        t=t,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    ws: str,
    prefix: str,
    ns: str,
    t: str,
    *,
    client: AuthenticatedClient | Client,
) -> IcebergError | IcebergTable | None:
    """Load a table, with its metadata and credentials for its folder only (read-only unless the caller has
    MODIFY). Needs SELECT.

    Args:
        ws (str):
        prefix (str):
        ns (str):
        t (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        IcebergError | IcebergTable
    """

    return (
        await asyncio_detailed(
            ws=ws,
            prefix=prefix,
            ns=ns,
            t=t,
            client=client,
        )
    ).parsed
