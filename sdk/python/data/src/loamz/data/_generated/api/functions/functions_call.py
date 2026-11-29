from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.call import Call
from ...models.function_call import FunctionCall
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    ws: str,
    id: str,
    *,
    body: Call,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspaces/{ws}/functions/{id}/call".format(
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
) -> FunctionCall | Problem | None:
    if response.status_code == 200:
        response_200 = FunctionCall.from_dict(response.json())

        return response_200

    if response.status_code == 202:
        response_202 = FunctionCall.from_dict(response.json())

        return response_202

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
) -> Response[FunctionCall | Problem]:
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
    body: Call,
) -> Response[FunctionCall | Problem]:
    """Call a function as the caller

     Requires EXECUTE and the caller's own rights on every input. Arguments are limited to 64 KiB; at
    most eight calls per caller may be active.

    Args:
        ws (str):
        id (str):
        body (Call):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[FunctionCall | Problem]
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
    body: Call,
) -> FunctionCall | Problem | None:
    """Call a function as the caller

     Requires EXECUTE and the caller's own rights on every input. Arguments are limited to 64 KiB; at
    most eight calls per caller may be active.

    Args:
        ws (str):
        id (str):
        body (Call):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        FunctionCall | Problem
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
    body: Call,
) -> Response[FunctionCall | Problem]:
    """Call a function as the caller

     Requires EXECUTE and the caller's own rights on every input. Arguments are limited to 64 KiB; at
    most eight calls per caller may be active.

    Args:
        ws (str):
        id (str):
        body (Call):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[FunctionCall | Problem]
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
    body: Call,
) -> FunctionCall | Problem | None:
    """Call a function as the caller

     Requires EXECUTE and the caller's own rights on every input. Arguments are limited to 64 KiB; at
    most eight calls per caller may be active.

    Args:
        ws (str):
        id (str):
        body (Call):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        FunctionCall | Problem
    """

    return (
        await asyncio_detailed(
            ws=ws,
            id=id,
            client=client,
            body=body,
        )
    ).parsed
