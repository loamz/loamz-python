from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.materialize_request import MaterializeRequest
from ...models.problem import Problem
from ...models.run_view import RunView
from ...types import UNSET, Response, Unset


def _get_kwargs(
    ws: str,
    id: str,
    *,
    body: MaterializeRequest | None | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspaces/{ws}/features/{id}/materialize".format(
            ws=quote(str(ws), safe=""),
            id=quote(str(id), safe=""),
        ),
    }

    if isinstance(body, MaterializeRequest):
        _kwargs["json"] = body.to_dict()
    else:
        _kwargs["json"] = body

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Problem | RunView | None:
    if response.status_code == 202:
        response_202 = RunView.from_dict(response.json())

        return response_202

    if response.status_code == 400:
        response_400 = Problem.from_dict(response.json())

        return response_400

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
) -> Response[Problem | RunView]:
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
    body: MaterializeRequest | None | Unset = UNSET,
) -> Response[Problem | RunView]:
    """Write a view's newest values to its online store. Requires MODIFY on the view, SELECT on its source
    and USE_CONNECTION.

     Queues a job as the caller that Feast runs in a sandbox; it reads the source table and writes the
    connection's PostgreSQL database through the egress door. Checked again when the job is leased.

    Args:
        ws (str):
        id (str):
        body (MaterializeRequest | None | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | RunView]
    """

    kwargs = _get_kwargs(
        ws=ws,
        id=id,
        body=body,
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
    body: MaterializeRequest | None | Unset = UNSET,
) -> Problem | RunView | None:
    """Write a view's newest values to its online store. Requires MODIFY on the view, SELECT on its source
    and USE_CONNECTION.

     Queues a job as the caller that Feast runs in a sandbox; it reads the source table and writes the
    connection's PostgreSQL database through the egress door. Checked again when the job is leased.

    Args:
        ws (str):
        id (str):
        body (MaterializeRequest | None | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | RunView
    """

    return sync_detailed(
        ws=ws,
        id=id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    ws: str,
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: MaterializeRequest | None | Unset = UNSET,
) -> Response[Problem | RunView]:
    """Write a view's newest values to its online store. Requires MODIFY on the view, SELECT on its source
    and USE_CONNECTION.

     Queues a job as the caller that Feast runs in a sandbox; it reads the source table and writes the
    connection's PostgreSQL database through the egress door. Checked again when the job is leased.

    Args:
        ws (str):
        id (str):
        body (MaterializeRequest | None | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | RunView]
    """

    kwargs = _get_kwargs(
        ws=ws,
        id=id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    ws: str,
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: MaterializeRequest | None | Unset = UNSET,
) -> Problem | RunView | None:
    """Write a view's newest values to its online store. Requires MODIFY on the view, SELECT on its source
    and USE_CONNECTION.

     Queues a job as the caller that Feast runs in a sandbox; it reads the source table and writes the
    connection's PostgreSQL database through the egress door. Checked again when the job is leased.

    Args:
        ws (str):
        id (str):
        body (MaterializeRequest | None | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | RunView
    """

    return (
        await asyncio_detailed(
            ws=ws,
            id=id,
            client=client,
            body=body,
        )
    ).parsed
