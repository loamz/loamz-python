from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="RunView")


@_attrs_define
class RunView:
    """
    Attributes:
        cancelling (bool):
        created_ms (int):
        error (str):
        exit_code (int):
        finished_ms (int):
        id (str):
        kind (str):
        on_behalf_of (str):
        queued_ms (int):
        requested_by (str):
        run_ms (int):
        started_ms (int):
        state (str):
        target_id (str):
        title (str):
        result (Any | Unset):
        result_access (None | str | Unset):
        spec (Any | Unset):
        stderr (None | str | Unset):
        stdout (None | str | Unset):
    """

    cancelling: bool
    created_ms: int
    error: str
    exit_code: int
    finished_ms: int
    id: str
    kind: str
    on_behalf_of: str
    queued_ms: int
    requested_by: str
    run_ms: int
    started_ms: int
    state: str
    target_id: str
    title: str
    result: Any | Unset = UNSET
    result_access: None | str | Unset = UNSET
    spec: Any | Unset = UNSET
    stderr: None | str | Unset = UNSET
    stdout: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cancelling = self.cancelling

        created_ms = self.created_ms

        error = self.error

        exit_code = self.exit_code

        finished_ms = self.finished_ms

        id = self.id

        kind = self.kind

        on_behalf_of = self.on_behalf_of

        queued_ms = self.queued_ms

        requested_by = self.requested_by

        run_ms = self.run_ms

        started_ms = self.started_ms

        state = self.state

        target_id = self.target_id

        title = self.title

        result = self.result

        result_access: None | str | Unset
        if isinstance(self.result_access, Unset):
            result_access = UNSET
        else:
            result_access = self.result_access

        spec = self.spec

        stderr: None | str | Unset
        if isinstance(self.stderr, Unset):
            stderr = UNSET
        else:
            stderr = self.stderr

        stdout: None | str | Unset
        if isinstance(self.stdout, Unset):
            stdout = UNSET
        else:
            stdout = self.stdout

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "cancelling": cancelling,
                "created_ms": created_ms,
                "error": error,
                "exit_code": exit_code,
                "finished_ms": finished_ms,
                "id": id,
                "kind": kind,
                "on_behalf_of": on_behalf_of,
                "queued_ms": queued_ms,
                "requested_by": requested_by,
                "run_ms": run_ms,
                "started_ms": started_ms,
                "state": state,
                "target_id": target_id,
                "title": title,
            }
        )
        if result is not UNSET:
            field_dict["result"] = result
        if result_access is not UNSET:
            field_dict["result_access"] = result_access
        if spec is not UNSET:
            field_dict["spec"] = spec
        if stderr is not UNSET:
            field_dict["stderr"] = stderr
        if stdout is not UNSET:
            field_dict["stdout"] = stdout

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        cancelling = d.pop("cancelling")

        created_ms = d.pop("created_ms")

        error = d.pop("error")

        exit_code = d.pop("exit_code")

        finished_ms = d.pop("finished_ms")

        id = d.pop("id")

        kind = d.pop("kind")

        on_behalf_of = d.pop("on_behalf_of")

        queued_ms = d.pop("queued_ms")

        requested_by = d.pop("requested_by")

        run_ms = d.pop("run_ms")

        started_ms = d.pop("started_ms")

        state = d.pop("state")

        target_id = d.pop("target_id")

        title = d.pop("title")

        result = d.pop("result", UNSET)

        def _parse_result_access(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        result_access = _parse_result_access(d.pop("result_access", UNSET))

        spec = d.pop("spec", UNSET)

        def _parse_stderr(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        stderr = _parse_stderr(d.pop("stderr", UNSET))

        def _parse_stdout(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        stdout = _parse_stdout(d.pop("stdout", UNSET))

        run_view = cls(
            cancelling=cancelling,
            created_ms=created_ms,
            error=error,
            exit_code=exit_code,
            finished_ms=finished_ms,
            id=id,
            kind=kind,
            on_behalf_of=on_behalf_of,
            queued_ms=queued_ms,
            requested_by=requested_by,
            run_ms=run_ms,
            started_ms=started_ms,
            state=state,
            target_id=target_id,
            title=title,
            result=result,
            result_access=result_access,
            spec=spec,
            stderr=stderr,
            stdout=stdout,
        )

        run_view.additional_properties = d
        return run_view

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
