import matplotlib.pyplot as plt
from typing import List, Dict
from data.mapping_manager import MappingManager
from data.test_case import TestCase


class APFDVisualizer:
    @staticmethod
    def plot_comparisons(scenarios: Dict[str, List[TestCase]], mapping_manager: MappingManager):
        m = mapping_manager.number_of_bugs
        n = mapping_manager.number_of_test_cases

        if m == 0 or n == 0:
            raise ValueError("MappingManager contains no bugs or no test cases.")

        num_plots = len(scenarios)
        fig, axes = plt.subplots(1, num_plots, figsize=(5 * num_plots, 5))

        if num_plots == 1:
            axes = [axes]

        for ax, (title, ordered_list) in zip(axes, scenarios.items()):
            x_vals = [0.0]
            y_vals = [0.0]
            detected_faults = set()

            for i, test_case in enumerate(ordered_list):
                caught_bugs = mapping_manager.test_case_to_bug_map.get(test_case.id, set())
                detected_faults.update(caught_bugs)

                x_vals.append((i + 1) / n)
                y_vals.append(len(detected_faults) / m)

            ax.plot(x_vals, y_vals, marker='o', color='black', linewidth=1.5)
            ax.fill_between(x_vals, y_vals, color='lightgray', alpha=0.5)

            ax.set_title(title)
            ax.set_xlabel("Test Suite Fraction")
            ax.set_ylabel("Percent Detected Faults")
            ax.set_xlim(0, 1.0)
            ax.set_ylim(0, 1.0)
            ax.set_yticklabels([f"{int(tick * 100)}" for tick in ax.get_yticks()])
            ax.grid(True, linestyle='--', alpha=0.6)

        plt.tight_layout()
        plt.show()