from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.approval_call import ApprovalCall
    from ..models.approval_step import ApprovalStep


T = TypeVar("T", bound="Approval")


@_attrs_define
class Approval:
    """A question that waits for an answer. It is asked in a conversation or in a step of a workflow run.

    Attributes:
        id (str): Answer it with `POST /approvals/{id}`.
        question (str):
        waiting_since_ms (int):
        call (ApprovalCall | None | Unset):
        conversation_id (None | str | Unset): The conversation it is asked in.
        step (ApprovalStep | None | Unset):
    """

    id: str
    question: str
    waiting_since_ms: int
    call: ApprovalCall | None | Unset = UNSET
    conversation_id: None | str | Unset = UNSET
    step: ApprovalStep | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.approval_call import ApprovalCall
        from ..models.approval_step import ApprovalStep

        id = self.id

        question = self.question

        waiting_since_ms = self.waiting_since_ms

        call: dict[str, Any] | None | Unset
        if isinstance(self.call, Unset):
            call = UNSET
        elif isinstance(self.call, ApprovalCall):
            call = self.call.to_dict()
        else:
            call = self.call

        conversation_id: None | str | Unset
        if isinstance(self.conversation_id, Unset):
            conversation_id = UNSET
        else:
            conversation_id = self.conversation_id

        step: dict[str, Any] | None | Unset
        if isinstance(self.step, Unset):
            step = UNSET
        elif isinstance(self.step, ApprovalStep):
            step = self.step.to_dict()
        else:
            step = self.step

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "question": question,
                "waiting_since_ms": waiting_since_ms,
            }
        )
        if call is not UNSET:
            field_dict["call"] = call
        if conversation_id is not UNSET:
            field_dict["conversation_id"] = conversation_id
        if step is not UNSET:
            field_dict["step"] = step

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.approval_call import ApprovalCall
        from ..models.approval_step import ApprovalStep

        d = dict(src_dict)
        id = d.pop("id")

        question = d.pop("question")

        waiting_since_ms = d.pop("waiting_since_ms")

        def _parse_call(data: object) -> ApprovalCall | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                call_type_0 = ApprovalCall.from_dict(data)

                return call_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ApprovalCall | None | Unset, data)

        call = _parse_call(d.pop("call", UNSET))

        def _parse_conversation_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        conversation_id = _parse_conversation_id(d.pop("conversation_id", UNSET))

        def _parse_step(data: object) -> ApprovalStep | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                step_type_0 = ApprovalStep.from_dict(data)

                return step_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ApprovalStep | None | Unset, data)

        step = _parse_step(d.pop("step", UNSET))

        approval = cls(
            id=id,
            question=question,
            waiting_since_ms=waiting_since_ms,
            call=call,
            conversation_id=conversation_id,
            step=step,
        )

        approval.additional_properties = d
        return approval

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
