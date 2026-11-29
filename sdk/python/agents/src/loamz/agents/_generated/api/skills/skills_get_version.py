from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.problem import Problem
from ...models.skill_detail import SkillDetail
from ...types import Response


def _get_kwargs(
    ws: str,
    name: str,
    version: int,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/workspaces/{ws}/skills/{name}/versions/{version}".format(
            ws=quote(str(ws), safe=""),
            name=quote(str(name), safe=""),
            version=quote(str(version), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Problem | SkillDetail | None:
    if response.status_code == 200:
        response_200 = SkillDetail.from_dict(response.json())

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
) -> Response[Problem | SkillDetail]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    ws: str,
    name: str,
    version: int,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Problem | SkillDetail]:
    """
    Args:
        ws (str):
        name (str):
        version (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | SkillDetail]
    """

    kwargs = _get_kwargs(
        ws=ws,
        name=name,
        version=version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    ws: str,
    name: str,
    version: int,
    *,
    client: AuthenticatedClient | Client,
) -> Problem | SkillDetail | None:
    """
    Args:
        ws (str):
        name (str):
        version (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | SkillDetail
    """

    return sync_detailed(
        ws=ws,
        name=name,
        version=version,
        client=client,
    ).parsed


async def asyncio_detailed(
    ws: str,
    name: str,
    version: int,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Problem | SkillDetail]:
    """
    Args:
        ws (str):
        name (str):
        version (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | SkillDetail]
    """

    kwargs = _get_kwargs(
        ws=ws,
        name=name,
        version=version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    ws: str,
    name: str,
    version: int,
    *,
    client: AuthenticatedClient | Client,
) -> Problem | SkillDetail | None:
    """
    Args:
        ws (str):
        name (str):
        version (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | SkillDetail
    """

    return (
        await asyncio_detailed(
            ws=ws,
            name=name,
            version=version,
            client=client,
        )
    ).parsed
