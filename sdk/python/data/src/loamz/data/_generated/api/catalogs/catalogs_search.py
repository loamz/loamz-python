from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.problem import Problem
from ...models.search_entries import SearchEntries
from ...types import UNSET, Response, Unset


def _get_kwargs(
    ws: str,
    *,
    q: str | Unset = UNSET,
    kind: str | Unset = UNSET,
    tag: str | Unset = UNSET,
    owner: str | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["q"] = q

    params["kind"] = kind

    params["tag"] = tag

    params["owner"] = owner

    params["limit"] = limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/workspaces/{ws}/search".format(
            ws=quote(str(ws), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Problem | SearchEntries | None:
    if response.status_code == 200:
        response_200 = SearchEntries.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Problem.from_dict(response.json())

        return response_400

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
) -> Response[Problem | SearchEntries]:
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
    q: str | Unset = UNSET,
    kind: str | Unset = UNSET,
    tag: str | Unset = UNSET,
    owner: str | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> Response[Problem | SearchEntries]:
    """Search securables the caller may see in this workspace. Hidden entries never appear in results or
    paging metadata.

    Args:
        ws (str):
        q (str | Unset):
        kind (str | Unset):
        tag (str | Unset):
        owner (str | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | SearchEntries]
    """

    kwargs = _get_kwargs(
        ws=ws,
        q=q,
        kind=kind,
        tag=tag,
        owner=owner,
        limit=limit,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    ws: str,
    *,
    client: AuthenticatedClient | Client,
    q: str | Unset = UNSET,
    kind: str | Unset = UNSET,
    tag: str | Unset = UNSET,
    owner: str | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> Problem | SearchEntries | None:
    """Search securables the caller may see in this workspace. Hidden entries never appear in results or
    paging metadata.

    Args:
        ws (str):
        q (str | Unset):
        kind (str | Unset):
        tag (str | Unset):
        owner (str | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | SearchEntries
    """

    return sync_detailed(
        ws=ws,
        client=client,
        q=q,
        kind=kind,
        tag=tag,
        owner=owner,
        limit=limit,
    ).parsed


async def asyncio_detailed(
    ws: str,
    *,
    client: AuthenticatedClient | Client,
    q: str | Unset = UNSET,
    kind: str | Unset = UNSET,
    tag: str | Unset = UNSET,
    owner: str | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> Response[Problem | SearchEntries]:
    """Search securables the caller may see in this workspace. Hidden entries never appear in results or
    paging metadata.

    Args:
        ws (str):
        q (str | Unset):
        kind (str | Unset):
        tag (str | Unset):
        owner (str | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | SearchEntries]
    """

    kwargs = _get_kwargs(
        ws=ws,
        q=q,
        kind=kind,
        tag=tag,
        owner=owner,
        limit=limit,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    ws: str,
    *,
    client: AuthenticatedClient | Client,
    q: str | Unset = UNSET,
    kind: str | Unset = UNSET,
    tag: str | Unset = UNSET,
    owner: str | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> Problem | SearchEntries | None:
    """Search securables the caller may see in this workspace. Hidden entries never appear in results or
    paging metadata.

    Args:
        ws (str):
        q (str | Unset):
        kind (str | Unset):
        tag (str | Unset):
        owner (str | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | SearchEntries
    """

    return (
        await asyncio_detailed(
            ws=ws,
            client=client,
            q=q,
            kind=kind,
            tag=tag,
            owner=owner,
            limit=limit,
        )
    ).parsed
