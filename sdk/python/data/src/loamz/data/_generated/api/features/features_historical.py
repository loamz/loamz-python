from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.historical_request import HistoricalRequest
from ...models.problem import Problem
from ...models.run_view import RunView
from ...types import Response


def _get_kwargs(
    ws: str,
    *,
    body: HistoricalRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspaces/{ws}/features/historical".format(
            ws=quote(str(ws), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Problem | RunView | None:
    if response.status_code == 202:
        response_202 = RunView.from_dict(response.json())

        return response_202

    if response.status_code == 400:
        response_400 = Problem.from_dict(response.json())

        return response_400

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
) -> Response[Problem | RunView]:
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
    body: HistoricalRequest,
) -> Response[Problem | RunView]:
    """Join each row of a table to feature views as they were at the row's time (a point-in-time join).

     Queues a job as the caller that Feast runs in a sandbox and that creates the output table. Needs
    SELECT on the entity table, on every view and on every view's source table, and CREATE TABLE on the
    output's schema. No value that is later than a row's timestamp ever joins to it.

    Args:
        ws (str):
        body (HistoricalRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | RunView]
    """

    kwargs = _get_kwargs(
        ws=ws,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    ws: str,
    *,
    client: AuthenticatedClient | Client,
    body: HistoricalRequest,
) -> Problem | RunView | None:
    """Join each row of a table to feature views as they were at the row's time (a point-in-time join).

     Queues a job as the caller that Feast runs in a sandbox and that creates the output table. Needs
    SELECT on the entity table, on every view and on every view's source table, and CREATE TABLE on the
    output's schema. No value that is later than a row's timestamp ever joins to it.

    Args:
        ws (str):
        body (HistoricalRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | RunView
    """

    return sync_detailed(
        ws=ws,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    ws: str,
    *,
    client: AuthenticatedClient | Client,
    body: HistoricalRequest,
) -> Response[Problem | RunView]:
    """Join each row of a table to feature views as they were at the row's time (a point-in-time join).

     Queues a job as the caller that Feast runs in a sandbox and that creates the output table. Needs
    SELECT on the entity table, on every view and on every view's source table, and CREATE TABLE on the
    output's schema. No value that is later than a row's timestamp ever joins to it.

    Args:
        ws (str):
        body (HistoricalRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | RunView]
    """

    kwargs = _get_kwargs(
        ws=ws,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    ws: str,
    *,
    client: AuthenticatedClient | Client,
    body: HistoricalRequest,
) -> Problem | RunView | None:
    """Join each row of a table to feature views as they were at the row's time (a point-in-time join).

     Queues a job as the caller that Feast runs in a sandbox and that creates the output table. Needs
    SELECT on the entity table, on every view and on every view's source table, and CREATE TABLE on the
    output's schema. No value that is later than a row's timestamp ever joins to it.

    Args:
        ws (str):
        body (HistoricalRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | RunView
    """

    return (
        await asyncio_detailed(
            ws=ws,
            client=client,
            body=body,
        )
    ).parsed
