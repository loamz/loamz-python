from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.index_body import IndexBody
from ...models.knowledge_index_run import KnowledgeIndexRun
from ...models.problem import Problem
from ...types import UNSET, Response, Unset


def _get_kwargs(
    ws: str,
    id: str,
    *,
    body: IndexBody | None | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspaces/{ws}/knowledge/{id}/index".format(
            ws=quote(str(ws), safe=""),
            id=quote(str(id), safe=""),
        ),
    }

    if isinstance(body, IndexBody):
        _kwargs["json"] = body.to_dict()
    else:
        _kwargs["json"] = body

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> KnowledgeIndexRun | Problem | None:
    if response.status_code == 202:
        response_202 = KnowledgeIndexRun.from_dict(response.json())

        return response_202

    if response.status_code == 400:
        response_400 = Problem.from_dict(response.json())

        return response_400

    if response.status_code == 404:
        response_404 = Problem.from_dict(response.json())

        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[KnowledgeIndexRun | Problem]:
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
    body: IndexBody | None | Unset = UNSET,
) -> Response[KnowledgeIndexRun | Problem]:
    """Queue a knowledge-base index run

     Requires MODIFY on the knowledge base and current READ_VOLUME or SELECT on each source. The
    extraction job runs as the caller with only its declared inputs and writes JSONL output; the server
    embeds and persists it after success.

    Args:
        ws (str):
        id (str):
        body (IndexBody | None | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[KnowledgeIndexRun | Problem]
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
    body: IndexBody | None | Unset = UNSET,
) -> KnowledgeIndexRun | Problem | None:
    """Queue a knowledge-base index run

     Requires MODIFY on the knowledge base and current READ_VOLUME or SELECT on each source. The
    extraction job runs as the caller with only its declared inputs and writes JSONL output; the server
    embeds and persists it after success.

    Args:
        ws (str):
        id (str):
        body (IndexBody | None | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        KnowledgeIndexRun | Problem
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
    body: IndexBody | None | Unset = UNSET,
) -> Response[KnowledgeIndexRun | Problem]:
    """Queue a knowledge-base index run

     Requires MODIFY on the knowledge base and current READ_VOLUME or SELECT on each source. The
    extraction job runs as the caller with only its declared inputs and writes JSONL output; the server
    embeds and persists it after success.

    Args:
        ws (str):
        id (str):
        body (IndexBody | None | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[KnowledgeIndexRun | Problem]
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
    body: IndexBody | None | Unset = UNSET,
) -> KnowledgeIndexRun | Problem | None:
    """Queue a knowledge-base index run

     Requires MODIFY on the knowledge base and current READ_VOLUME or SELECT on each source. The
    extraction job runs as the caller with only its declared inputs and writes JSONL output; the server
    embeds and persists it after success.

    Args:
        ws (str):
        id (str):
        body (IndexBody | None | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        KnowledgeIndexRun | Problem
    """

    return (
        await asyncio_detailed(
            ws=ws,
            id=id,
            client=client,
            body=body,
        )
    ).parsed
