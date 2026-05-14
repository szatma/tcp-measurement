from typing import List

from data.abstract_test_case import TestCaseStatus
from data.maven_test_case import MavenTestCase


class Prioritizer:
    @staticmethod
    def prioritize_based_on_alphabetical_order(
            test_cases: List[MavenTestCase],
            is_reversed: bool = False) -> List[MavenTestCase]:
        return sorted(test_cases, key=lambda x: x.maven_target, reverse=is_reversed)

    @staticmethod
    def prioritize_based_on_runtime(
            test_cases: List[MavenTestCase],
            is_reversed: bool = False) -> List[MavenTestCase]:
        return sorted(test_cases, key=lambda x: x.runtime, reverse=is_reversed)

    @staticmethod
    def prioritize_based_on_coverage_total(test_cases: List[MavenTestCase]) -> List[MavenTestCase]:
        raise NotImplementedError

    @staticmethod
    def prioritize_based_on_fail_first(
            test_cases: List[MavenTestCase]) -> List[MavenTestCase]:
        status_priority = {
            TestCaseStatus.FAILED: 0,
            TestCaseStatus.ERROR: 1,
            TestCaseStatus.PASSED: 2,
            TestCaseStatus.SKIPPED: 3
        }
        return sorted(test_cases, key=lambda x: status_priority.get(x.status, 99))

    @staticmethod
    def prioritize_based_on_fail_last(
            test_cases: List[MavenTestCase]) -> List[MavenTestCase]:
        status_priority = {
            TestCaseStatus.PASSED: 0,
            TestCaseStatus.FAILED: 1,
            TestCaseStatus.ERROR: 2
        }

        return sorted(test_cases, key=lambda x: status_priority.get(x.status, 99))