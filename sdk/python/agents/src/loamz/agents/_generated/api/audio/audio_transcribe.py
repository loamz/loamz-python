from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.problem import Problem
from ...models.transcript import Transcript
from ...types import UNSET, File, Response, Unset


def _get_kwargs(
    ws: str,
    *,
    body: File,
    filename: str | Unset = UNSET,
    model: str | Unset = UNSET,
    language: str | Unset = UNSET,
    prompt: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["filename"] = filename

    params["model"] = model

    params["language"] = language

    params["prompt"] = prompt

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/workspaces/{ws}/audio/transcriptions".format(
            ws=quote(str(ws), safe=""),
        ),
        "params": params,
    }

    _kwargs["content"] = body.payload
    headers["Content-Type"] = "application/octet-stream"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Problem | Transcript | None:
    if response.status_code == 200:
        response_200 = Transcript.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Problem.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = Problem.from_dict(response.json())

        return response_401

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
) -> Response[Problem | Transcript]:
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
    body: File,
    filename: str | Unset = UNSET,
    model: str | Unset = UNSET,
    language: str | Unset = UNSET,
    prompt: str | Unset = UNSET,
) -> Response[Problem | Transcript]:
    """Turns a recording into text.

    Args:
        ws (str):
        filename (str | Unset):
        model (str | Unset):
        language (str | Unset):
        prompt (str | Unset):
        body (File): Raw bytes in a request or answer (a file, a recording, speech): described as
            a binary string, so generated clients send and
            receive bytes, not a list of numbers. Only the `OpenAPI` document uses it.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | Transcript]
    """

    kwargs = _get_kwargs(
        ws=ws,
        body=body,
        filename=filename,
        model=model,
        language=language,
        prompt=prompt,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    ws: str,
    *,
    client: AuthenticatedClient | Client,
    body: File,
    filename: str | Unset = UNSET,
    model: str | Unset = UNSET,
    language: str | Unset = UNSET,
    prompt: str | Unset = UNSET,
) -> Problem | Transcript | None:
    """Turns a recording into text.

    Args:
        ws (str):
        filename (str | Unset):
        model (str | Unset):
        language (str | Unset):
        prompt (str | Unset):
        body (File): Raw bytes in a request or answer (a file, a recording, speech): described as
            a binary string, so generated clients send and
            receive bytes, not a list of numbers. Only the `OpenAPI` document uses it.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | Transcript
    """

    return sync_detailed(
        ws=ws,
        client=client,
        body=body,
        filename=filename,
        model=model,
        language=language,
        prompt=prompt,
    ).parsed


async def asyncio_detailed(
    ws: str,
    *,
    client: AuthenticatedClient | Client,
    body: File,
    filename: str | Unset = UNSET,
    model: str | Unset = UNSET,
    language: str | Unset = UNSET,
    prompt: str | Unset = UNSET,
) -> Response[Problem | Transcript]:
    """Turns a recording into text.

    Args:
        ws (str):
        filename (str | Unset):
        model (str | Unset):
        language (str | Unset):
        prompt (str | Unset):
        body (File): Raw bytes in a request or answer (a file, a recording, speech): described as
            a binary string, so generated clients send and
            receive bytes, not a list of numbers. Only the `OpenAPI` document uses it.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | Transcript]
    """

    kwargs = _get_kwargs(
        ws=ws,
        body=body,
        filename=filename,
        model=model,
        language=language,
        prompt=prompt,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    ws: str,
    *,
    client: AuthenticatedClient | Client,
    body: File,
    filename: str | Unset = UNSET,
    model: str | Unset = UNSET,
    language: str | Unset = UNSET,
    prompt: str | Unset = UNSET,
) -> Problem | Transcript | None:
    """Turns a recording into text.

    Args:
        ws (str):
        filename (str | Unset):
        model (str | Unset):
        language (str | Unset):
        prompt (str | Unset):
        body (File): Raw bytes in a request or answer (a file, a recording, speech): described as
            a binary string, so generated clients send and
            receive bytes, not a list of numbers. Only the `OpenAPI` document uses it.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | Transcript
    """

    return (
        await asyncio_detailed(
            ws=ws,
            client=client,
            body=body,
            filename=filename,
            model=model,
            language=language,
            prompt=prompt,
        )
    ).parsed
