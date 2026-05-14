from core.scoring.abstract_scoring import AbstractScoring
from data.bug import Bug
from data.mapping_manager import MappingManager
from data.maven_test_case import MavenTestCase
from typing import List, Dict, Set


class APFDScorer(AbstractScoring):
    """
    Calculates the APFD score for a given ordered list of test cases.
    APFD = 1-(sum(TFi)/nm)+1/(2n)
    where TF_i is the first time the fault i is detected in the specified order
    n is the number of test cases
    m is the number of faults
    """
    def score(self, ordered_list: List[MavenTestCase], mapping_manager: MappingManager, **kwargs) -> float:
        m = mapping_manager.number_of_bugs
        n = len(ordered_list)

        if n == 0 or m == 0:
            return 0.0

        sum_tf = 0.0

        unfound_bugs = set(mapping_manager.found_bugs)

        for pos, test_case in enumerate(ordered_list):
            bugs_found_by_test = mapping_manager.test_case_to_bug_map.get(test_case.id, set())
            newly_found_bugs = unfound_bugs.intersection(bugs_found_by_test)
            for bug in newly_found_bugs:
                sum_tf += (pos + 1)
                unfound_bugs.remove(bug)

            if not unfound_bugs:
                break

        return 1.0 - (sum_tf / (n * m)) + (1.0 / (2.0 * n))