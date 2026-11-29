from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.import_request import ImportRequest
from ...models.problem import Problem
from ...models.run_view import RunView
from ...types import Response


def _get_kwargs(
    ws: str,
    *,
    body: ImportRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspaces/{ws}/imports".format(
            ws=quote(str(ws), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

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
) -> Response[Problem | RunView]:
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
    body: ImportRequest,
) -> Response[Problem | RunView]:
    """Bring a file in as a table. A job the server writes runs on the workspace's compute, reads the file
    (from a volume, or downloaded by the machine from an https address) and writes the table through the
    catalog. Needs READ on the volume and CREATE TABLE on the schema (MODIFY to append or replace).
    Answers 202 with the run.

    Args:
        ws (str):
        body (ImportRequest): What a person asks for to bring a file in as a table. The file is a
            volume's file (`volume` and `path`), or an address that the
            machine downloads (`url`): exactly one of the two.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | RunView]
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
    body: ImportRequest,
) -> Problem | RunView | None:
    """Bring a file in as a table. A job the server writes runs on the workspace's compute, reads the file
    (from a volume, or downloaded by the machine from an https address) and writes the table through the
    catalog. Needs READ on the volume and CREATE TABLE on the schema (MODIFY to append or replace).
    Answers 202 with the run.

    Args:
        ws (str):
        body (ImportRequest): What a person asks for to bring a file in as a table. The file is a
            volume's file (`volume` and `path`), or an address that the
            machine downloads (`url`): exactly one of the two.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | RunView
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
    body: ImportRequest,
) -> Response[Problem | RunView]:
    """Bring a file in as a table. A job the server writes runs on the workspace's compute, reads the file
    (from a volume, or downloaded by the machine from an https address) and writes the table through the
    catalog. Needs READ on the volume and CREATE TABLE on the schema (MODIFY to append or replace).
    Answers 202 with the run.

    Args:
        ws (str):
        body (ImportRequest): What a person asks for to bring a file in as a table. The file is a
            volume's file (`volume` and `path`), or an address that the
            machine downloads (`url`): exactly one of the two.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | RunView]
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
    body: ImportRequest,
) -> Problem | RunView | None:
    """Bring a file in as a table. A job the server writes runs on the workspace's compute, reads the file
    (from a volume, or downloaded by the machine from an https address) and writes the table through the
    catalog. Needs READ on the volume and CREATE TABLE on the schema (MODIFY to append or replace).
    Answers 202 with the run.

    Args:
        ws (str):
        body (ImportRequest): What a person asks for to bring a file in as a table. The file is a
            volume's file (`volume` and `path`), or an address that the
            machine downloads (`url`): exactly one of the two.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | RunView
    """

    return (
        await asyncio_detailed(
            ws=ws,
            client=client,
            body=body,
        )
    ).parsed
