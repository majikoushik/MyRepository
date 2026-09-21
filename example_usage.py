"""
PyAutoStat Library - Complete Example Usage

Demonstrates the statistical analysis library with cross-platform report
export for Windows, Linux, macOS, containers, and common cloud runtimes.
"""

from __future__ import annotations

import argparse
import logging
import sys
from pathlib import Path
from typing import Any, Callable

import numpy as np
import pandas as pd

from pyautostat import ReportGenerator, StatisticalAnalyzer
from pyautostat.insights import InsightEngine


LOGGER = logging.getLogger("pyautostat_example")
RANDOM_SEED = 42
DEFAULT_SAMPLE_SIZE = 300


def configure_logging(verbose: bool = False) -> None:
    """Configure concise console logging for the example application."""
    logging.basicConfig(
        level=logging.DEBUG if verbose else logging.INFO,
        format="%(levelname)s: %(message)s",
    )


def parse_arguments() -> argparse.Namespace:
    """Parse command-line options."""
    parser = argparse.ArgumentParser(
        description="Run a comprehensive PyAutoStat analysis example."
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path.cwd() / "reports",
        help=(
            "Directory for generated reports. "
            "Default: ./reports under the current working directory."
        ),
    )
    parser.add_argument(
        "--sample-size",
        type=int,
        default=DEFAULT_SAMPLE_SIZE,
        help=f"Number of sample rows to generate. Default: {DEFAULT_SAMPLE_SIZE}.",
    )
    parser.add_argument(
        "--verbose",
        action="store_true",
        help="Enable verbose diagnostic logging.",
    )
    args = parser.parse_args()

    if args.sample_size < 10:
        parser.error("--sample-size must be at least 10")

    return args


def create_sample_data(
    n: int = DEFAULT_SAMPLE_SIZE,
    seed: int = RANDOM_SEED,
) -> pd.DataFrame:
    """Create a reproducible sample academic research dataset."""
    rng = np.random.default_rng(seed)

    data: dict[str, Any] = {
        "group": rng.choice(["Control", "Treatment"], n),
        "age": rng.normal(45, 15, n),
        "measurement_1": rng.gamma(5, 2, n),
        "measurement_2": rng.normal(100, 20, n),
        "category": rng.choice(["Type_A", "Type_B", "Type_C"], n),
        "outcome": rng.normal(50, 15, n),
    }

    variable_a = rng.normal(100, 25, n)
    data["variable_a"] = variable_a
    data["variable_b"] = variable_a * 0.8 + rng.normal(0, 10, n)

    df = pd.DataFrame(data)

    measurement_missing_count = int(n * 0.05)
    if measurement_missing_count:
        missing_indices = rng.choice(
            df.index, measurement_missing_count, replace=False
        )
        df.loc[missing_indices, "measurement_1"] = np.nan

    variable_missing_count = int(n * 0.03)
    if variable_missing_count:
        missing_indices = rng.choice(df.index, variable_missing_count, replace=False)
        df.loc[missing_indices, "variable_a"] = np.nan

    return df


def prepare_output_directory(output_dir: Path) -> Path:
    """Create and validate a writable, cross-platform output directory."""
    resolved_dir = output_dir.expanduser().resolve()

    try:
        resolved_dir.mkdir(parents=True, exist_ok=True)
        write_test = resolved_dir / ".pyautostat_write_test"
        write_test.touch(exist_ok=True)
        write_test.unlink(missing_ok=True)
    except OSError as exc:
        raise RuntimeError(
            f"Output directory is not writable: {resolved_dir}"
        ) from exc

    return resolved_dir


def safe_export(
    export_name: str,
    export_function: Callable[[], Any],
    expected_path: Path,
) -> tuple[bool, Any | None]:
    """Run an export without preventing subsequent export attempts."""
    try:
        export_result = export_function()
        LOGGER.info("%s export completed: %s", export_name, expected_path)
        return True, export_result
    except Exception:
        LOGGER.exception("%s export failed for %s", export_name, expected_path)
        return False, None


def print_analysis_results(
    analyzer: StatisticalAnalyzer,
    results: dict[str, Any],
) -> InsightEngine:
    """Print representative analysis results and return the insight engine."""
    print("4. Dataset Overview:")
    overview = results["overview"]
    print(f"   Total Rows: {overview['total_rows']}")
    print(f"   Total Columns: {overview['total_columns']}")
    print(f"   Numeric Columns: {overview['numeric_columns']}")
    print(f"   Categorical Columns: {overview['categorical_columns']}")
    print()

    print("5. Descriptive Statistics (Sample):")
    descriptive = results["descriptive"]
    if "age" in descriptive:
        age_stats = descriptive["age"]
        print(
            f"   Age - Mean: {age_stats['mean']:.2f}, "
            f"Std: {age_stats['std']:.2f}"
        )
        print(f"        Skewness: {age_stats['skewness']:.2f}")
    print()

    print("6. Normality Tests (Sample - 'age' column):")
    if "age" in results["normality"]:
        normality = results["normality"]["age"]
        for test_name, test_result in normality.items():
            if isinstance(test_result, dict) and "p_value" in test_result:
                print(
                    f"   {test_name}: p-value = {test_result['p_value']:.4f}, "
                    f"Normal: {test_result.get('is_normal', False)}"
                )
    print()

    print("7. Outlier Detection (Sample - 'age' column):")
    if "age" in results["outliers"]:
        for method, details in results["outliers"]["age"].items():
            print(
                f"   {method}: {details['count']} outliers "
                f"({details['percentage']:.2f}%)"
            )
    print()

    print("8. Missing Data Analysis:")
    missing = results["missing_data"]
    print(
        f"   Overall Missing Percentage: "
        f"{missing['overall_missing_percentage']:.2f}%"
    )
    print("   Columns with missing data:")
    for column, info in missing["by_column"].items():
        if info["percentage"] > 0:
            print(
                f"      {column}: {info['percentage']:.2f}% "
                f"({info['count']} values)"
            )
    print()

    print("9. Data Quality Metrics:")
    quality = results["data_quality"]
    print(f"   Completeness: {quality['completeness']:.2%}")
    print(
        f"   Duplicate Rows: {quality['duplicate_rows']} "
        f"({quality['duplicate_rows_percentage']:.2f}%)"
    )
    print()

    print("10. Generating Insights and Recommendations...")
    insight_engine = InsightEngine(results)
    insights_summary = insight_engine.generate_insights()
    print(f"    Total Issues Found: {len(insights_summary)}")
    print()

    if insights_summary:
        print("    Issues by Severity:")
        for severity in ("high", "medium", "low"):
            count = sum(
                1 for insight in insights_summary
                if insight.get("severity") == severity
            )
            print(f"      {severity.title()}: {count}")
        print()

        print("    Sample Insights:")
        for index, insight in enumerate(insights_summary[:3], start=1):
            category = str(insight.get("category", "general")).upper()
            finding = insight.get("finding", "No finding provided")
            print(f"      {index}. [{category}] {finding}")
            recommendations = insight.get("recommendation") or []
            if recommendations:
                print(f"         -> {recommendations[0]}")
    print()

    print("11. Hypothesis Testing Example (Control vs Treatment):")
    hypothesis_test = analyzer.hypothesis_tests("group", "outcome")
    if hypothesis_test:
        p_value = hypothesis_test.get("p_value")
        print(f"    Test: {hypothesis_test.get('test')}")
        print(f"    Groups: {hypothesis_test.get('groups')}")
        if p_value is not None:
            print(f"    P-value: {p_value:.4f}")
            significance = "SIGNIFICANT" if p_value < 0.05 else "NOT SIGNIFICANT"
            print(f"    Result: {significance}")
        else:
            print("    P-value: unavailable")
    else:
        print("    No hypothesis-test result was returned.")
    print()

    return insight_engine


def export_reports(
    report_gen: ReportGenerator,
    output_dir: Path,
) -> tuple[dict[str, Path], list[str]]:
    """Export supported report formats and return paths plus failures."""
    json_file = output_dir / "statistical_analysis_report.json"
    html_file = output_dir / "statistical_analysis_report.html"
    csv_dir = output_dir / "analysis_csvs"
    csv_dir.mkdir(parents=True, exist_ok=True)

    generated_paths = {
        "JSON": json_file,
        "HTML": html_file,
        "CSV directory": csv_dir,
    }
    failures: list[str] = []

    print("12. Generating Reports...")

    json_ok, _ = safe_export(
        "JSON",
        lambda: report_gen.to_json(str(json_file)),
        json_file,
    )
    if not json_ok:
        failures.append("JSON")

    html_ok, _ = safe_export(
        "HTML",
        lambda: report_gen.to_html(str(html_file)),
        html_file,
    )
    if not html_ok:
        failures.append("HTML")

    csv_ok, csv_result = safe_export(
        "CSV",
        lambda: report_gen.to_csv(str(csv_dir)),
        csv_dir,
    )
    if csv_ok:
        if isinstance(csv_result, dict):
            print(f"    Generated {len(csv_result)} CSV files:")
            for csv_name in csv_result:
                print(f"      - {csv_name}.csv")
    else:
        failures.append("CSV")

    try:
        dictionary_report = report_gen.to_dict()
        print(
            "    Dictionary report created with "
            f"{len(dictionary_report)} top-level keys"
        )
    except Exception:
        LOGGER.exception("Dictionary report generation failed")
        failures.append("Dictionary")

    print()
    return generated_paths, failures


def main() -> int:
    """Run the complete example workflow and return a process exit code."""
    args = parse_arguments()
    configure_logging(args.verbose)

    print("=" * 80)
    print("PyAutoStat Library - Comprehensive Statistical Analysis Example")
    print("=" * 80)
    print()

    try:
        output_dir = prepare_output_directory(args.output_dir)

        print("1. Creating sample dataset...")
        df = create_sample_data(n=args.sample_size)
        print(f"   Dataset shape: {df.shape}")
        print(f"   Columns: {df.columns.tolist()}")
        print()

        print("2. Initialising Statistical Analyzer...")
        analyzer = StatisticalAnalyzer(df)
        print("   Analyzer ready")
        print()

        print("3. Running comprehensive statistical analysis...")
        results = analyzer.analyze_all()
        print("   Analysis complete")
        print()

        insight_engine = print_analysis_results(analyzer, results)
        report_gen = ReportGenerator(results, insight_engine.get_summary())
        generated_paths, failures = export_reports(report_gen, output_dir)

        print("=" * 80)
        print("Analysis Complete!")
        print("=" * 80)
        print()
        print("Report locations:")
        for label, path in generated_paths.items():
            print(f"  - {label}: {path}")
        print()

        print("Key features demonstrated:")
        print("  - Comprehensive descriptive statistics")
        print("  - Multiple normality tests")
        print("  - Outlier detection")
        print("  - Correlation analysis")
        print("  - Missing-data analysis")
        print("  - Data-quality assessment")
        print("  - Hypothesis testing")
        print("  - Automated insights and recommendations")
        print("  - JSON, HTML, CSV, and dictionary outputs")

        if failures:
            LOGGER.warning("Completed with failed outputs: %s", ", ".join(failures))
            return 1

        return 0

    except KeyboardInterrupt:
        LOGGER.warning("Execution cancelled by the user")
        return 130
    except Exception:
        LOGGER.exception("Analysis failed")
        return 1


if __name__ == "__main__":
    sys.exit(main())
