from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..models.pipeline_on_fail import PipelineOnFail
from ..models.pipeline_step_kind import PipelineStepKind
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.pipeline_expectation import PipelineExpectation
    from ..models.pipeline_step_arguments_type_0 import PipelineStepArgumentsType0


T = TypeVar("T", bound="PipelineStep")


@_attrs_define
class PipelineStep:
    """
    Attributes:
        id (str):
        kind (PipelineStepKind):
        action (str | Unset):
        arguments (None | PipelineStepArgumentsType0 | Unset):
        connection (str | Unset): `ingest`: external connection name.
        connections (list[str] | Unset):
        expect (None | PipelineExpectation | Unset):
        file (str | Unset): `job`: the Python file to run, `catalog.schema.volume/path/to/file.py`. `import`: the file
            to read, the same way.
        folder (str | Unset):
        format_ (str | Unset):
        inputs (list[str] | Unset): `job`: tables and volumes to read (`catalog.schema.name`), tables it may write, and
            its time limit in seconds (default 3600).
        key (None | str | Unset): `ingest`: key column for `merge` mode.
        max_files (int | None | Unset):
        mode (str | Unset): `import`: `create` (default), `append` or `replace`.
        needs (list[str] | Unset):
        older_than (int | None | Unset):
        on_fail (None | PipelineOnFail | Unset):
        output (str | Unset): `job`: the volume that keeps what it leaves, `catalog.schema.volume`.
        retries (int | Unset):
        secrets (list[str] | Unset): `job`: names of secrets and connections and an optional JSON arguments object.
        sql (str | Unset): `sql`: the statement. `job`: nothing. `import`: nothing.
        table (str | Unset): `maintenance`: table name or id, action and optional retention in seconds.
        table_writes (list[str] | Unset):
        tables (list[str] | Unset): `ingest`: source table names (empty when `sql` holds a custom query).
        target (str | Unset): `import`: the table to make or add to, `catalog.schema.table`.
        timeout_s (int | None | Unset):
        volume (str | Unset): `ingest_files`: volume name or id, folder and file format.
    """

    id: str
    kind: PipelineStepKind
    action: str | Unset = UNSET
    arguments: None | PipelineStepArgumentsType0 | Unset = UNSET
    connection: str | Unset = UNSET
    connections: list[str] | Unset = UNSET
    expect: None | PipelineExpectation | Unset = UNSET
    file: str | Unset = UNSET
    folder: str | Unset = UNSET
    format_: str | Unset = UNSET
    inputs: list[str] | Unset = UNSET
    key: None | str | Unset = UNSET
    max_files: int | None | Unset = UNSET
    mode: str | Unset = UNSET
    needs: list[str] | Unset = UNSET
    older_than: int | None | Unset = UNSET
    on_fail: None | PipelineOnFail | Unset = UNSET
    output: str | Unset = UNSET
    retries: int | Unset = UNSET
    secrets: list[str] | Unset = UNSET
    sql: str | Unset = UNSET
    table: str | Unset = UNSET
    table_writes: list[str] | Unset = UNSET
    tables: list[str] | Unset = UNSET
    target: str | Unset = UNSET
    timeout_s: int | None | Unset = UNSET
    volume: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.pipeline_expectation import PipelineExpectation
        from ..models.pipeline_step_arguments_type_0 import PipelineStepArgumentsType0

        id = self.id

        kind = self.kind.value

        action = self.action

        arguments: dict[str, Any] | None | Unset
        if isinstance(self.arguments, Unset):
            arguments = UNSET
        elif isinstance(self.arguments, PipelineStepArgumentsType0):
            arguments = self.arguments.to_dict()
        else:
            arguments = self.arguments

        connection = self.connection

        connections: list[str] | Unset = UNSET
        if not isinstance(self.connections, Unset):
            connections = self.connections

        expect: dict[str, Any] | None | Unset
        if isinstance(self.expect, Unset):
            expect = UNSET
        elif isinstance(self.expect, PipelineExpectation):
            expect = self.expect.to_dict()
        else:
            expect = self.expect

        file = self.file

        folder = self.folder

        format_ = self.format_

        inputs: list[str] | Unset = UNSET
        if not isinstance(self.inputs, Unset):
            inputs = self.inputs

        key: None | str | Unset
        if isinstance(self.key, Unset):
            key = UNSET
        else:
            key = self.key

        max_files: int | None | Unset
        if isinstance(self.max_files, Unset):
            max_files = UNSET
        else:
            max_files = self.max_files

        mode = self.mode

        needs: list[str] | Unset = UNSET
        if not isinstance(self.needs, Unset):
            needs = self.needs

        older_than: int | None | Unset
        if isinstance(self.older_than, Unset):
            older_than = UNSET
        else:
            older_than = self.older_than

        on_fail: None | str | Unset
        if isinstance(self.on_fail, Unset):
            on_fail = UNSET
        elif isinstance(self.on_fail, PipelineOnFail):
            on_fail = self.on_fail.value
        else:
            on_fail = self.on_fail

        output = self.output

        retries = self.retries

        secrets: list[str] | Unset = UNSET
        if not isinstance(self.secrets, Unset):
            secrets = self.secrets

        sql = self.sql

        table = self.table

        table_writes: list[str] | Unset = UNSET
        if not isinstance(self.table_writes, Unset):
            table_writes = self.table_writes

        tables: list[str] | Unset = UNSET
        if not isinstance(self.tables, Unset):
            tables = self.tables

        target = self.target

        timeout_s: int | None | Unset
        if isinstance(self.timeout_s, Unset):
            timeout_s = UNSET
        else:
            timeout_s = self.timeout_s

        volume = self.volume

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "kind": kind,
            }
        )
        if action is not UNSET:
            field_dict["action"] = action
        if arguments is not UNSET:
            field_dict["arguments"] = arguments
        if connection is not UNSET:
            field_dict["connection"] = connection
        if connections is not UNSET:
            field_dict["connections"] = connections
        if expect is not UNSET:
            field_dict["expect"] = expect
        if file is not UNSET:
            field_dict["file"] = file
        if folder is not UNSET:
            field_dict["folder"] = folder
        if format_ is not UNSET:
            field_dict["format"] = format_
        if inputs is not UNSET:
            field_dict["inputs"] = inputs
        if key is not UNSET:
            field_dict["key"] = key
        if max_files is not UNSET:
            field_dict["max_files"] = max_files
        if mode is not UNSET:
            field_dict["mode"] = mode
        if needs is not UNSET:
            field_dict["needs"] = needs
        if older_than is not UNSET:
            field_dict["older_than"] = older_than
        if on_fail is not UNSET:
            field_dict["on_fail"] = on_fail
        if output is not UNSET:
            field_dict["output"] = output
        if retries is not UNSET:
            field_dict["retries"] = retries
        if secrets is not UNSET:
            field_dict["secrets"] = secrets
        if sql is not UNSET:
            field_dict["sql"] = sql
        if table is not UNSET:
            field_dict["table"] = table
        if table_writes is not UNSET:
            field_dict["table_writes"] = table_writes
        if tables is not UNSET:
            field_dict["tables"] = tables
        if target is not UNSET:
            field_dict["target"] = target
        if timeout_s is not UNSET:
            field_dict["timeout_s"] = timeout_s
        if volume is not UNSET:
            field_dict["volume"] = volume

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.pipeline_expectation import PipelineExpectation
        from ..models.pipeline_step_arguments_type_0 import PipelineStepArgumentsType0

        d = dict(src_dict)
        id = d.pop("id")

        kind = PipelineStepKind(d.pop("kind"))

        action = d.pop("action", UNSET)

        def _parse_arguments(data: object) -> None | PipelineStepArgumentsType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                arguments_type_0 = PipelineStepArgumentsType0.from_dict(data)

                return arguments_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PipelineStepArgumentsType0 | Unset, data)

        arguments = _parse_arguments(d.pop("arguments", UNSET))

        connection = d.pop("connection", UNSET)

        connections = cast(list[str], d.pop("connections", UNSET))

        def _parse_expect(data: object) -> None | PipelineExpectation | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                expect_type_0 = PipelineExpectation.from_dict(data)

                return expect_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PipelineExpectation | Unset, data)

        expect = _parse_expect(d.pop("expect", UNSET))

        file = d.pop("file", UNSET)

        folder = d.pop("folder", UNSET)

        format_ = d.pop("format", UNSET)

        inputs = cast(list[str], d.pop("inputs", UNSET))

        def _parse_key(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        key = _parse_key(d.pop("key", UNSET))

        def _parse_max_files(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_files = _parse_max_files(d.pop("max_files", UNSET))

        mode = d.pop("mode", UNSET)

        needs = cast(list[str], d.pop("needs", UNSET))

        def _parse_older_than(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        older_than = _parse_older_than(d.pop("older_than", UNSET))

        def _parse_on_fail(data: object) -> None | PipelineOnFail | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                on_fail_type_0 = PipelineOnFail(data)

                return on_fail_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PipelineOnFail | Unset, data)

        on_fail = _parse_on_fail(d.pop("on_fail", UNSET))

        output = d.pop("output", UNSET)

        retries = d.pop("retries", UNSET)

        secrets = cast(list[str], d.pop("secrets", UNSET))

        sql = d.pop("sql", UNSET)

        table = d.pop("table", UNSET)

        table_writes = cast(list[str], d.pop("table_writes", UNSET))

        tables = cast(list[str], d.pop("tables", UNSET))

        target = d.pop("target", UNSET)

        def _parse_timeout_s(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        timeout_s = _parse_timeout_s(d.pop("timeout_s", UNSET))

        volume = d.pop("volume", UNSET)

        pipeline_step = cls(
            id=id,
            kind=kind,
            action=action,
            arguments=arguments,
            connection=connection,
            connections=connections,
            expect=expect,
            file=file,
            folder=folder,
            format_=format_,
            inputs=inputs,
            key=key,
            max_files=max_files,
            mode=mode,
            needs=needs,
            older_than=older_than,
            on_fail=on_fail,
            output=output,
            retries=retries,
            secrets=secrets,
            sql=sql,
            table=table,
            table_writes=table_writes,
            tables=tables,
            target=target,
            timeout_s=timeout_s,
            volume=volume,
        )

        return pipeline_step
