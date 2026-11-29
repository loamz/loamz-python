from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    ws: str,
    id: str,
    thread: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/api/v1/workspaces/{ws}/volumes/{id}/threads/{thread}".format(
            ws=quote(str(ws), safe=""),
            id=quote(str(id), safe=""),
            thread=quote(str(thread), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | Problem | None:
    if response.status_code == 204:
        response_204 = cast(Any, None)
        return response_204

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
) -> Response[Any | Problem]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    ws: str,
    id: str,
    thread: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | Problem]:
    """Delete a thread's files in a volume (`threads/<thread>/`).

     Needs WRITE on the volume. In this order: the thread is closed to new saved results and committed
    outputs, the job that holds it is cancelled, and its files are deleted. It stays closed for ten
    minutes (409 for new work) and its files are deleted once more then, so nothing a late machine wrote
    remains.

    Args:
        ws (str):
        id (str):
        thread (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Problem]
    """

    kwargs = _get_kwargs(
        ws=ws,
        id=id,
        thread=thread,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    ws: str,
    id: str,
    thread: str,
    *,
    client: AuthenticatedClient | Client,
) -> Any | Problem | None:
    """Delete a thread's files in a volume (`threads/<thread>/`).

     Needs WRITE on the volume. In this order: the thread is closed to new saved results and committed
    outputs, the job that holds it is cancelled, and its files are deleted. It stays closed for ten
    minutes (409 for new work) and its files are deleted once more then, so nothing a late machine wrote
    remains.

    Args:
        ws (str):
        id (str):
        thread (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Problem
    """

    return sync_detailed(
        ws=ws,
        id=id,
        thread=thread,
        client=client,
    ).parsed


async def asyncio_detailed(
    ws: str,
    id: str,
    thread: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | Problem]:
    """Delete a thread's files in a volume (`threads/<thread>/`).

     Needs WRITE on the volume. In this order: the thread is closed to new saved results and committed
    outputs, the job that holds it is cancelled, and its files are deleted. It stays closed for ten
    minutes (409 for new work) and its files are deleted once more then, so nothing a late machine wrote
    remains.

    Args:
        ws (str):
        id (str):
        thread (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Problem]
    """

    kwargs = _get_kwargs(
        ws=ws,
        id=id,
        thread=thread,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    ws: str,
    id: str,
    thread: str,
    *,
    client: AuthenticatedClient | Client,
) -> Any | Problem | None:
    """Delete a thread's files in a volume (`threads/<thread>/`).

     Needs WRITE on the volume. In this order: the thread is closed to new saved results and committed
    outputs, the job that holds it is cancelled, and its files are deleted. It stays closed for ten
    minutes (409 for new work) and its files are deleted once more then, so nothing a late machine wrote
    remains.

    Args:
        ws (str):
        id (str):
        thread (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Problem
    """

    return (
        await asyncio_detailed(
            ws=ws,
            id=id,
            thread=thread,
            client=client,
        )
    ).parsed
