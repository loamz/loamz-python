from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.knowledge_base import KnowledgeBase
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    ws: str,
    id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/workspaces/{ws}/knowledge/{id}".format(
            ws=quote(str(ws), safe=""),
            id=quote(str(id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> KnowledgeBase | Problem | None:
    if response.status_code == 200:
        response_200 = KnowledgeBase.from_dict(response.json())

        return response_200

    if response.status_code == 404:
        response_404 = Problem.from_dict(response.json())

        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[KnowledgeBase | Problem]:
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
) -> Response[KnowledgeBase | Problem]:
    """Read a knowledge base and its index state

     Requires SELECT. Returns the description, the strategies, the state (not_indexed, indexing, ready,
    failed), document and chunk counts, when it was last indexed and its newest run. The full
    definition, with its sources, is returned only to a caller who may MODIFY the knowledge base. A
    definition has description, sources, strategies, refresh and embedding. `refresh` has a `mode` of
    `manual` (indexed when a person asks) or `on_change` (the server looks at the sources every 15
    minutes, as the knowledge base's owner with the owner's current rights, and queues an index when a
    volume's files changed by content hash or a table got a new version; at most two such indexes an
    hour, and none while one is running). The answer also has `refresh.mode`, and for those who may
    MODIFY, `refresh.checked_ms` and `refresh.note` (why the last look did not index, empty when all is
    well). `last_run` has `automatic`, and `left_out_count` and `left_out` (the first 50 files the index
    did not take, each with its path and a plain reason such as not a kind of file that is read,
    protected by a password, no text to read, too large, or could not be read). A knowledge base is
    `ready` with those files named, never silently without them. Markdown, HTML, text, PDF and Word
    (.docx) files are read. The `embedding` field names a gateway endpoint of kind embedding and is
    required with (only with) a hybrid strategy; a graph strategy has kind graph and an `extractor`
    naming a chat endpoint. The endpoints must exist and be usable by the creator.

    Args:
        ws (str):
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[KnowledgeBase | Problem]
    """

    kwargs = _get_kwargs(
        ws=ws,
        id=id,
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
) -> KnowledgeBase | Problem | None:
    """Read a knowledge base and its index state

     Requires SELECT. Returns the description, the strategies, the state (not_indexed, indexing, ready,
    failed), document and chunk counts, when it was last indexed and its newest run. The full
    definition, with its sources, is returned only to a caller who may MODIFY the knowledge base. A
    definition has description, sources, strategies, refresh and embedding. `refresh` has a `mode` of
    `manual` (indexed when a person asks) or `on_change` (the server looks at the sources every 15
    minutes, as the knowledge base's owner with the owner's current rights, and queues an index when a
    volume's files changed by content hash or a table got a new version; at most two such indexes an
    hour, and none while one is running). The answer also has `refresh.mode`, and for those who may
    MODIFY, `refresh.checked_ms` and `refresh.note` (why the last look did not index, empty when all is
    well). `last_run` has `automatic`, and `left_out_count` and `left_out` (the first 50 files the index
    did not take, each with its path and a plain reason such as not a kind of file that is read,
    protected by a password, no text to read, too large, or could not be read). A knowledge base is
    `ready` with those files named, never silently without them. Markdown, HTML, text, PDF and Word
    (.docx) files are read. The `embedding` field names a gateway endpoint of kind embedding and is
    required with (only with) a hybrid strategy; a graph strategy has kind graph and an `extractor`
    naming a chat endpoint. The endpoints must exist and be usable by the creator.

    Args:
        ws (str):
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        KnowledgeBase | Problem
    """

    return sync_detailed(
        ws=ws,
        id=id,
        client=client,
    ).parsed


async def asyncio_detailed(
    ws: str,
    id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[KnowledgeBase | Problem]:
    """Read a knowledge base and its index state

     Requires SELECT. Returns the description, the strategies, the state (not_indexed, indexing, ready,
    failed), document and chunk counts, when it was last indexed and its newest run. The full
    definition, with its sources, is returned only to a caller who may MODIFY the knowledge base. A
    definition has description, sources, strategies, refresh and embedding. `refresh` has a `mode` of
    `manual` (indexed when a person asks) or `on_change` (the server looks at the sources every 15
    minutes, as the knowledge base's owner with the owner's current rights, and queues an index when a
    volume's files changed by content hash or a table got a new version; at most two such indexes an
    hour, and none while one is running). The answer also has `refresh.mode`, and for those who may
    MODIFY, `refresh.checked_ms` and `refresh.note` (why the last look did not index, empty when all is
    well). `last_run` has `automatic`, and `left_out_count` and `left_out` (the first 50 files the index
    did not take, each with its path and a plain reason such as not a kind of file that is read,
    protected by a password, no text to read, too large, or could not be read). A knowledge base is
    `ready` with those files named, never silently without them. Markdown, HTML, text, PDF and Word
    (.docx) files are read. The `embedding` field names a gateway endpoint of kind embedding and is
    required with (only with) a hybrid strategy; a graph strategy has kind graph and an `extractor`
    naming a chat endpoint. The endpoints must exist and be usable by the creator.

    Args:
        ws (str):
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[KnowledgeBase | Problem]
    """

    kwargs = _get_kwargs(
        ws=ws,
        id=id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    ws: str,
    id: str,
    *,
    client: AuthenticatedClient | Client,
) -> KnowledgeBase | Problem | None:
    """Read a knowledge base and its index state

     Requires SELECT. Returns the description, the strategies, the state (not_indexed, indexing, ready,
    failed), document and chunk counts, when it was last indexed and its newest run. The full
    definition, with its sources, is returned only to a caller who may MODIFY the knowledge base. A
    definition has description, sources, strategies, refresh and embedding. `refresh` has a `mode` of
    `manual` (indexed when a person asks) or `on_change` (the server looks at the sources every 15
    minutes, as the knowledge base's owner with the owner's current rights, and queues an index when a
    volume's files changed by content hash or a table got a new version; at most two such indexes an
    hour, and none while one is running). The answer also has `refresh.mode`, and for those who may
    MODIFY, `refresh.checked_ms` and `refresh.note` (why the last look did not index, empty when all is
    well). `last_run` has `automatic`, and `left_out_count` and `left_out` (the first 50 files the index
    did not take, each with its path and a plain reason such as not a kind of file that is read,
    protected by a password, no text to read, too large, or could not be read). A knowledge base is
    `ready` with those files named, never silently without them. Markdown, HTML, text, PDF and Word
    (.docx) files are read. The `embedding` field names a gateway endpoint of kind embedding and is
    required with (only with) a hybrid strategy; a graph strategy has kind graph and an `extractor`
    naming a chat endpoint. The endpoints must exist and be usable by the creator.

    Args:
        ws (str):
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        KnowledgeBase | Problem
    """

    return (
        await asyncio_detailed(
            ws=ws,
            id=id,
            client=client,
        )
    ).parsed
