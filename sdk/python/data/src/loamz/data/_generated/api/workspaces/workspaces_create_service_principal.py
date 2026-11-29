from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.principal_created import PrincipalCreated
from ...models.problem import Problem
from ...models.workspace_name import WorkspaceName
from ...types import Response


def _get_kwargs(
    ws: str,
    *,
    body: WorkspaceName,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspaces/{ws}/service-principals".format(
            ws=quote(str(ws), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> PrincipalCreated | Problem | None:
    if response.status_code == 201:
        response_201 = PrincipalCreated.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = Problem.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = Problem.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = Problem.from_dict(response.json())

        return response_403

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
) -> Response[PrincipalCreated | Problem]:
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
    body: WorkspaceName,
) -> Response[PrincipalCreated | Problem]:
    """Make a service principal (a BI tool, an ML app, a pipeline) of this workspace. Workspace admins.

     Its token is in the answer, once. It starts with `lsp_`, is sent as a bearer token like any other,
    and opens only this workspace. The principal is `sp:<id>`; give it grants and entitlements like
    anyone's.

    Args:
        ws (str):
        body (WorkspaceName):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PrincipalCreated | Problem]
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
    body: WorkspaceName,
) -> PrincipalCreated | Problem | None:
    """Make a service principal (a BI tool, an ML app, a pipeline) of this workspace. Workspace admins.

     Its token is in the answer, once. It starts with `lsp_`, is sent as a bearer token like any other,
    and opens only this workspace. The principal is `sp:<id>`; give it grants and entitlements like
    anyone's.

    Args:
        ws (str):
        body (WorkspaceName):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PrincipalCreated | Problem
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
    body: WorkspaceName,
) -> Response[PrincipalCreated | Problem]:
    """Make a service principal (a BI tool, an ML app, a pipeline) of this workspace. Workspace admins.

     Its token is in the answer, once. It starts with `lsp_`, is sent as a bearer token like any other,
    and opens only this workspace. The principal is `sp:<id>`; give it grants and entitlements like
    anyone's.

    Args:
        ws (str):
        body (WorkspaceName):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PrincipalCreated | Problem]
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
    body: WorkspaceName,
) -> PrincipalCreated | Problem | None:
    """Make a service principal (a BI tool, an ML app, a pipeline) of this workspace. Workspace admins.

     Its token is in the answer, once. It starts with `lsp_`, is sent as a bearer token like any other,
    and opens only this workspace. The principal is `sp:<id>`; give it grants and entitlements like
    anyone's.

    Args:
        ws (str):
        body (WorkspaceName):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PrincipalCreated | Problem
    """

    return (
        await asyncio_detailed(
            ws=ws,
            client=client,
            body=body,
        )
    ).parsed
