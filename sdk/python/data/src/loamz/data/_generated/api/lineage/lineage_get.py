from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.direction import Direction
from ...models.lineage_graph import LineageGraph
from ...models.problem import Problem
from ...types import UNSET, Response, Unset


def _get_kwargs(
    ws: str,
    id: str,
    *,
    direction: Direction | Unset = UNSET,
    depth: int | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_direction: str | Unset = UNSET
    if not isinstance(direction, Unset):
        json_direction = direction.value

    params["direction"] = json_direction

    params["depth"] = depth

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/workspaces/{ws}/securables/{id}/lineage".format(
            ws=quote(str(ws), safe=""),
            id=quote(str(id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> LineageGraph | Problem | None:
    if response.status_code == 200:
        response_200 = LineageGraph.from_dict(response.json())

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
) -> Response[LineageGraph | Problem]:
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
    direction: Direction | Unset = UNSET,
    depth: int | Unset = UNSET,
) -> Response[LineageGraph | Problem]:
    """Lineage graph of a securable

     Returns where a securable comes from and goes to. Nodes the caller may not BROWSE are omitted with
    their edges.

    Args:
        ws (str):
        id (str):
        direction (Direction | Unset):
        depth (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[LineageGraph | Problem]
    """

    kwargs = _get_kwargs(
        ws=ws,
        id=id,
        direction=direction,
        depth=depth,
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
    direction: Direction | Unset = UNSET,
    depth: int | Unset = UNSET,
) -> LineageGraph | Problem | None:
    """Lineage graph of a securable

     Returns where a securable comes from and goes to. Nodes the caller may not BROWSE are omitted with
    their edges.

    Args:
        ws (str):
        id (str):
        direction (Direction | Unset):
        depth (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        LineageGraph | Problem
    """

    return sync_detailed(
        ws=ws,
        id=id,
        client=client,
        direction=direction,
        depth=depth,
    ).parsed


async def asyncio_detailed(
    ws: str,
    id: str,
    *,
    client: AuthenticatedClient | Client,
    direction: Direction | Unset = UNSET,
    depth: int | Unset = UNSET,
) -> Response[LineageGraph | Problem]:
    """Lineage graph of a securable

     Returns where a securable comes from and goes to. Nodes the caller may not BROWSE are omitted with
    their edges.

    Args:
        ws (str):
        id (str):
        direction (Direction | Unset):
        depth (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[LineageGraph | Problem]
    """

    kwargs = _get_kwargs(
        ws=ws,
        id=id,
        direction=direction,
        depth=depth,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    ws: str,
    id: str,
    *,
    client: AuthenticatedClient | Client,
    direction: Direction | Unset = UNSET,
    depth: int | Unset = UNSET,
) -> LineageGraph | Problem | None:
    """Lineage graph of a securable

     Returns where a securable comes from and goes to. Nodes the caller may not BROWSE are omitted with
    their edges.

    Args:
        ws (str):
        id (str):
        direction (Direction | Unset):
        depth (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        LineageGraph | Problem
    """

    return (
        await asyncio_detailed(
            ws=ws,
            id=id,
            client=client,
            direction=direction,
            depth=depth,
        )
    ).parsed
