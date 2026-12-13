from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.problem import Problem
from ...models.published import Published
from ...models.topic_message import TopicMessage
from ...types import Response


def _get_kwargs(
    ws: str,
    topic: str,
    *,
    body: TopicMessage,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspaces/{ws}/topics/{topic}/messages".format(
            ws=quote(str(ws), safe=""),
            topic=quote(str(topic), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Problem | Published | None:
    if response.status_code == 202:
        response_202 = Published.from_dict(response.json())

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

    if response.status_code == 503:
        response_503 = Problem.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Problem | Published]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    ws: str,
    topic: str,
    *,
    client: AuthenticatedClient | Client,
    body: TopicMessage,
) -> Response[Problem | Published]:
    """Publish a message to a topic. Every always-on agent and workflow with a trigger on it hears it.

    Args:
        ws (str):
        topic (str):
        body (TopicMessage):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | Published]
    """

    kwargs = _get_kwargs(
        ws=ws,
        topic=topic,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    ws: str,
    topic: str,
    *,
    client: AuthenticatedClient | Client,
    body: TopicMessage,
) -> Problem | Published | None:
    """Publish a message to a topic. Every always-on agent and workflow with a trigger on it hears it.

    Args:
        ws (str):
        topic (str):
        body (TopicMessage):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | Published
    """

    return sync_detailed(
        ws=ws,
        topic=topic,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    ws: str,
    topic: str,
    *,
    client: AuthenticatedClient | Client,
    body: TopicMessage,
) -> Response[Problem | Published]:
    """Publish a message to a topic. Every always-on agent and workflow with a trigger on it hears it.

    Args:
        ws (str):
        topic (str):
        body (TopicMessage):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | Published]
    """

    kwargs = _get_kwargs(
        ws=ws,
        topic=topic,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    ws: str,
    topic: str,
    *,
    client: AuthenticatedClient | Client,
    body: TopicMessage,
) -> Problem | Published | None:
    """Publish a message to a topic. Every always-on agent and workflow with a trigger on it hears it.

    Args:
        ws (str):
        topic (str):
        body (TopicMessage):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | Published
    """

    return (
        await asyncio_detailed(
            ws=ws,
            topic=topic,
            client=client,
            body=body,
        )
    ).parsed
