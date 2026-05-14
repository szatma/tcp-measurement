import random
from typing import List

from core.scoring.apfd_score import APFDScorer
from core.scoring.apfd_visualizer import APFDVisualizer
from core.scoring.first_bug_revealing_tc_position import FirstFailureScorer
from core.tcp.prioritizer import Prioritizer
from data.bug import Bug
from data.mapping_manager import MappingManager
from data.abstract_test_case import AbstractTestCase, TestCaseStatus
from data.maven_test_case import MavenTestCase
from utils.junit_xml_parser import JUnitXMLParser


def calculate_apfd_for_rothermel_data():
    manager = MappingManager()

    tests = {name: AbstractTestCase(id=name, name=name, status=TestCaseStatus.FAILED) for name in ["A", "B", "C", "D", "E"]}
    bugs = {str(i): Bug(str(i)) for i in range(1, 11)}

    rothermel_data = {
        "A": ["1", "5"],
        "B": ["1", "5", "6", "7"],
        "C": ["1", "2", "3", "4", "5", "6", "7"],
        "D": ["5"],
        "E": ["8", "9", "10"]
    }

    for t_name, b_list in rothermel_data.items():
        for b_id in b_list:
            manager.register_detection(tests[t_name], bugs[b_id])

    order_4b = [tests["A"], tests["B"], tests["C"], tests["D"], tests["E"]]
    order_4c = [tests["E"], tests["D"], tests["C"], tests["B"], tests["A"]]
    order_4d = [tests["C"], tests["E"], tests["B"], tests["A"], tests["D"]]
    order_random = list(tests.values())
    random.shuffle(order_random)

    scorer = APFDScorer()

    print(f"Figure 4b APFD: {scorer.score(order_4b, manager):.2f}")
    print(f"Figure 4c APFD: {scorer.score(order_4c, manager):.2f}")
    print(f"Figure 4d APFD: {scorer.score(order_4d, manager):.2f}")
    print(f"Random APFD: {scorer.score(order_random, manager):.2f}")

    scenarios = {
        "4b: A-B-C-D-E": order_4b,
        "4c: E-D-C-B-A": order_4c,
        "4d: C-E-B-A-D": order_4d,
        f"Random: {'-'.join(t.id for t in order_random)}": order_random
    }

    visualizer = APFDVisualizer()
    visualizer.plot_comparisons(scenarios, manager)

if __name__ == "__main__":
    manager = MappingManager()

    # For time 1 only
    parser = JUnitXMLParser(
        "D:\\defects4j\\kulon_letoltott_mert_faszom_d4j_nem_mukodik\\time_1_b\\target\\surefire-reports")
    tests: List[MavenTestCase] = parser.parse_xmls_to_list_of_test_cases()
    manager.register_detection(MavenTestCase(maven_target="org.joda.time.TestPartial_Constructors#testConstructorEx7_TypeArray_intArray", id="org.joda.time.TestPartial_Constructors#testConstructorEx7_TypeArray_intArray"), Bug(id="junit.framework.AssertionFailedError"))

    alphabetic_order: List[MavenTestCase] = Prioritizer.prioritize_based_on_alphabetical_order(test_cases=tests, is_reversed=False)
    reverse_alphabetic_order: List[MavenTestCase] = Prioritizer.prioritize_based_on_alphabetical_order(test_cases=tests, is_reversed=True)
    runtime_order: List[MavenTestCase] = Prioritizer.prioritize_based_on_runtime(test_cases=tests, is_reversed=False)
    runtime_order_desc: List[MavenTestCase] = Prioritizer.prioritize_based_on_runtime(test_cases=tests, is_reversed=True)
    fail_first: List[MavenTestCase] = Prioritizer.prioritize_based_on_fail_first(test_cases=tests)
    fail_last: List[MavenTestCase] = Prioritizer.prioritize_based_on_fail_last(test_cases=tests)

    scorer = APFDScorer()
    print(f"Alphabetic APFD: {scorer.score(alphabetic_order, manager):.2f}")
    print(f"Reverse Alphabetic APFD: {scorer.score(reverse_alphabetic_order, manager):.2f}")
    print(f"Runtime APFD: {scorer.score(runtime_order, manager):.2f}")
    print(f"Reverse Runtime APFD: {scorer.score(runtime_order_desc, manager):.2f}")
    print(f"Fail First APFD: {scorer.score(fail_first, manager):.2f}")
    print(f"Fail Last APFD: {scorer.score(fail_last, manager):.2f}")

    print(f"Alphabetic TF position: {FirstFailureScorer.score(ordered_list=alphabetic_order, mapping_manager=manager)}/{len(tests)}")
    print(f"Reverse Alphabetic TF position: {FirstFailureScorer.score(ordered_list=reverse_alphabetic_order, mapping_manager=manager)}/{len(tests)}")
    print(f"Runtime TF position: {FirstFailureScorer.score(ordered_list=runtime_order, mapping_manager=manager)}/{len(tests)}")
    print(f"Reverse Runtime TF position: {FirstFailureScorer.score(ordered_list=runtime_order_desc, mapping_manager=manager)}/{len(tests)}")
    print(f"Fail First TF position: {FirstFailureScorer.score(ordered_list=fail_first, mapping_manager=manager)}/{len(tests)}")
    print(f"Fail Last TF position: {FirstFailureScorer.score(ordered_list=fail_last, mapping_manager=manager)}/{len(tests)}")

    scenarios = {
        "Alphabetic": alphabetic_order,
        "Reverse Alphabetic": reverse_alphabetic_order,
        "Runtime": runtime_order,
        "Reverse Runtime": runtime_order_desc,
        "Fail First": fail_first,
        "Fail Last": fail_last
    }

    visualizer = APFDVisualizer()
    visualizer.plot_comparisons(scenarios, manager)
