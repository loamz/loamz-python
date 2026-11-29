from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.editor_session import EditorSession
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    ws: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspaces/{ws}/ide/session".format(
            ws=quote(str(ws), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> EditorSession | Problem | None:
    if response.status_code == 200:
        response_200 = EditorSession.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = Problem.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = Problem.from_dict(response.json())

        return response_403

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
) -> Response[EditorSession | Problem]:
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
) -> Response[EditorSession | Problem]:
    """Open the caller's code editor in the workspace (a session), or renew it.

     The caller must be a person in the workspace. Replaces any session the caller had here: a new cookie
    and a new editor token (`et_…`, the person's rights in this workspace alone, 12 hours, handed to the
    editor and never returned). Sets the cookie `loamz_ide` (HttpOnly, Secure, SameSite=Strict, path
    `/ide/`) that the proxy's sign-in check reads. Answers `state` (`starting`, `running` or `failed`),
    `expires_ms` and `url` (`/ide/` on the same site). An editor token cannot open a session.

    Args:
        ws (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EditorSession | Problem]
    """

    kwargs = _get_kwargs(
        ws=ws,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    ws: str,
    *,
    client: AuthenticatedClient | Client,
) -> EditorSession | Problem | None:
    """Open the caller's code editor in the workspace (a session), or renew it.

     The caller must be a person in the workspace. Replaces any session the caller had here: a new cookie
    and a new editor token (`et_…`, the person's rights in this workspace alone, 12 hours, handed to the
    editor and never returned). Sets the cookie `loamz_ide` (HttpOnly, Secure, SameSite=Strict, path
    `/ide/`) that the proxy's sign-in check reads. Answers `state` (`starting`, `running` or `failed`),
    `expires_ms` and `url` (`/ide/` on the same site). An editor token cannot open a session.

    Args:
        ws (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EditorSession | Problem
    """

    return sync_detailed(
        ws=ws,
        client=client,
    ).parsed


async def asyncio_detailed(
    ws: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[EditorSession | Problem]:
    """Open the caller's code editor in the workspace (a session), or renew it.

     The caller must be a person in the workspace. Replaces any session the caller had here: a new cookie
    and a new editor token (`et_…`, the person's rights in this workspace alone, 12 hours, handed to the
    editor and never returned). Sets the cookie `loamz_ide` (HttpOnly, Secure, SameSite=Strict, path
    `/ide/`) that the proxy's sign-in check reads. Answers `state` (`starting`, `running` or `failed`),
    `expires_ms` and `url` (`/ide/` on the same site). An editor token cannot open a session.

    Args:
        ws (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EditorSession | Problem]
    """

    kwargs = _get_kwargs(
        ws=ws,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    ws: str,
    *,
    client: AuthenticatedClient | Client,
) -> EditorSession | Problem | None:
    """Open the caller's code editor in the workspace (a session), or renew it.

     The caller must be a person in the workspace. Replaces any session the caller had here: a new cookie
    and a new editor token (`et_…`, the person's rights in this workspace alone, 12 hours, handed to the
    editor and never returned). Sets the cookie `loamz_ide` (HttpOnly, Secure, SameSite=Strict, path
    `/ide/`) that the proxy's sign-in check reads. Answers `state` (`starting`, `running` or `failed`),
    `expires_ms` and `url` (`/ide/` on the same site). An editor token cannot open a session.

    Args:
        ws (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EditorSession | Problem
    """

    return (
        await asyncio_detailed(
            ws=ws,
            client=client,
        )
    ).parsed
