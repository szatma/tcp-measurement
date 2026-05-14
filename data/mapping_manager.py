from typing import Dict, Set, List
from data.maven_test_case import MavenTestCase
from data.bug import Bug


class MappingManager:
    def __init__(self):
        self._map: Dict[str, Set[str]] = {}

    def register_detection(self, test: MavenTestCase, bug: Bug):
        if test.maven_target not in self._map:
            self._map[test.maven_target] = set()
        self._map[test.maven_target].add(bug.id)

    @property
    def found_bugs(self) -> Set[str]:
        all_faults = set()
        for faults in self._map.values():
            all_faults.update(faults)
        return all_faults

    @property
    def number_of_bugs(self) -> int:
        return len(self.found_bugs)

    @property
    def list_of_test_cases(self) -> List[str]:
        return list(self._map.keys())

    @property
    def number_of_test_cases(self) -> int:
        return len(self.list_of_test_cases)

    @property
    def test_case_to_bug_map(self) -> Dict[str, Set[str]]:
        return self._map