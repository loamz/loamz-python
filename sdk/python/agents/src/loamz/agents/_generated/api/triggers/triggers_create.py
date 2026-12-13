from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.new_trigger_body import NewTriggerBody
from ...models.problem import Problem
from ...models.trigger_view import TriggerView
from ...types import Response


def _get_kwargs(
    ws: str,
    *,
    body: NewTriggerBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspaces/{ws}/triggers".format(
            ws=quote(str(ws), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Problem | TriggerView | None:
    if response.status_code == 201:
        response_201 = TriggerView.from_dict(response.json())

        return response_201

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
) -> Response[Problem | TriggerView]:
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
    body: NewTriggerBody,
) -> Response[Problem | TriggerView]:
    """Wake an always-on agent on a schedule or a topic, or start a workflow on a topic.

     A schedule counts from now: times missed while no server ran are not made up for. A workflow starts
    only on a topic.

    Args:
        ws (str):
        body (NewTriggerBody): Name what it starts (one of the two) and when (one of the two).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | TriggerView]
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
    body: NewTriggerBody,
) -> Problem | TriggerView | None:
    """Wake an always-on agent on a schedule or a topic, or start a workflow on a topic.

     A schedule counts from now: times missed while no server ran are not made up for. A workflow starts
    only on a topic.

    Args:
        ws (str):
        body (NewTriggerBody): Name what it starts (one of the two) and when (one of the two).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | TriggerView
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
    body: NewTriggerBody,
) -> Response[Problem | TriggerView]:
    """Wake an always-on agent on a schedule or a topic, or start a workflow on a topic.

     A schedule counts from now: times missed while no server ran are not made up for. A workflow starts
    only on a topic.

    Args:
        ws (str):
        body (NewTriggerBody): Name what it starts (one of the two) and when (one of the two).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | TriggerView]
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
    body: NewTriggerBody,
) -> Problem | TriggerView | None:
    """Wake an always-on agent on a schedule or a topic, or start a workflow on a topic.

     A schedule counts from now: times missed while no server ran are not made up for. A workflow starts
    only on a topic.

    Args:
        ws (str):
        body (NewTriggerBody): Name what it starts (one of the two) and when (one of the two).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | TriggerView
    """

    return (
        await asyncio_detailed(
            ws=ws,
            client=client,
            body=body,
        )
    ).parsed
