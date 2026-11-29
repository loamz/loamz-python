from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.pipelines import Pipelines
from ...types import Response


def _get_kwargs(
    ws: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/workspaces/{ws}/pipelines".format(
            ws=quote(str(ws), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Pipelines | None:
    if response.status_code == 200:
        response_200 = Pipelines.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Pipelines]:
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
) -> Response[Pipelines]:
    """List pipelines in a workspace with their overview status

     Each item has `state`: `starting` (made, and Airflow has not read its file yet: a few seconds),
    `active` or `paused`; `paused` stays as a boolean. `tags` are the definition's labels (at most 10,
    each 1 to 40 of a-z, 0-9, `-_.:`); `failed_runs_24h` counts its runs that failed in the last 24
    hours; `recent_runs` is the states of its newest five runs, newest first (`success`, `failed`,
    `running`, `queued`), for the dots. `?state=` takes `starting`, `active`, `paused` or a last run
    state. A pipeline is active from the moment it is made. The answer also has `summary` over every
    pipeline the caller can see, whatever the filters: `total`, `paused`, `starting`, `running` (newest
    run running or queued), `failed_pipelines_24h` and `failed_runs_24h` (runs that failed in the last
    24 hours).

    Args:
        ws (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Pipelines]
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
) -> Pipelines | None:
    """List pipelines in a workspace with their overview status

     Each item has `state`: `starting` (made, and Airflow has not read its file yet: a few seconds),
    `active` or `paused`; `paused` stays as a boolean. `tags` are the definition's labels (at most 10,
    each 1 to 40 of a-z, 0-9, `-_.:`); `failed_runs_24h` counts its runs that failed in the last 24
    hours; `recent_runs` is the states of its newest five runs, newest first (`success`, `failed`,
    `running`, `queued`), for the dots. `?state=` takes `starting`, `active`, `paused` or a last run
    state. A pipeline is active from the moment it is made. The answer also has `summary` over every
    pipeline the caller can see, whatever the filters: `total`, `paused`, `starting`, `running` (newest
    run running or queued), `failed_pipelines_24h` and `failed_runs_24h` (runs that failed in the last
    24 hours).

    Args:
        ws (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Pipelines
    """

    return sync_detailed(
        ws=ws,
        client=client,
    ).parsed


async def asyncio_detailed(
    ws: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Pipelines]:
    """List pipelines in a workspace with their overview status

     Each item has `state`: `starting` (made, and Airflow has not read its file yet: a few seconds),
    `active` or `paused`; `paused` stays as a boolean. `tags` are the definition's labels (at most 10,
    each 1 to 40 of a-z, 0-9, `-_.:`); `failed_runs_24h` counts its runs that failed in the last 24
    hours; `recent_runs` is the states of its newest five runs, newest first (`success`, `failed`,
    `running`, `queued`), for the dots. `?state=` takes `starting`, `active`, `paused` or a last run
    state. A pipeline is active from the moment it is made. The answer also has `summary` over every
    pipeline the caller can see, whatever the filters: `total`, `paused`, `starting`, `running` (newest
    run running or queued), `failed_pipelines_24h` and `failed_runs_24h` (runs that failed in the last
    24 hours).

    Args:
        ws (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Pipelines]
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
) -> Pipelines | None:
    """List pipelines in a workspace with their overview status

     Each item has `state`: `starting` (made, and Airflow has not read its file yet: a few seconds),
    `active` or `paused`; `paused` stays as a boolean. `tags` are the definition's labels (at most 10,
    each 1 to 40 of a-z, 0-9, `-_.:`); `failed_runs_24h` counts its runs that failed in the last 24
    hours; `recent_runs` is the states of its newest five runs, newest first (`success`, `failed`,
    `running`, `queued`), for the dots. `?state=` takes `starting`, `active`, `paused` or a last run
    state. A pipeline is active from the moment it is made. The answer also has `summary` over every
    pipeline the caller can see, whatever the filters: `total`, `paused`, `starting`, `running` (newest
    run running or queued), `failed_pipelines_24h` and `failed_runs_24h` (runs that failed in the last
    24 hours).

    Args:
        ws (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Pipelines
    """

    return (
        await asyncio_detailed(
            ws=ws,
            client=client,
        )
    ).parsed
