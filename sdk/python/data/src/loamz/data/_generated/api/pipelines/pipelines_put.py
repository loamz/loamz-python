from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.pipeline_definition import PipelineDefinition
from ...models.pipeline_updated import PipelineUpdated
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    ws: str,
    id: str,
    *,
    body: PipelineDefinition,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/v1/workspaces/{ws}/pipelines/{id}".format(
            ws=quote(str(ws), safe=""),
            id=quote(str(id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> PipelineUpdated | Problem | None:
    if response.status_code == 200:
        response_200 = PipelineUpdated.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Problem.from_dict(response.json())

        return response_400

    if response.status_code == 404:
        response_404 = Problem.from_dict(response.json())

        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[PipelineUpdated | Problem]:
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
    body: PipelineDefinition,
) -> Response[PipelineUpdated | Problem]:
    """Replace a pipeline's definition

     Needs MODIFY. The definition is checked against the published limits (50 steps, 200 dependencies, no
    cycles, five-field cron) and Airflow's file is written again.

    Args:
        ws (str):
        id (str):
        body (PipelineDefinition):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PipelineUpdated | Problem]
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
    body: PipelineDefinition,
) -> PipelineUpdated | Problem | None:
    """Replace a pipeline's definition

     Needs MODIFY. The definition is checked against the published limits (50 steps, 200 dependencies, no
    cycles, five-field cron) and Airflow's file is written again.

    Args:
        ws (str):
        id (str):
        body (PipelineDefinition):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PipelineUpdated | Problem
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
    body: PipelineDefinition,
) -> Response[PipelineUpdated | Problem]:
    """Replace a pipeline's definition

     Needs MODIFY. The definition is checked against the published limits (50 steps, 200 dependencies, no
    cycles, five-field cron) and Airflow's file is written again.

    Args:
        ws (str):
        id (str):
        body (PipelineDefinition):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PipelineUpdated | Problem]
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
    body: PipelineDefinition,
) -> PipelineUpdated | Problem | None:
    """Replace a pipeline's definition

     Needs MODIFY. The definition is checked against the published limits (50 steps, 200 dependencies, no
    cycles, five-field cron) and Airflow's file is written again.

    Args:
        ws (str):
        id (str):
        body (PipelineDefinition):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PipelineUpdated | Problem
    """

    return (
        await asyncio_detailed(
            ws=ws,
            id=id,
            client=client,
            body=body,
        )
    ).parsed
