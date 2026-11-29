from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.gateway_usage import GatewayUsage
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    ws: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/workspaces/{ws}/gateway/usage".format(
            ws=quote(str(ws), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> GatewayUsage | Problem | None:
    if response.status_code == 200:
        response_200 = GatewayUsage.from_dict(response.json())

        return response_200

    if response.status_code == 404:
        response_404 = Problem.from_dict(response.json())

        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[GatewayUsage | Problem]:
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
) -> Response[GatewayUsage | Problem]:
    """Gateway usage by person, endpoint or day

     Query `by` (person, endpoint, day), `since_ms`, `until_ms` (default the last 30 days). Workspace
    admins see everyone's; a member sees only their own. Counted once per call from MLflow's traces;
    cost is estimated from token counts with a price table (0 for a model with no price).

    Args:
        ws (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GatewayUsage | Problem]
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
) -> GatewayUsage | Problem | None:
    """Gateway usage by person, endpoint or day

     Query `by` (person, endpoint, day), `since_ms`, `until_ms` (default the last 30 days). Workspace
    admins see everyone's; a member sees only their own. Counted once per call from MLflow's traces;
    cost is estimated from token counts with a price table (0 for a model with no price).

    Args:
        ws (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GatewayUsage | Problem
    """

    return sync_detailed(
        ws=ws,
        client=client,
    ).parsed


async def asyncio_detailed(
    ws: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[GatewayUsage | Problem]:
    """Gateway usage by person, endpoint or day

     Query `by` (person, endpoint, day), `since_ms`, `until_ms` (default the last 30 days). Workspace
    admins see everyone's; a member sees only their own. Counted once per call from MLflow's traces;
    cost is estimated from token counts with a price table (0 for a model with no price).

    Args:
        ws (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GatewayUsage | Problem]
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
) -> GatewayUsage | Problem | None:
    """Gateway usage by person, endpoint or day

     Query `by` (person, endpoint, day), `since_ms`, `until_ms` (default the last 30 days). Workspace
    admins see everyone's; a member sees only their own. Counted once per call from MLflow's traces;
    cost is estimated from token counts with a price table (0 for a model with no price).

    Args:
        ws (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GatewayUsage | Problem
    """

    return (
        await asyncio_detailed(
            ws=ws,
            client=client,
        )
    ).parsed
