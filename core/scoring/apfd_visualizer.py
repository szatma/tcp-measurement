import matplotlib.pyplot as plt
from typing import List, Dict
from data.mapping_manager import MappingManager


class APFDVisualizer:
    @staticmethod
    def plot_comparisons(scenarios: Dict[str, List], mapping_manager: MappingManager):
        m = mapping_manager.number_of_bugs

        if m == 0:
            raise ValueError("MappingManager contains no bugs.")

        num_plots = len(scenarios)
        fig, axes = plt.subplots(1, num_plots, figsize=(6 * num_plots, 5))

        if num_plots == 1:
            axes = [axes]

        for ax, (title, ordered_list) in zip(axes, scenarios.items()):
            # CRITICAL FIX 1: 'n' must be the size of the full suite, calculated per scenario
            n = len(ordered_list)
            if n == 0:
                continue

            x_vals = [0.0]
            y_vals = [0.0]
            detected_faults = set()

            for i, test_case in enumerate(ordered_list):
                caught_bugs = mapping_manager.test_case_to_bug_map.get(test_case.id, set())

                # Only update if we actually found a NEW bug to avoid unnecessary calculations
                if caught_bugs and not caught_bugs.issubset(detected_faults):
                    detected_faults.update(caught_bugs)

                x_vals.append((i + 1) / n)
                y_vals.append(len(detected_faults) / m)

            # CRITICAL FIX 2: Removed marker='o' to prevent the solid black blob.
            # Added drawstyle='steps-post' to make it a proper step-function graph!
            ax.plot(x_vals, y_vals, color='black', linewidth=1.5, drawstyle='steps-post')
            ax.fill_between(x_vals, y_vals, color='lightgray', alpha=0.5, step='post')

            ax.set_title(title)
            ax.set_xlabel("Fraction of Test Suite Executed")
            ax.set_ylabel("Percentage of Faults Detected")
            ax.set_xlim(0, 1.0)
            ax.set_ylim(0, 1.05)  # Give it a tiny bit of breathing room at the top
            ax.set_yticklabels([f"{int(tick * 100)}%" for tick in ax.get_yticks()])
            ax.grid(True, linestyle='--', alpha=0.6)

        plt.tight_layout()
        plt.show()