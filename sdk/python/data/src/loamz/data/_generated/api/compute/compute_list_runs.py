from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.problem import Problem
from ...models.runs import Runs
from ...types import UNSET, Response, Unset


def _get_kwargs(
    ws: str,
    *,
    kind: str | Unset = UNSET,
    by: str | Unset = UNSET,
    target: str | Unset = UNSET,
    state: str | Unset = UNSET,
    since_ms: int | Unset = UNSET,
    before_ms: int | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["kind"] = kind

    params["by"] = by

    params["target"] = target

    params["state"] = state

    params["since_ms"] = since_ms

    params["before_ms"] = before_ms

    params["limit"] = limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/workspaces/{ws}/runs".format(
            ws=quote(str(ws), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Problem | Runs | None:
    if response.status_code == 200:
        response_200 = Runs.from_dict(response.json())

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
) -> Response[Problem | Runs]:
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
    kind: str | Unset = UNSET,
    by: str | Unset = UNSET,
    target: str | Unset = UNSET,
    state: str | Unset = UNSET,
    since_ms: int | Unset = UNSET,
    before_ms: int | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> Response[Problem | Runs]:
    """The workspace's runs, newest first: your own, or everyone's for a workspace admin.

    Args:
        ws (str):
        kind (str | Unset):
        by (str | Unset):
        target (str | Unset):
        state (str | Unset):
        since_ms (int | Unset):
        before_ms (int | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | Runs]
    """

    kwargs = _get_kwargs(
        ws=ws,
        kind=kind,
        by=by,
        target=target,
        state=state,
        since_ms=since_ms,
        before_ms=before_ms,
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
    kind: str | Unset = UNSET,
    by: str | Unset = UNSET,
    target: str | Unset = UNSET,
    state: str | Unset = UNSET,
    since_ms: int | Unset = UNSET,
    before_ms: int | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> Problem | Runs | None:
    """The workspace's runs, newest first: your own, or everyone's for a workspace admin.

    Args:
        ws (str):
        kind (str | Unset):
        by (str | Unset):
        target (str | Unset):
        state (str | Unset):
        since_ms (int | Unset):
        before_ms (int | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | Runs
    """

    return sync_detailed(
        ws=ws,
        client=client,
        kind=kind,
        by=by,
        target=target,
        state=state,
        since_ms=since_ms,
        before_ms=before_ms,
        limit=limit,
    ).parsed


async def asyncio_detailed(
    ws: str,
    *,
    client: AuthenticatedClient | Client,
    kind: str | Unset = UNSET,
    by: str | Unset = UNSET,
    target: str | Unset = UNSET,
    state: str | Unset = UNSET,
    since_ms: int | Unset = UNSET,
    before_ms: int | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> Response[Problem | Runs]:
    """The workspace's runs, newest first: your own, or everyone's for a workspace admin.

    Args:
        ws (str):
        kind (str | Unset):
        by (str | Unset):
        target (str | Unset):
        state (str | Unset):
        since_ms (int | Unset):
        before_ms (int | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | Runs]
    """

    kwargs = _get_kwargs(
        ws=ws,
        kind=kind,
        by=by,
        target=target,
        state=state,
        since_ms=since_ms,
        before_ms=before_ms,
        limit=limit,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    ws: str,
    *,
    client: AuthenticatedClient | Client,
    kind: str | Unset = UNSET,
    by: str | Unset = UNSET,
    target: str | Unset = UNSET,
    state: str | Unset = UNSET,
    since_ms: int | Unset = UNSET,
    before_ms: int | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> Problem | Runs | None:
    """The workspace's runs, newest first: your own, or everyone's for a workspace admin.

    Args:
        ws (str):
        kind (str | Unset):
        by (str | Unset):
        target (str | Unset):
        state (str | Unset):
        since_ms (int | Unset):
        before_ms (int | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | Runs
    """

    return (
        await asyncio_detailed(
            ws=ws,
            client=client,
            kind=kind,
            by=by,
            target=target,
            state=state,
            since_ms=since_ms,
            before_ms=before_ms,
            limit=limit,
        )
    ).parsed
