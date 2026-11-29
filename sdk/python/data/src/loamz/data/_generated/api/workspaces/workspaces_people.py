from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.people import People
from ...models.problem import Problem
from ...types import UNSET, Response


def _get_kwargs(
    ws: str,
    *,
    ids: str,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["ids"] = ids

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/workspaces/{ws}/people".format(
            ws=quote(str(ws), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> People | Problem | None:
    if response.status_code == 200:
        response_200 = People.from_dict(response.json())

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
) -> Response[People | Problem]:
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
    ids: str,
) -> Response[People | Problem]:
    """How to show people and service principals of the workspace (a name, and an email for a person).

     `ids` is a comma-separated list of principals (`user:<id>`, `sp:<id>`), at most 100. Anyone in the
    workspace may ask; only the workspace's own members, its service principals and the caller are
    answered, so this does not search the organization. A principal that is not answered is left out,
    and the caller shows its id.

    Args:
        ws (str):
        ids (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[People | Problem]
    """

    kwargs = _get_kwargs(
        ws=ws,
        ids=ids,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    ws: str,
    *,
    client: AuthenticatedClient | Client,
    ids: str,
) -> People | Problem | None:
    """How to show people and service principals of the workspace (a name, and an email for a person).

     `ids` is a comma-separated list of principals (`user:<id>`, `sp:<id>`), at most 100. Anyone in the
    workspace may ask; only the workspace's own members, its service principals and the caller are
    answered, so this does not search the organization. A principal that is not answered is left out,
    and the caller shows its id.

    Args:
        ws (str):
        ids (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        People | Problem
    """

    return sync_detailed(
        ws=ws,
        client=client,
        ids=ids,
    ).parsed


async def asyncio_detailed(
    ws: str,
    *,
    client: AuthenticatedClient | Client,
    ids: str,
) -> Response[People | Problem]:
    """How to show people and service principals of the workspace (a name, and an email for a person).

     `ids` is a comma-separated list of principals (`user:<id>`, `sp:<id>`), at most 100. Anyone in the
    workspace may ask; only the workspace's own members, its service principals and the caller are
    answered, so this does not search the organization. A principal that is not answered is left out,
    and the caller shows its id.

    Args:
        ws (str):
        ids (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[People | Problem]
    """

    kwargs = _get_kwargs(
        ws=ws,
        ids=ids,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    ws: str,
    *,
    client: AuthenticatedClient | Client,
    ids: str,
) -> People | Problem | None:
    """How to show people and service principals of the workspace (a name, and an email for a person).

     `ids` is a comma-separated list of principals (`user:<id>`, `sp:<id>`), at most 100. Anyone in the
    workspace may ask; only the workspace's own members, its service principals and the caller are
    answered, so this does not search the organization. A principal that is not answered is left out,
    and the caller shows its id.

    Args:
        ws (str):
        ids (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        People | Problem
    """

    return (
        await asyncio_detailed(
            ws=ws,
            client=client,
            ids=ids,
        )
    ).parsed
