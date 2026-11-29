from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.mcp_error import McpError


T = TypeVar("T", bound="McpReply")


@_attrs_define
class McpReply:
    """A JSON-RPC reply. The result depends on the MCP method and the tool.

    Attributes:
        id (Any):
        jsonrpc (str):
        error (McpError | None | Unset):
        result (Any | Unset):
    """

    id: Any
    jsonrpc: str
    error: McpError | None | Unset = UNSET
    result: Any | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.mcp_error import McpError

        id = self.id

        jsonrpc = self.jsonrpc

        error: dict[str, Any] | None | Unset
        if isinstance(self.error, Unset):
            error = UNSET
        elif isinstance(self.error, McpError):
            error = self.error.to_dict()
        else:
            error = self.error

        result = self.result

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "jsonrpc": jsonrpc,
            }
        )
        if error is not UNSET:
            field_dict["error"] = error
        if result is not UNSET:
            field_dict["result"] = result

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.mcp_error import McpError

        d = dict(src_dict)
        id = d.pop("id")

        jsonrpc = d.pop("jsonrpc")

        def _parse_error(data: object) -> McpError | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                error_type_0 = McpError.from_dict(data)

                return error_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(McpError | None | Unset, data)

        error = _parse_error(d.pop("error", UNSET))

        result = d.pop("result", UNSET)

        mcp_reply = cls(
            id=id,
            jsonrpc=jsonrpc,
            error=error,
            result=result,
        )

        mcp_reply.additional_properties = d
        return mcp_reply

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
