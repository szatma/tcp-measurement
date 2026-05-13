from core.abstract_scoring import AbstractScoring
from data.bug import Bug
from data.mapping_manager import MappingManager
from data.test_case import TestCase
from typing import List, Dict, Set


class APFDScorer(AbstractScoring):
    """
    Calculates the APFD score for a given ordered list of test cases.
    APFD = 1-(sum(TFi)/nm)+1/(2n)
    where TF_i is the first time the fault i is detected in the specified order
    n is the number of test cases
    m is the number of faults
    """
    def score(self, ordered_list: List[TestCase], mapping_manager: MappingManager, **kwargs) -> float:
        m = mapping_manager.number_of_bugs
        n = mapping_manager.number_of_test_cases

        if n == 0 or m == 0:
            return 0.0

        sum_tf = 0.0
        for pos, test_case in enumerate(ordered_list):
            for bug in mapping_manager.found_bugs:
                if bug in mapping_manager.test_case_to_bug_map.get(test_case.id):
                    sum_tf += pos + 1 # +1 because python indexes from 0
        return 1.0 - (sum_tf / (n * m)) + (1.0 / (2.0 * n))