from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.erase_report import EraseReport
from ...models.erase_request import EraseRequest
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    ws: str,
    *,
    body: EraseRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspaces/{ws}/erasures".format(
            ws=quote(str(ws), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> EraseReport | Problem | None:
    if response.status_code == 200:
        response_200 = EraseReport.from_dict(response.json())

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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[EraseReport | Problem]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    ws: str,
    *,
    client: AuthenticatedClient | Client,
    body: EraseRequest,
) -> Response[EraseReport | Problem]:
    """Erase a person from the workspace: what they said goes, what the workspace keeps loses their name.
    Admins, or the person themselves.

     Cannot be undone. Run records keep their token counts, and the audit trail is not rewritten. If one
    of their conversations is still being answered it is told to stop and the answer is 409: ask again.

    Args:
        ws (str):
        body (EraseRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EraseReport | Problem]
    """

    kwargs = _get_kwargs(
        ws=ws,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    ws: str,
    *,
    client: AuthenticatedClient | Client,
    body: EraseRequest,
) -> EraseReport | Problem | None:
    """Erase a person from the workspace: what they said goes, what the workspace keeps loses their name.
    Admins, or the person themselves.

     Cannot be undone. Run records keep their token counts, and the audit trail is not rewritten. If one
    of their conversations is still being answered it is told to stop and the answer is 409: ask again.

    Args:
        ws (str):
        body (EraseRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EraseReport | Problem
    """

    return sync_detailed(
        ws=ws,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    ws: str,
    *,
    client: AuthenticatedClient | Client,
    body: EraseRequest,
) -> Response[EraseReport | Problem]:
    """Erase a person from the workspace: what they said goes, what the workspace keeps loses their name.
    Admins, or the person themselves.

     Cannot be undone. Run records keep their token counts, and the audit trail is not rewritten. If one
    of their conversations is still being answered it is told to stop and the answer is 409: ask again.

    Args:
        ws (str):
        body (EraseRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EraseReport | Problem]
    """

    kwargs = _get_kwargs(
        ws=ws,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    ws: str,
    *,
    client: AuthenticatedClient | Client,
    body: EraseRequest,
) -> EraseReport | Problem | None:
    """Erase a person from the workspace: what they said goes, what the workspace keeps loses their name.
    Admins, or the person themselves.

     Cannot be undone. Run records keep their token counts, and the audit trail is not rewritten. If one
    of their conversations is still being answered it is told to stop and the answer is 409: ask again.

    Args:
        ws (str):
        body (EraseRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EraseReport | Problem
    """

    return (
        await asyncio_detailed(
            ws=ws,
            client=client,
            body=body,
        )
    ).parsed
