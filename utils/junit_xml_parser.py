import os
import xml.etree.ElementTree as ET
from typing import List, Dict, Any

from data.abstract_test_case import TestCaseStatus
from data.maven_test_case import MavenTestCase


class JUnitXMLParser:
    def __init__(self, file_path: str):
        self._file_path = file_path

    def parse_xmls_to_list_of_test_cases(self) -> List[MavenTestCase]:
        all_tests = []

        for filename in os.listdir(self._file_path):

            if filename.startswith("TEST-") and filename.endswith(".xml"):
                filepath = os.path.join(self._file_path, filename)

                try:
                    tree = ET.parse(filepath)
                    root = tree.getroot()

                    for testcase in root.findall("testcase"):
                        class_name = testcase.get("classname")
                        method_name = testcase.get("name")
                        time_taken = testcase.get("time", "0.0")

                        has_failure = testcase.find("failure") is not None
                        has_error = testcase.find("error") is not None

                        if class_name and method_name:
                            maven_test_case = MavenTestCase(id=f"{class_name}#{method_name}",
                                                            maven_target=f"{class_name}#{method_name}",
                                                            class_name=class_name, method_name=method_name,
                                                            runtime=float(time_taken),
                                                            status=TestCaseStatus.FAILED if (has_failure or has_error)
                                                            else TestCaseStatus.PASSED)
                            all_tests.append(maven_test_case)

                except ET.ParseError:
                    print(f"Skipping malformed XML: {filename}")

        return all_tests


if __name__ == "__main__":
    parser = JUnitXMLParser(
        "D:\\defects4j\\kulon_letoltott_mert_faszom_d4j_nem_mukodik\\time_1_b\\target\\surefire-reports")
    tests: List[MavenTestCase] = parser.parse_xmls_to_list_of_test_cases()
    print(tests)
