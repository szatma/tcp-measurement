from typing import List

from core.scoring.abstract_scoring import AbstractScoring
from data.mapping_manager import MappingManager
from data.maven_test_case import MavenTestCase

class FirstFailureScorer(AbstractScoring):
    @staticmethod
    def score(ordered_list: List[MavenTestCase], mapping_manager: MappingManager, **kwargs) -> int:

        unfound_bugs = set(mapping_manager.found_bugs)

        if not unfound_bugs:
            return -1  # Fallback if the mapping manager is completely empty

        for pos, test_case in enumerate(ordered_list):
            bugs_found_by_test = mapping_manager.test_case_to_bug_map.get(test_case.id, set())

            if unfound_bugs.intersection(bugs_found_by_test):
                return pos + 1

        return len(ordered_list)