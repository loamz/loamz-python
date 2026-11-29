from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.data_access_view import DataAccessView
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    ws: str,
    id: str,
    version: int,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/v1/workspaces/{ws}/workflows/{id}/versions/{version}/data-access".format(
            ws=quote(str(ws), safe=""),
            id=quote(str(id), safe=""),
            version=quote(str(version), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> DataAccessView | Problem | None:
    if response.status_code == 200:
        response_200 = DataAccessView.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = Problem.from_dict(response.json())

        return response_401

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
) -> Response[DataAccessView | Problem]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    ws: str,
    id: str,
    version: int,
    *,
    client: AuthenticatedClient | Client,
) -> Response[DataAccessView | Problem]:
    """Let this version of a workflow read as the workspace's identity, pinning its agents as they are now.
    Admins only.

    Args:
        ws (str):
        id (str):
        version (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DataAccessView | Problem]
    """

    kwargs = _get_kwargs(
        ws=ws,
        id=id,
        version=version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    ws: str,
    id: str,
    version: int,
    *,
    client: AuthenticatedClient | Client,
) -> DataAccessView | Problem | None:
    """Let this version of a workflow read as the workspace's identity, pinning its agents as they are now.
    Admins only.

    Args:
        ws (str):
        id (str):
        version (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DataAccessView | Problem
    """

    return sync_detailed(
        ws=ws,
        id=id,
        version=version,
        client=client,
    ).parsed


async def asyncio_detailed(
    ws: str,
    id: str,
    version: int,
    *,
    client: AuthenticatedClient | Client,
) -> Response[DataAccessView | Problem]:
    """Let this version of a workflow read as the workspace's identity, pinning its agents as they are now.
    Admins only.

    Args:
        ws (str):
        id (str):
        version (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DataAccessView | Problem]
    """

    kwargs = _get_kwargs(
        ws=ws,
        id=id,
        version=version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    ws: str,
    id: str,
    version: int,
    *,
    client: AuthenticatedClient | Client,
) -> DataAccessView | Problem | None:
    """Let this version of a workflow read as the workspace's identity, pinning its agents as they are now.
    Admins only.

    Args:
        ws (str):
        id (str):
        version (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DataAccessView | Problem
    """

    return (
        await asyncio_detailed(
            ws=ws,
            id=id,
            version=version,
            client=client,
        )
    ).parsed
