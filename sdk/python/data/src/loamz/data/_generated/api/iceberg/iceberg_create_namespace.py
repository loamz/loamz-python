from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.iceberg_error import IcebergError
from ...models.iceberg_namespace import IcebergNamespace
from ...models.new_namespace import NewNamespace
from ...types import Response


def _get_kwargs(
    ws: str,
    prefix: str,
    *,
    body: NewNamespace,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspaces/{ws}/iceberg/v1/{prefix}/namespaces".format(
            ws=quote(str(ws), safe=""),
            prefix=quote(str(prefix), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> IcebergError | IcebergNamespace | None:
    if response.status_code == 200:
        response_200 = IcebergNamespace.from_dict(response.json())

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
) -> Response[IcebergError | IcebergNamespace]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    ws: str,
    prefix: str,
    *,
    client: AuthenticatedClient | Client,
    body: NewNamespace,
) -> Response[IcebergError | IcebergNamespace]:
    """Create a schema. Needs CREATE SCHEMA.

    Args:
        ws (str):
        prefix (str):
        body (NewNamespace):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[IcebergError | IcebergNamespace]
    """

    kwargs = _get_kwargs(
        ws=ws,
        prefix=prefix,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    ws: str,
    prefix: str,
    *,
    client: AuthenticatedClient | Client,
    body: NewNamespace,
) -> IcebergError | IcebergNamespace | None:
    """Create a schema. Needs CREATE SCHEMA.

    Args:
        ws (str):
        prefix (str):
        body (NewNamespace):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        IcebergError | IcebergNamespace
    """

    return sync_detailed(
        ws=ws,
        prefix=prefix,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    ws: str,
    prefix: str,
    *,
    client: AuthenticatedClient | Client,
    body: NewNamespace,
) -> Response[IcebergError | IcebergNamespace]:
    """Create a schema. Needs CREATE SCHEMA.

    Args:
        ws (str):
        prefix (str):
        body (NewNamespace):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[IcebergError | IcebergNamespace]
    """

    kwargs = _get_kwargs(
        ws=ws,
        prefix=prefix,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    ws: str,
    prefix: str,
    *,
    client: AuthenticatedClient | Client,
    body: NewNamespace,
) -> IcebergError | IcebergNamespace | None:
    """Create a schema. Needs CREATE SCHEMA.

    Args:
        ws (str):
        prefix (str):
        body (NewNamespace):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        IcebergError | IcebergNamespace
    """

    return (
        await asyncio_detailed(
            ws=ws,
            prefix=prefix,
            client=client,
            body=body,
        )
    ).parsed
