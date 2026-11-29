from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.iceberg_config import IcebergConfig
from ...models.iceberg_error import IcebergError
from ...types import UNSET, Response


def _get_kwargs(
    ws: str,
    *,
    warehouse: str,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["warehouse"] = warehouse

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/workspaces/{ws}/iceberg/v1/config".format(
            ws=quote(str(ws), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> IcebergConfig | IcebergError | None:
    if response.status_code == 200:
        response_200 = IcebergConfig.from_dict(response.json())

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
) -> Response[IcebergConfig | IcebergError]:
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
    warehouse: str,
) -> Response[IcebergConfig | IcebergError]:
    """The Iceberg REST catalog's configuration. The warehouse is the name of a catalog.

    Args:
        ws (str):
        warehouse (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[IcebergConfig | IcebergError]
    """

    kwargs = _get_kwargs(
        ws=ws,
        warehouse=warehouse,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    ws: str,
    *,
    client: AuthenticatedClient | Client,
    warehouse: str,
) -> IcebergConfig | IcebergError | None:
    """The Iceberg REST catalog's configuration. The warehouse is the name of a catalog.

    Args:
        ws (str):
        warehouse (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        IcebergConfig | IcebergError
    """

    return sync_detailed(
        ws=ws,
        client=client,
        warehouse=warehouse,
    ).parsed


async def asyncio_detailed(
    ws: str,
    *,
    client: AuthenticatedClient | Client,
    warehouse: str,
) -> Response[IcebergConfig | IcebergError]:
    """The Iceberg REST catalog's configuration. The warehouse is the name of a catalog.

    Args:
        ws (str):
        warehouse (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[IcebergConfig | IcebergError]
    """

    kwargs = _get_kwargs(
        ws=ws,
        warehouse=warehouse,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    ws: str,
    *,
    client: AuthenticatedClient | Client,
    warehouse: str,
) -> IcebergConfig | IcebergError | None:
    """The Iceberg REST catalog's configuration. The warehouse is the name of a catalog.

    Args:
        ws (str):
        warehouse (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        IcebergConfig | IcebergError
    """

    return (
        await asyncio_detailed(
            ws=ws,
            client=client,
            warehouse=warehouse,
        )
    ).parsed
