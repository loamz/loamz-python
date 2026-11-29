from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.problem import Problem
from ...models.result_link import ResultLink
from ...types import Response


def _get_kwargs(
    ws: str,
    id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/workspaces/{ws}/runs/{id}/result".format(
            ws=quote(str(ws), safe=""),
            id=quote(str(id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Problem | ResultLink | None:
    if response.status_code == 200:
        response_200 = ResultLink.from_dict(response.json())

        return response_200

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
) -> Response[Problem | ResultLink]:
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
) -> Response[Problem | ResultLink]:
    """Get a short-lived address for a run's complete Arrow result.

     Requires current run-detail access. The address expires after a short time and is not included in
    run views.

    Args:
        ws (str):
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | ResultLink]
    """

    kwargs = _get_kwargs(
        ws=ws,
        id=id,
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
) -> Problem | ResultLink | None:
    """Get a short-lived address for a run's complete Arrow result.

     Requires current run-detail access. The address expires after a short time and is not included in
    run views.

    Args:
        ws (str):
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | ResultLink
    """

    return sync_detailed(
        ws=ws,
        id=id,
        client=client,
    ).parsed


async def asyncio_detailed(
    ws: str,
    id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Problem | ResultLink]:
    """Get a short-lived address for a run's complete Arrow result.

     Requires current run-detail access. The address expires after a short time and is not included in
    run views.

    Args:
        ws (str):
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | ResultLink]
    """

    kwargs = _get_kwargs(
        ws=ws,
        id=id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    ws: str,
    id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Problem | ResultLink | None:
    """Get a short-lived address for a run's complete Arrow result.

     Requires current run-detail access. The address expires after a short time and is not included in
    run views.

    Args:
        ws (str):
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | ResultLink
    """

    return (
        await asyncio_detailed(
            ws=ws,
            id=id,
            client=client,
        )
    ).parsed
