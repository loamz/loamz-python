from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.erase import Erase
from ...models.erase_task import EraseTask
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    org: str,
    *,
    body: Erase,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/orgs/{org}/erase".format(
            org=quote(str(org), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> EraseTask | Problem | None:
    if response.status_code == 202:
        response_202 = EraseTask.from_dict(response.json())

        return response_202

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
) -> Response[EraseTask | Problem]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org: str,
    *,
    client: AuthenticatedClient | Client,
    body: Erase,
) -> Response[EraseTask | Problem]:
    """Erase a person's data in this organization. Account admins.

     Queues a durable task that removes everything the person owns, their files, grants, workspace
    assignments and admin rights, and checks it is gone. The audit trail is kept and uses stable
    organization-scoped pseudonyms for identities.

    Args:
        org (str):
        body (Erase):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EraseTask | Problem]
    """

    kwargs = _get_kwargs(
        org=org,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org: str,
    *,
    client: AuthenticatedClient | Client,
    body: Erase,
) -> EraseTask | Problem | None:
    """Erase a person's data in this organization. Account admins.

     Queues a durable task that removes everything the person owns, their files, grants, workspace
    assignments and admin rights, and checks it is gone. The audit trail is kept and uses stable
    organization-scoped pseudonyms for identities.

    Args:
        org (str):
        body (Erase):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EraseTask | Problem
    """

    return sync_detailed(
        org=org,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    org: str,
    *,
    client: AuthenticatedClient | Client,
    body: Erase,
) -> Response[EraseTask | Problem]:
    """Erase a person's data in this organization. Account admins.

     Queues a durable task that removes everything the person owns, their files, grants, workspace
    assignments and admin rights, and checks it is gone. The audit trail is kept and uses stable
    organization-scoped pseudonyms for identities.

    Args:
        org (str):
        body (Erase):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EraseTask | Problem]
    """

    kwargs = _get_kwargs(
        org=org,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org: str,
    *,
    client: AuthenticatedClient | Client,
    body: Erase,
) -> EraseTask | Problem | None:
    """Erase a person's data in this organization. Account admins.

     Queues a durable task that removes everything the person owns, their files, grants, workspace
    assignments and admin rights, and checks it is gone. The audit trail is kept and uses stable
    organization-scoped pseudonyms for identities.

    Args:
        org (str):
        body (Erase):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EraseTask | Problem
    """

    return (
        await asyncio_detailed(
            org=org,
            client=client,
            body=body,
        )
    ).parsed
