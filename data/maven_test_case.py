from data.abstract_test_case import AbstractTestCase
from data.abstract_test_case import TestCaseStatus

class MavenTestCase(AbstractTestCase):
    def __init__(self, id: str, status: TestCaseStatus = TestCaseStatus.PASSED, runtime: float | None = None, class_name: str | None = None, method_name: str | None = None, maven_target: str | None = None):
        super().__init__(id, name=None, status=status, runtime=runtime)
        self._class_name = class_name
        self._method_name = method_name
        self._runtime = runtime
        self._maven_target = maven_target

    @property
    def class_name(self) -> str | None:
        return self._class_name

    @property
    def method_name(self) -> str | None:
        return self._method_name

    @property
    def maven_target(self) -> str | None:
        return self._maven_target

