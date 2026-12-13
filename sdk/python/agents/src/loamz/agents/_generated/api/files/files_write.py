from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.problem import Problem
from ...types import File, Response


def _get_kwargs(
    ws: str,
    volume: str,
    path: str,
    *,
    body: File,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/v1/workspaces/{ws}/files/{volume}/{path}".format(
            ws=quote(str(ws), safe=""),
            volume=quote(str(volume), safe=""),
            path=quote(str(path), safe=""),
        ),
    }

    _kwargs["content"] = body.payload
    headers["Content-Type"] = "application/octet-stream"

    _kwargs["headers"] = headers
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

    if response.status_code == 429:
        response_429 = Problem.from_dict(response.json())

        return response_429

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
    volume: str,
    path: str,
    *,
    client: AuthenticatedClient | Client,
    body: File,
) -> Response[Any | Problem]:
    """Write a file (at most 20 MiB), replacing one of the same name. Members.

    Args:
        ws (str):
        volume (str):
        path (str):
        body (File): Raw bytes in a request or answer (a file, a recording, speech): described as
            a binary string, so generated clients send and
            receive bytes, not a list of numbers. Only the `OpenAPI` document uses it.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Problem]
    """

    kwargs = _get_kwargs(
        ws=ws,
        volume=volume,
        path=path,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    ws: str,
    volume: str,
    path: str,
    *,
    client: AuthenticatedClient | Client,
    body: File,
) -> Any | Problem | None:
    """Write a file (at most 20 MiB), replacing one of the same name. Members.

    Args:
        ws (str):
        volume (str):
        path (str):
        body (File): Raw bytes in a request or answer (a file, a recording, speech): described as
            a binary string, so generated clients send and
            receive bytes, not a list of numbers. Only the `OpenAPI` document uses it.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Problem
    """

    return sync_detailed(
        ws=ws,
        volume=volume,
        path=path,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    ws: str,
    volume: str,
    path: str,
    *,
    client: AuthenticatedClient | Client,
    body: File,
) -> Response[Any | Problem]:
    """Write a file (at most 20 MiB), replacing one of the same name. Members.

    Args:
        ws (str):
        volume (str):
        path (str):
        body (File): Raw bytes in a request or answer (a file, a recording, speech): described as
            a binary string, so generated clients send and
            receive bytes, not a list of numbers. Only the `OpenAPI` document uses it.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Problem]
    """

    kwargs = _get_kwargs(
        ws=ws,
        volume=volume,
        path=path,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    ws: str,
    volume: str,
    path: str,
    *,
    client: AuthenticatedClient | Client,
    body: File,
) -> Any | Problem | None:
    """Write a file (at most 20 MiB), replacing one of the same name. Members.

    Args:
        ws (str):
        volume (str):
        path (str):
        body (File): Raw bytes in a request or answer (a file, a recording, speech): described as
            a binary string, so generated clients send and
            receive bytes, not a list of numbers. Only the `OpenAPI` document uses it.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Problem
    """

    return (
        await asyncio_detailed(
            ws=ws,
            volume=volume,
            path=path,
            client=client,
            body=body,
        )
    ).parsed
