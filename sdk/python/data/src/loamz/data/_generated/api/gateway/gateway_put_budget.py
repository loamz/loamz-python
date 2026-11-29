from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.budget_body import BudgetBody
from ...models.gateway_budget import GatewayBudget
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    ws: str,
    *,
    body: BudgetBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/v1/workspaces/{ws}/gateway/budgets".format(
            ws=quote(str(ws), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> GatewayBudget | Problem | None:
    if response.status_code == 200:
        response_200 = GatewayBudget.from_dict(response.json())

        return response_200

    if response.status_code == 201:
        response_201 = GatewayBudget.from_dict(response.json())

        return response_201

    if response.status_code == 404:
        response_404 = Problem.from_dict(response.json())

        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[GatewayBudget | Problem]:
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
    body: BudgetBody,
) -> Response[GatewayBudget | Problem]:
    """Create a budget, or replace it when `id` is given (workspace admins)

     `{id?, scope: workspace|person|endpoint, target (user:<id> or an endpoint id), amount_usd, period:
    day|week|month, action: alert|reject}`. Spend is what the rollup counted, so it can lag about half a
    minute; `reject` answers 429 once the window's spend reaches the amount.

    Args:
        ws (str):
        body (BudgetBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GatewayBudget | Problem]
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
    body: BudgetBody,
) -> GatewayBudget | Problem | None:
    """Create a budget, or replace it when `id` is given (workspace admins)

     `{id?, scope: workspace|person|endpoint, target (user:<id> or an endpoint id), amount_usd, period:
    day|week|month, action: alert|reject}`. Spend is what the rollup counted, so it can lag about half a
    minute; `reject` answers 429 once the window's spend reaches the amount.

    Args:
        ws (str):
        body (BudgetBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GatewayBudget | Problem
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
    body: BudgetBody,
) -> Response[GatewayBudget | Problem]:
    """Create a budget, or replace it when `id` is given (workspace admins)

     `{id?, scope: workspace|person|endpoint, target (user:<id> or an endpoint id), amount_usd, period:
    day|week|month, action: alert|reject}`. Spend is what the rollup counted, so it can lag about half a
    minute; `reject` answers 429 once the window's spend reaches the amount.

    Args:
        ws (str):
        body (BudgetBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GatewayBudget | Problem]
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
    body: BudgetBody,
) -> GatewayBudget | Problem | None:
    """Create a budget, or replace it when `id` is given (workspace admins)

     `{id?, scope: workspace|person|endpoint, target (user:<id> or an endpoint id), amount_usd, period:
    day|week|month, action: alert|reject}`. Spend is what the rollup counted, so it can lag about half a
    minute; `reject` answers 429 once the window's spend reaches the amount.

    Args:
        ws (str):
        body (BudgetBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GatewayBudget | Problem
    """

    return (
        await asyncio_detailed(
            ws=ws,
            client=client,
            body=body,
        )
    ).parsed
