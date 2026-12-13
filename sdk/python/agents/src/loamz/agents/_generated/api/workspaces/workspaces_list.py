from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.problem import Problem
from ...models.space_list import SpaceList
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    connected_kind: str | Unset = UNSET,
    connected_address: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["connected_kind"] = connected_kind

    params["connected_address"] = connected_address

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/workspaces",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Problem | SpaceList | None:
    if response.status_code == 200:
        response_200 = SpaceList.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = Problem.from_dict(response.json())

        return response_401

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Problem | SpaceList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    connected_kind: str | Unset = UNSET,
    connected_address: str | Unset = UNSET,
) -> Response[Problem | SpaceList]:
    """The caller's workspaces.

    Args:
        connected_kind (str | Unset):
        connected_address (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | SpaceList]
    """

    kwargs = _get_kwargs(
        connected_kind=connected_kind,
        connected_address=connected_address,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    connected_kind: str | Unset = UNSET,
    connected_address: str | Unset = UNSET,
) -> Problem | SpaceList | None:
    """The caller's workspaces.

    Args:
        connected_kind (str | Unset):
        connected_address (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | SpaceList
    """

    return sync_detailed(
        client=client,
        connected_kind=connected_kind,
        connected_address=connected_address,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    connected_kind: str | Unset = UNSET,
    connected_address: str | Unset = UNSET,
) -> Response[Problem | SpaceList]:
    """The caller's workspaces.

    Args:
        connected_kind (str | Unset):
        connected_address (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | SpaceList]
    """

    kwargs = _get_kwargs(
        connected_kind=connected_kind,
        connected_address=connected_address,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    connected_kind: str | Unset = UNSET,
    connected_address: str | Unset = UNSET,
) -> Problem | SpaceList | None:
    """The caller's workspaces.

    Args:
        connected_kind (str | Unset):
        connected_address (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | SpaceList
    """

    return (
        await asyncio_detailed(
            client=client,
            connected_kind=connected_kind,
            connected_address=connected_address,
        )
    ).parsed
