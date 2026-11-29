from enum import StrEnum


class PipelineComparison(StrEnum):
    NO_ROWS = "no_rows"
    ROWS_EXIST = "rows_exist"
    VALUE_0 = "=="
    VALUE_1 = "!="
    VALUE_2 = ">"
    VALUE_3 = ">="
    VALUE_4 = "<"
    VALUE_5 = "<="

    def __str__(self) -> str:
        return str(self.value)
