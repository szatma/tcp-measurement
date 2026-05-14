from abc import ABC
from enum import Enum


class TestCaseStatus(Enum):
    PASSED = "passed"
    FAILED = "failed"
    SKIPPED = "skipped"
    ERROR = "error"


class AbstractTestCase(ABC):
    def __init__(self, id: str, name: str | None, status: TestCaseStatus = TestCaseStatus.PASSED, runtime: float | None = None):
        self._name = name
        self._id = id
        self._status = status
        self._runtime = runtime

    @property
    def name(self) -> str:
        return self._name

    @property
    def id(self) -> str:
        return self._id

    @property
    def status(self) -> TestCaseStatus:
        return self._status

    @property
    def runtime(self) -> float | None:
        return self._runtime


