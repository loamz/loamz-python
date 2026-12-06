from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.listing import Listing
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    ws: str,
    item: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/workspaces/{ws}/marketplace/{item}".format(
            ws=quote(str(ws), safe=""),
            item=quote(str(item), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Listing | Problem | None:
    if response.status_code == 200:
        response_200 = Listing.from_dict(response.json())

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
) -> Response[Listing | Problem]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    ws: str,
    item: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Listing | Problem]:
    """One listing, with a skill's full instructions.

    Args:
        ws (str):
        item (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Listing | Problem]
    """

    kwargs = _get_kwargs(
        ws=ws,
        item=item,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    ws: str,
    item: str,
    *,
    client: AuthenticatedClient | Client,
) -> Listing | Problem | None:
    """One listing, with a skill's full instructions.

    Args:
        ws (str):
        item (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Listing | Problem
    """

    return sync_detailed(
        ws=ws,
        item=item,
        client=client,
    ).parsed


async def asyncio_detailed(
    ws: str,
    item: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Listing | Problem]:
    """One listing, with a skill's full instructions.

    Args:
        ws (str):
        item (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Listing | Problem]
    """

    kwargs = _get_kwargs(
        ws=ws,
        item=item,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    ws: str,
    item: str,
    *,
    client: AuthenticatedClient | Client,
) -> Listing | Problem | None:
    """One listing, with a skill's full instructions.

    Args:
        ws (str):
        item (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Listing | Problem
    """

    return (
        await asyncio_detailed(
            ws=ws,
            item=item,
            client=client,
        )
    ).parsed
