from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.accepted import Accepted
from ...models.new_message_body import NewMessageBody
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    ws: str,
    id: str,
    *,
    body: NewMessageBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspaces/{ws}/sessions/{id}/messages".format(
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
) -> Accepted | Problem | None:
    if response.status_code == 202:
        response_202 = Accepted.from_dict(response.json())

        return response_202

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
) -> Response[Accepted | Problem]:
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
    body: NewMessageBody,
) -> Response[Accepted | Problem]:
    """Say something in a conversation; the answer comes on its stream.

     The message is saved and will be answered, also when the client goes away. It may be sent while the
    agent is still answering: it reads the message at its next step. An agent uses connections as the
    person, and only the parts of them that it was given.

    Args:
        ws (str):
        id (str):
        body (NewMessageBody): What the person says.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Accepted | Problem]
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
    body: NewMessageBody,
) -> Accepted | Problem | None:
    """Say something in a conversation; the answer comes on its stream.

     The message is saved and will be answered, also when the client goes away. It may be sent while the
    agent is still answering: it reads the message at its next step. An agent uses connections as the
    person, and only the parts of them that it was given.

    Args:
        ws (str):
        id (str):
        body (NewMessageBody): What the person says.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Accepted | Problem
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
    body: NewMessageBody,
) -> Response[Accepted | Problem]:
    """Say something in a conversation; the answer comes on its stream.

     The message is saved and will be answered, also when the client goes away. It may be sent while the
    agent is still answering: it reads the message at its next step. An agent uses connections as the
    person, and only the parts of them that it was given.

    Args:
        ws (str):
        id (str):
        body (NewMessageBody): What the person says.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Accepted | Problem]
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
    body: NewMessageBody,
) -> Accepted | Problem | None:
    """Say something in a conversation; the answer comes on its stream.

     The message is saved and will be answered, also when the client goes away. It may be sent while the
    agent is still answering: it reads the message at its next step. An agent uses connections as the
    person, and only the parts of them that it was given.

    Args:
        ws (str):
        id (str):
        body (NewMessageBody): What the person says.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Accepted | Problem
    """

    return (
        await asyncio_detailed(
            ws=ws,
            id=id,
            client=client,
            body=body,
        )
    ).parsed
