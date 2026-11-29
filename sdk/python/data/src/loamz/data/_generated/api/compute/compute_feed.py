from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.problem import Problem
from ...models.workspace_events import WorkspaceEvents
from ...types import UNSET, Response, Unset


def _get_kwargs(
    ws: str,
    *,
    after: str | Unset = UNSET,
    kinds: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    latest: bool | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["after"] = after

    params["kinds"] = kinds

    params["limit"] = limit

    params["latest"] = latest

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/workspaces/{ws}/events".format(
            ws=quote(str(ws), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Problem | WorkspaceEvents | None:
    if response.status_code == 200:
        response_200 = WorkspaceEvents.from_dict(response.json())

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
) -> Response[Problem | WorkspaceEvents]:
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
    after: str | Unset = UNSET,
    kinds: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    latest: bool | Unset = UNSET,
) -> Response[Problem | WorkspaceEvents]:
    """What happened in the workspace (a run finished or failed, a table was committed, a file arrived),
    oldest first, for what reacts to it. Only what the caller may see; never the caller's own actions.
    `latest=true` answers the cursor of now.

    Args:
        ws (str):
        after (str | Unset):
        kinds (str | Unset):
        limit (int | Unset):
        latest (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | WorkspaceEvents]
    """

    kwargs = _get_kwargs(
        ws=ws,
        after=after,
        kinds=kinds,
        limit=limit,
        latest=latest,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    ws: str,
    *,
    client: AuthenticatedClient | Client,
    after: str | Unset = UNSET,
    kinds: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    latest: bool | Unset = UNSET,
) -> Problem | WorkspaceEvents | None:
    """What happened in the workspace (a run finished or failed, a table was committed, a file arrived),
    oldest first, for what reacts to it. Only what the caller may see; never the caller's own actions.
    `latest=true` answers the cursor of now.

    Args:
        ws (str):
        after (str | Unset):
        kinds (str | Unset):
        limit (int | Unset):
        latest (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | WorkspaceEvents
    """

    return sync_detailed(
        ws=ws,
        client=client,
        after=after,
        kinds=kinds,
        limit=limit,
        latest=latest,
    ).parsed


async def asyncio_detailed(
    ws: str,
    *,
    client: AuthenticatedClient | Client,
    after: str | Unset = UNSET,
    kinds: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    latest: bool | Unset = UNSET,
) -> Response[Problem | WorkspaceEvents]:
    """What happened in the workspace (a run finished or failed, a table was committed, a file arrived),
    oldest first, for what reacts to it. Only what the caller may see; never the caller's own actions.
    `latest=true` answers the cursor of now.

    Args:
        ws (str):
        after (str | Unset):
        kinds (str | Unset):
        limit (int | Unset):
        latest (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | WorkspaceEvents]
    """

    kwargs = _get_kwargs(
        ws=ws,
        after=after,
        kinds=kinds,
        limit=limit,
        latest=latest,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    ws: str,
    *,
    client: AuthenticatedClient | Client,
    after: str | Unset = UNSET,
    kinds: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    latest: bool | Unset = UNSET,
) -> Problem | WorkspaceEvents | None:
    """What happened in the workspace (a run finished or failed, a table was committed, a file arrived),
    oldest first, for what reacts to it. Only what the caller may see; never the caller's own actions.
    `latest=true` answers the cursor of now.

    Args:
        ws (str):
        after (str | Unset):
        kinds (str | Unset):
        limit (int | Unset):
        latest (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | WorkspaceEvents
    """

    return (
        await asyncio_detailed(
            ws=ws,
            client=client,
            after=after,
            kinds=kinds,
            limit=limit,
            latest=latest,
        )
    ).parsed
