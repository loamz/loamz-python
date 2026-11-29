from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.new_organization import NewOrganization
from ...models.organization_created import OrganizationCreated
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    *,
    body: NewOrganization,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/orgs",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> OrganizationCreated | Problem | None:
    if response.status_code == 201:
        response_201 = OrganizationCreated.from_dict(response.json())

        return response_201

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

    if response.status_code == 503:
        response_503 = Problem.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[OrganizationCreated | Problem]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: NewOrganization,
) -> Response[OrganizationCreated | Problem]:
    """Make an organization and its first admin. Only the installation's admin (the Keycloak role
    `platform-admin`) can.

     The first admin is made in the directory if new, with a temporary password shown once in the answer;
    they must change it at their first sign-in. Asking again for an organization that exists is a
    conflict.

    Args:
        body (NewOrganization): What the installation's admin gives to make an organization.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[OrganizationCreated | Problem]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: NewOrganization,
) -> OrganizationCreated | Problem | None:
    """Make an organization and its first admin. Only the installation's admin (the Keycloak role
    `platform-admin`) can.

     The first admin is made in the directory if new, with a temporary password shown once in the answer;
    they must change it at their first sign-in. Asking again for an organization that exists is a
    conflict.

    Args:
        body (NewOrganization): What the installation's admin gives to make an organization.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        OrganizationCreated | Problem
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: NewOrganization,
) -> Response[OrganizationCreated | Problem]:
    """Make an organization and its first admin. Only the installation's admin (the Keycloak role
    `platform-admin`) can.

     The first admin is made in the directory if new, with a temporary password shown once in the answer;
    they must change it at their first sign-in. Asking again for an organization that exists is a
    conflict.

    Args:
        body (NewOrganization): What the installation's admin gives to make an organization.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[OrganizationCreated | Problem]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: NewOrganization,
) -> OrganizationCreated | Problem | None:
    """Make an organization and its first admin. Only the installation's admin (the Keycloak role
    `platform-admin`) can.

     The first admin is made in the directory if new, with a temporary password shown once in the answer;
    they must change it at their first sign-in. Asking again for an organization that exists is a
    conflict.

    Args:
        body (NewOrganization): What the installation's admin gives to make an organization.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        OrganizationCreated | Problem
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
