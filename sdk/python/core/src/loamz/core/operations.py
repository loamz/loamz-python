"""The generated calls of a product, run on the shared transport.

A product's `_generated` package (made from its API description by `contracts/generate.sh`) knows how to build each request and read
each answer. It does not know how to sign in, retry or report an error: the transport does, so a call made through here is
authenticated, retried when it is safe to, traced, and fails with the same typed errors as every other call.

    client.api.agents_list("w1")                      # -> AgentList
    client.api.agents_create("w1", body=NewAgent(...))  # -> AgentView
"""

from __future__ import annotations

import importlib
import pkgutil
from types import ModuleType
from typing import Any

from loamz.core.transport import AsyncTransport, SyncTransport


class _Accept:
    """What a generated answer reader asks of its client: errors were already raised by the transport."""

    raise_on_unexpected_status = True


def _index(package: str) -> dict[str, str]:
    """Operation name -> module, from the files of `<package>.api.<tag>.<operation>`."""
    api = importlib.import_module(f"{package}.api")
    found: dict[str, str] = {}
    for tag in pkgutil.iter_modules(api.__path__):
        if not tag.ispkg:
            continue
        tag_package = importlib.import_module(f"{package}.api.{tag.name}")
        for op in pkgutil.iter_modules(tag_package.__path__):
            found[op.name] = f"{package}.api.{tag.name}.{op.name}"
    return found


class _Base:
    def __init__(self, transport: Any, package: str, streaming: frozenset[str]) -> None:
        self._transport = transport
        self._package = package
        self._streaming = streaming
        self._modules: dict[str, str] | None = None

    def _module(self, name: str) -> ModuleType:
        if name.startswith("_"):
            raise AttributeError(name)
        if self._modules is None:
            self._modules = _index(self._package)
        if name in self._streaming:
            raise AttributeError(
                f"{name} streams its answer: use the client's own method for it, not api.{name}"
            )
        path = self._modules.get(name)
        if path is None:
            raise AttributeError(f"there is no operation named {name}")
        return importlib.import_module(path)

    def __dir__(self) -> list[str]:
        if self._modules is None:
            self._modules = _index(self._package)
        return sorted(set(self._modules) - self._streaming)


class Operations(_Base):
    """Every operation of a product as a method named by its operation id."""

    def __init__(
        self, transport: SyncTransport, package: str, streaming: frozenset[str] = frozenset()
    ) -> None:
        super().__init__(transport, package, streaming)

    def __getattr__(self, name: str) -> Any:
        module = self._module(name)

        def call(*args: Any, **kwargs: Any) -> Any:
            request = module._get_kwargs(*args, **kwargs)
            method, url = request.pop("method").upper(), request.pop("url")
            response = self._transport.check(self._transport.send(method, url, **request))
            return module._parse_response(client=_Accept, response=response)

        call.__name__ = name
        call.__doc__ = module.__doc__ or (module._get_kwargs.__doc__)
        return call


class AsyncOperations(_Base):
    """The async twin of `Operations`."""

    def __init__(
        self, transport: AsyncTransport, package: str, streaming: frozenset[str] = frozenset()
    ) -> None:
        super().__init__(transport, package, streaming)

    def __getattr__(self, name: str) -> Any:
        module = self._module(name)

        async def call(*args: Any, **kwargs: Any) -> Any:
            request = module._get_kwargs(*args, **kwargs)
            method, url = request.pop("method").upper(), request.pop("url")
            response = await self._transport.check(
                await self._transport.send(method, url, **request)
            )
            return module._parse_response(client=_Accept, response=response)

        call.__name__ = name
        return call
