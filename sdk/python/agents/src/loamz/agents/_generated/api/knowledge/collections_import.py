from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.import_ import Import
from ...models.import_view import ImportView
from ...types import Response


def _get_kwargs(
    ws: str,
    id: str,
    *,
    body: Import,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspaces/{ws}/collections/{id}/import".format(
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
) -> Any | ImportView | None:
    if response.status_code == 202:
        response_202 = ImportView.from_dict(response.json())

        return response_202

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    if response.status_code == 409:
        response_409 = cast(Any, None)
        return response_409

    if response.status_code == 503:
        response_503 = cast(Any, None)
        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Any | ImportView]:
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
    body: Import,
) -> Response[Any | ImportView]:
    """Start indexing the files of a volume folder: text and Markdown, and with a document reader PDF,
    Office, OpenDocument, HTML, CSV, JSON and images.

     At most 2000 files of 20 MiB each. The answer is the job; ask for it to see how far it has got.
    Files are read side by side, with the rights of the caller. One that cannot be read is left out and
    named; the others are indexed. A file whose text has not changed is not indexed again.

    Args:
        ws (str):
        id (str):
        body (Import):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ImportView]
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
    body: Import,
) -> Any | ImportView | None:
    """Start indexing the files of a volume folder: text and Markdown, and with a document reader PDF,
    Office, OpenDocument, HTML, CSV, JSON and images.

     At most 2000 files of 20 MiB each. The answer is the job; ask for it to see how far it has got.
    Files are read side by side, with the rights of the caller. One that cannot be read is left out and
    named; the others are indexed. A file whose text has not changed is not indexed again.

    Args:
        ws (str):
        id (str):
        body (Import):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ImportView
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
    body: Import,
) -> Response[Any | ImportView]:
    """Start indexing the files of a volume folder: text and Markdown, and with a document reader PDF,
    Office, OpenDocument, HTML, CSV, JSON and images.

     At most 2000 files of 20 MiB each. The answer is the job; ask for it to see how far it has got.
    Files are read side by side, with the rights of the caller. One that cannot be read is left out and
    named; the others are indexed. A file whose text has not changed is not indexed again.

    Args:
        ws (str):
        id (str):
        body (Import):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ImportView]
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
    body: Import,
) -> Any | ImportView | None:
    """Start indexing the files of a volume folder: text and Markdown, and with a document reader PDF,
    Office, OpenDocument, HTML, CSV, JSON and images.

     At most 2000 files of 20 MiB each. The answer is the job; ask for it to see how far it has got.
    Files are read side by side, with the rights of the caller. One that cannot be read is left out and
    named; the others are indexed. A file whose text has not changed is not indexed again.

    Args:
        ws (str):
        id (str):
        body (Import):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ImportView
    """

    return (
        await asyncio_detailed(
            ws=ws,
            id=id,
            client=client,
            body=body,
        )
    ).parsed
