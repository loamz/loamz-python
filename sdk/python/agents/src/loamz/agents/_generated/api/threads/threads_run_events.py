from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.problem import Problem
from ...models.stream_event_type_0 import StreamEventType0
from ...models.stream_event_type_1 import StreamEventType1
from ...models.stream_event_type_2 import StreamEventType2
from ...models.stream_event_type_3 import StreamEventType3
from ...models.stream_event_type_4 import StreamEventType4
from ...models.stream_event_type_5 import StreamEventType5
from ...types import UNSET, Response, Unset


def _get_kwargs(
    ws: str,
    id: str,
    run: str,
    *,
    after: int | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["after"] = after

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/workspaces/{ws}/threads/{id}/runs/{run}/events".format(
            ws=quote(str(ws), safe=""),
            id=quote(str(id), safe=""),
            run=quote(str(run), safe=""),
        ),
        "params": params,
    }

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
    run: str,
    *,
    client: AuthenticatedClient | Client,
    after: int | Unset = UNSET,
) -> Response[
    Problem
    | StreamEventType0
    | StreamEventType1
    | StreamEventType2
    | StreamEventType3
    | StreamEventType4
    | StreamEventType5
]:
    """A run's events again, or the rest of them: the stream a message gave, from where a client stopped.

     The same server-sent events as the stream a message gives, read from what was written down; it ends
    with the event that ends the run. Pass `after` (or the `Last-Event-ID` header) to carry on from the
    last event seen.

    Args:
        ws (str):
        id (str):
        run (str):
        after (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | StreamEventType0 | StreamEventType1 | StreamEventType2 | StreamEventType3 | StreamEventType4 | StreamEventType5]
    """

    kwargs = _get_kwargs(
        ws=ws,
        id=id,
        run=run,
        after=after,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    ws: str,
    id: str,
    run: str,
    *,
    client: AuthenticatedClient | Client,
    after: int | Unset = UNSET,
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
    """A run's events again, or the rest of them: the stream a message gave, from where a client stopped.

     The same server-sent events as the stream a message gives, read from what was written down; it ends
    with the event that ends the run. Pass `after` (or the `Last-Event-ID` header) to carry on from the
    last event seen.

    Args:
        ws (str):
        id (str):
        run (str):
        after (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | StreamEventType0 | StreamEventType1 | StreamEventType2 | StreamEventType3 | StreamEventType4 | StreamEventType5
    """

    return sync_detailed(
        ws=ws,
        id=id,
        run=run,
        client=client,
        after=after,
    ).parsed


async def asyncio_detailed(
    ws: str,
    id: str,
    run: str,
    *,
    client: AuthenticatedClient | Client,
    after: int | Unset = UNSET,
) -> Response[
    Problem
    | StreamEventType0
    | StreamEventType1
    | StreamEventType2
    | StreamEventType3
    | StreamEventType4
    | StreamEventType5
]:
    """A run's events again, or the rest of them: the stream a message gave, from where a client stopped.

     The same server-sent events as the stream a message gives, read from what was written down; it ends
    with the event that ends the run. Pass `after` (or the `Last-Event-ID` header) to carry on from the
    last event seen.

    Args:
        ws (str):
        id (str):
        run (str):
        after (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | StreamEventType0 | StreamEventType1 | StreamEventType2 | StreamEventType3 | StreamEventType4 | StreamEventType5]
    """

    kwargs = _get_kwargs(
        ws=ws,
        id=id,
        run=run,
        after=after,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    ws: str,
    id: str,
    run: str,
    *,
    client: AuthenticatedClient | Client,
    after: int | Unset = UNSET,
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
    """A run's events again, or the rest of them: the stream a message gave, from where a client stopped.

     The same server-sent events as the stream a message gives, read from what was written down; it ends
    with the event that ends the run. Pass `after` (or the `Last-Event-ID` header) to carry on from the
    last event seen.

    Args:
        ws (str):
        id (str):
        run (str):
        after (int | Unset):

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
            run=run,
            client=client,
            after=after,
        )
    ).parsed
