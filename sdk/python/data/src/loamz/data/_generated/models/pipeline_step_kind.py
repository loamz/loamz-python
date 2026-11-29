from enum import StrEnum


class PipelineStepKind(StrEnum):
    CHECK = "check"
    IMPORT = "import"
    INGEST = "ingest"
    INGEST_FILES = "ingest_files"
    JOB = "job"
    MAINTENANCE = "maintenance"
    SQL = "sql"

    def __str__(self) -> str:
        return str(self.value)
