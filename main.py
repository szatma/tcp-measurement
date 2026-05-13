import random

from core.apfd_score import APFDScorer
from core.apfd_visualizer import APFDVisualizer
from data.bug import Bug
from data.mapping_manager import MappingManager
from data.test_case import TestCase, TestCaseStatus

if __name__ == "__main__":
    manager = MappingManager()

    tests = {name: TestCase(id=name, name=name, status=TestCaseStatus.FAILED) for name in ["A", "B", "C", "D", "E"]}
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