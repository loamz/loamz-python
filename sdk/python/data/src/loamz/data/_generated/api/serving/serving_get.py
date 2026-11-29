from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.problem import Problem
from ...models.serving_endpoint import ServingEndpoint
from ...types import Response


def _get_kwargs(
    ws: str,
    id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/workspaces/{ws}/serving/{id}".format(
            ws=quote(str(ws), safe=""),
            id=quote(str(id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Problem | ServingEndpoint | None:
    if response.status_code == 200:
        response_200 = ServingEndpoint.from_dict(response.json())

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
) -> Response[Problem | ServingEndpoint]:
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
) -> Response[Problem | ServingEndpoint]:
    """Read a serving endpoint definition and current state. Requires SELECT.

     last_request_ms is the latest call time. requests_24h and errors_24h cover the previous 24 hours.
    p50_ms and p95_ms are nearest-rank latencies over completed calls in that window. Time and latency
    fields are null when unavailable. served_version is the model version the current run loaded (an
    alias is fixed to one version at the run's first request for files), null until then.

    Args:
        ws (str):
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | ServingEndpoint]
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
) -> Problem | ServingEndpoint | None:
    """Read a serving endpoint definition and current state. Requires SELECT.

     last_request_ms is the latest call time. requests_24h and errors_24h cover the previous 24 hours.
    p50_ms and p95_ms are nearest-rank latencies over completed calls in that window. Time and latency
    fields are null when unavailable. served_version is the model version the current run loaded (an
    alias is fixed to one version at the run's first request for files), null until then.

    Args:
        ws (str):
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | ServingEndpoint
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
) -> Response[Problem | ServingEndpoint]:
    """Read a serving endpoint definition and current state. Requires SELECT.

     last_request_ms is the latest call time. requests_24h and errors_24h cover the previous 24 hours.
    p50_ms and p95_ms are nearest-rank latencies over completed calls in that window. Time and latency
    fields are null when unavailable. served_version is the model version the current run loaded (an
    alias is fixed to one version at the run's first request for files), null until then.

    Args:
        ws (str):
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | ServingEndpoint]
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
) -> Problem | ServingEndpoint | None:
    """Read a serving endpoint definition and current state. Requires SELECT.

     last_request_ms is the latest call time. requests_24h and errors_24h cover the previous 24 hours.
    p50_ms and p95_ms are nearest-rank latencies over completed calls in that window. Time and latency
    fields are null when unavailable. served_version is the model version the current run loaded (an
    alias is fixed to one version at the run's first request for files), null until then.

    Args:
        ws (str):
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | ServingEndpoint
    """

    return (
        await asyncio_detailed(
            ws=ws,
            id=id,
            client=client,
        )
    ).parsed
