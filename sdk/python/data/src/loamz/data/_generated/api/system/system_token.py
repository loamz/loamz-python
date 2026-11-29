from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.problem import Problem
from ...models.token_answer import TokenAnswer
from ...models.token_request import TokenRequest
from ...types import Response


def _get_kwargs(
    *,
    body: TokenRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/auth/token",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Problem | TokenAnswer | None:
    if response.status_code == 200:
        response_200 = TokenAnswer.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Problem.from_dict(response.json())

        return response_400

    if response.status_code == 502:
        response_502 = Problem.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = Problem.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Problem | TokenAnswer]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: TokenRequest,
) -> Response[Problem | TokenAnswer]:
    """The sign-in token exchange, done by the server for the browser.

     Every workspace is its own website, and the identity provider only lets exact addresses call its
    token endpoint from a page. The page asks its own server, which asks the identity provider directly.
    Only `authorization_code` (with `code`, `redirect_uri`, `code_verifier`) and `refresh_token` pass,
    always as the `loamz-data` client. Needs no token: it is how a page gets one.

    Args:
        body (TokenRequest): What a page may ask the sign-in service for through us. Nothing else
            is accepted, and the client is always ours.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | TokenAnswer]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: TokenRequest,
) -> Problem | TokenAnswer | None:
    """The sign-in token exchange, done by the server for the browser.

     Every workspace is its own website, and the identity provider only lets exact addresses call its
    token endpoint from a page. The page asks its own server, which asks the identity provider directly.
    Only `authorization_code` (with `code`, `redirect_uri`, `code_verifier`) and `refresh_token` pass,
    always as the `loamz-data` client. Needs no token: it is how a page gets one.

    Args:
        body (TokenRequest): What a page may ask the sign-in service for through us. Nothing else
            is accepted, and the client is always ours.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | TokenAnswer
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: TokenRequest,
) -> Response[Problem | TokenAnswer]:
    """The sign-in token exchange, done by the server for the browser.

     Every workspace is its own website, and the identity provider only lets exact addresses call its
    token endpoint from a page. The page asks its own server, which asks the identity provider directly.
    Only `authorization_code` (with `code`, `redirect_uri`, `code_verifier`) and `refresh_token` pass,
    always as the `loamz-data` client. Needs no token: it is how a page gets one.

    Args:
        body (TokenRequest): What a page may ask the sign-in service for through us. Nothing else
            is accepted, and the client is always ours.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | TokenAnswer]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: TokenRequest,
) -> Problem | TokenAnswer | None:
    """The sign-in token exchange, done by the server for the browser.

     Every workspace is its own website, and the identity provider only lets exact addresses call its
    token endpoint from a page. The page asks its own server, which asks the identity provider directly.
    Only `authorization_code` (with `code`, `redirect_uri`, `code_verifier`) and `refresh_token` pass,
    always as the `loamz-data` client. Needs no token: it is how a page gets one.

    Args:
        body (TokenRequest): What a page may ask the sign-in service for through us. Nothing else
            is accepted, and the client is always ours.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | TokenAnswer
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
