from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.new_message import NewMessage
from ...models.problem import Problem
from ...models.stream_event_type_0 import StreamEventType0
from ...models.stream_event_type_1 import StreamEventType1
from ...models.stream_event_type_2 import StreamEventType2
from ...models.stream_event_type_3 import StreamEventType3
from ...models.stream_event_type_4 import StreamEventType4
from ...models.stream_event_type_5 import StreamEventType5
from ...types import Response


def _get_kwargs(
    ws: str,
    id: str,
    *,
    body: NewMessage,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspaces/{ws}/threads/{id}/messages".format(
            ws=quote(str(ws), safe=""),
            id=quote(str(id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> (
    Problem
    | StreamEventType0
    | StreamEventType1
    | StreamEventType2
    | StreamEventType3
    | StreamEventType4
    | StreamEventType5
    | None
):
    if response.status_code == 200:

        def _parse_response_200(
            data: object,
        ) -> (
            StreamEventType0
            | StreamEventType1
            | StreamEventType2
            | StreamEventType3
            | StreamEventType4
            | StreamEventType5
        ):
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_stream_event_type_0 = StreamEventType0.from_dict(data)

                return componentsschemas_stream_event_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_stream_event_type_1 = StreamEventType1.from_dict(data)

                return componentsschemas_stream_event_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_stream_event_type_2 = StreamEventType2.from_dict(data)

                return componentsschemas_stream_event_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_stream_event_type_3 = StreamEventType3.from_dict(data)

                return componentsschemas_stream_event_type_3
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_stream_event_type_4 = StreamEventType4.from_dict(data)

                return componentsschemas_stream_event_type_4
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            componentsschemas_stream_event_type_5 = StreamEventType5.from_dict(data)

            return componentsschemas_stream_event_type_5

        response_200 = _parse_response_200(response.text)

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

    if response.status_code == 409:
        response_409 = Problem.from_dict(response.json())

        return response_409

    if response.status_code == 429:
        response_429 = Problem.from_dict(response.json())

        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[
    Problem
    | StreamEventType0
    | StreamEventType1
    | StreamEventType2
    | StreamEventType3
    | StreamEventType4
    | StreamEventType5
]:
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
    body: NewMessage,
) -> Response[
    Problem
    | StreamEventType0
    | StreamEventType1
    | StreamEventType2
    | StreamEventType3
    | StreamEventType4
    | StreamEventType5
]:
    """Say something in a conversation; the answer streams back.

     The answer is a server-sent event stream of `run.started`, `message.delta`, `tool.started` and
    `tool.finished`, and then `run.completed` or `run.failed` (see StreamEvent). The answer and what the
    tools returned are kept in the thread even if the client disconnects. A thread answers one message
    at a time. An agent reads data as the person and only in the catalogs it was given.

    Args:
        ws (str):
        id (str):
        body (NewMessage): What the person says.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | StreamEventType0 | StreamEventType1 | StreamEventType2 | StreamEventType3 | StreamEventType4 | StreamEventType5]
    """

    kwargs = _get_kwargs(
        ws=ws,
        id=id,
        body=body,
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
    body: NewMessage,
) -> (
    Problem
    | StreamEventType0
    | StreamEventType1
    | StreamEventType2
    | StreamEventType3
    | StreamEventType4
    | StreamEventType5
    | None
):
    """Say something in a conversation; the answer streams back.

     The answer is a server-sent event stream of `run.started`, `message.delta`, `tool.started` and
    `tool.finished`, and then `run.completed` or `run.failed` (see StreamEvent). The answer and what the
    tools returned are kept in the thread even if the client disconnects. A thread answers one message
    at a time. An agent reads data as the person and only in the catalogs it was given.

    Args:
        ws (str):
        id (str):
        body (NewMessage): What the person says.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | StreamEventType0 | StreamEventType1 | StreamEventType2 | StreamEventType3 | StreamEventType4 | StreamEventType5
    """

    return sync_detailed(
        ws=ws,
        id=id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    ws: str,
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: NewMessage,
) -> Response[
    Problem
    | StreamEventType0
    | StreamEventType1
    | StreamEventType2
    | StreamEventType3
    | StreamEventType4
    | StreamEventType5
]:
    """Say something in a conversation; the answer streams back.

     The answer is a server-sent event stream of `run.started`, `message.delta`, `tool.started` and
    `tool.finished`, and then `run.completed` or `run.failed` (see StreamEvent). The answer and what the
    tools returned are kept in the thread even if the client disconnects. A thread answers one message
    at a time. An agent reads data as the person and only in the catalogs it was given.

    Args:
        ws (str):
        id (str):
        body (NewMessage): What the person says.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | StreamEventType0 | StreamEventType1 | StreamEventType2 | StreamEventType3 | StreamEventType4 | StreamEventType5]
    """

    kwargs = _get_kwargs(
        ws=ws,
        id=id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    ws: str,
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: NewMessage,
) -> (
    Problem
    | StreamEventType0
    | StreamEventType1
    | StreamEventType2
    | StreamEventType3
    | StreamEventType4
    | StreamEventType5
    | None
):
    """Say something in a conversation; the answer streams back.

     The answer is a server-sent event stream of `run.started`, `message.delta`, `tool.started` and
    `tool.finished`, and then `run.completed` or `run.failed` (see StreamEvent). The answer and what the
    tools returned are kept in the thread even if the client disconnects. A thread answers one message
    at a time. An agent reads data as the person and only in the catalogs it was given.

    Args:
        ws (str):
        id (str):
        body (NewMessage): What the person says.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | StreamEventType0 | StreamEventType1 | StreamEventType2 | StreamEventType3 | StreamEventType4 | StreamEventType5
    """

    return (
        await asyncio_detailed(
            ws=ws,
            id=id,
            client=client,
            body=body,
        )
    ).parsed
