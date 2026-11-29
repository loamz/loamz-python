from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.job_file import JobFile
    from ..models.python_directory import PythonDirectory
    from ..models.save_to import SaveTo


T = TypeVar("T", bound="Job")


@_attrs_define
class Job:
    """
    Attributes:
        commit (None | SaveTo | Unset):
        connections (list[str] | Unset): Names of external connections this job reaches through the runner's egress
            door. At most 8.
        cpu_millis (int | None | Unset):
        file (JobFile | None | Unset):
        inputs (list[str] | Unset): Tables and volumes the script may read, by id. Each is mounted read-only at
            `/inputs/<name>`.
        memory_mb (int | None | Unset):
        output (str | Unset): The volume that receives what the script leaves in `/workspace`, under `runs/<run id>/`.
            Empty: the job leaves no files.
        python_path (list[PythonDirectory] | Unset): Folders of volumes the script imports from, in order, at most 8:
            each is put on `PYTHONPATH` in the sandbox (`/inputs/<name>/<path>`),
            and only the files under that folder are fetched before it starts. Needs `READ` on each volume.
        reads (list[str] | Unset): Volumes the script may read in place, by id: nothing is downloaded before it starts.
            It reaches them through `import loamz`
            (`loamz.path(name, file)` is an `s3://` address Polars, `DuckDB` and pyarrow read by range, on demand). Needs
            `READ` on each.
        script (str | Unset):
        secrets (list[str] | Unset): Names of the workspace's secrets this job is handed, as environment variables
            `LOAMZ_SECRET_<NAME>` (see `secrets`). At most 8.
        table_writes (list[str] | Unset): Tables the script may write, as `catalog.schema.table`: one that exists (needs
            `MODIFY`) or one to create (needs `CREATE TABLE`
            on its schema). The sandbox reaches them through two narrow doors; see proposal 0005.
        target (None | str | Unset):
        timeout_s (int | None | Unset):
        title (str | Unset):
    """

    commit: None | SaveTo | Unset = UNSET
    connections: list[str] | Unset = UNSET
    cpu_millis: int | None | Unset = UNSET
    file: JobFile | None | Unset = UNSET
    inputs: list[str] | Unset = UNSET
    memory_mb: int | None | Unset = UNSET
    output: str | Unset = UNSET
    python_path: list[PythonDirectory] | Unset = UNSET
    reads: list[str] | Unset = UNSET
    script: str | Unset = UNSET
    secrets: list[str] | Unset = UNSET
    table_writes: list[str] | Unset = UNSET
    target: None | str | Unset = UNSET
    timeout_s: int | None | Unset = UNSET
    title: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.job_file import JobFile
        from ..models.save_to import SaveTo

        commit: dict[str, Any] | None | Unset
        if isinstance(self.commit, Unset):
            commit = UNSET
        elif isinstance(self.commit, SaveTo):
            commit = self.commit.to_dict()
        else:
            commit = self.commit

        connections: list[str] | Unset = UNSET
        if not isinstance(self.connections, Unset):
            connections = self.connections

        cpu_millis: int | None | Unset
        if isinstance(self.cpu_millis, Unset):
            cpu_millis = UNSET
        else:
            cpu_millis = self.cpu_millis

        file: dict[str, Any] | None | Unset
        if isinstance(self.file, Unset):
            file = UNSET
        elif isinstance(self.file, JobFile):
            file = self.file.to_dict()
        else:
            file = self.file

        inputs: list[str] | Unset = UNSET
        if not isinstance(self.inputs, Unset):
            inputs = self.inputs

        memory_mb: int | None | Unset
        if isinstance(self.memory_mb, Unset):
            memory_mb = UNSET
        else:
            memory_mb = self.memory_mb

        output = self.output

        python_path: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.python_path, Unset):
            python_path = []
            for python_path_item_data in self.python_path:
                python_path_item = python_path_item_data.to_dict()
                python_path.append(python_path_item)

        reads: list[str] | Unset = UNSET
        if not isinstance(self.reads, Unset):
            reads = self.reads

        script = self.script

        secrets: list[str] | Unset = UNSET
        if not isinstance(self.secrets, Unset):
            secrets = self.secrets

        table_writes: list[str] | Unset = UNSET
        if not isinstance(self.table_writes, Unset):
            table_writes = self.table_writes

        target: None | str | Unset
        if isinstance(self.target, Unset):
            target = UNSET
        else:
            target = self.target

        timeout_s: int | None | Unset
        if isinstance(self.timeout_s, Unset):
            timeout_s = UNSET
        else:
            timeout_s = self.timeout_s

        title = self.title

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if commit is not UNSET:
            field_dict["commit"] = commit
        if connections is not UNSET:
            field_dict["connections"] = connections
        if cpu_millis is not UNSET:
            field_dict["cpu_millis"] = cpu_millis
        if file is not UNSET:
            field_dict["file"] = file
        if inputs is not UNSET:
            field_dict["inputs"] = inputs
        if memory_mb is not UNSET:
            field_dict["memory_mb"] = memory_mb
        if output is not UNSET:
            field_dict["output"] = output
        if python_path is not UNSET:
            field_dict["python_path"] = python_path
        if reads is not UNSET:
            field_dict["reads"] = reads
        if script is not UNSET:
            field_dict["script"] = script
        if secrets is not UNSET:
            field_dict["secrets"] = secrets
        if table_writes is not UNSET:
            field_dict["table_writes"] = table_writes
        if target is not UNSET:
            field_dict["target"] = target
        if timeout_s is not UNSET:
            field_dict["timeout_s"] = timeout_s
        if title is not UNSET:
            field_dict["title"] = title

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.job_file import JobFile
        from ..models.python_directory import PythonDirectory
        from ..models.save_to import SaveTo

        d = dict(src_dict)

        def _parse_commit(data: object) -> None | SaveTo | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                commit_type_0 = SaveTo.from_dict(data)

                return commit_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SaveTo | Unset, data)

        commit = _parse_commit(d.pop("commit", UNSET))

        connections = cast(list[str], d.pop("connections", UNSET))

        def _parse_cpu_millis(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        cpu_millis = _parse_cpu_millis(d.pop("cpu_millis", UNSET))

        def _parse_file(data: object) -> JobFile | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                file_type_0 = JobFile.from_dict(data)

                return file_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(JobFile | None | Unset, data)

        file = _parse_file(d.pop("file", UNSET))

        inputs = cast(list[str], d.pop("inputs", UNSET))

        def _parse_memory_mb(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        memory_mb = _parse_memory_mb(d.pop("memory_mb", UNSET))

        output = d.pop("output", UNSET)

        _python_path = d.pop("python_path", UNSET)
        python_path: list[PythonDirectory] | Unset = UNSET
        if _python_path is not UNSET:
            python_path = []
            for python_path_item_data in _python_path:
                python_path_item = PythonDirectory.from_dict(python_path_item_data)

                python_path.append(python_path_item)

        reads = cast(list[str], d.pop("reads", UNSET))

        script = d.pop("script", UNSET)

        secrets = cast(list[str], d.pop("secrets", UNSET))

        table_writes = cast(list[str], d.pop("table_writes", UNSET))

        def _parse_target(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        target = _parse_target(d.pop("target", UNSET))

        def _parse_timeout_s(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        timeout_s = _parse_timeout_s(d.pop("timeout_s", UNSET))

        title = d.pop("title", UNSET)

        job = cls(
            commit=commit,
            connections=connections,
            cpu_millis=cpu_millis,
            file=file,
            inputs=inputs,
            memory_mb=memory_mb,
            output=output,
            python_path=python_path,
            reads=reads,
            script=script,
            secrets=secrets,
            table_writes=table_writes,
            target=target,
            timeout_s=timeout_s,
            title=title,
        )

        job.additional_properties = d
        return job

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
