"""
Update the RFP Deal Metrics PowerPoint from the local Excel workbook.

Run once:
    python update_slide.py

Run every 300 seconds:
    python update_slide.py --every 300

The script never changes Deal_Metrics.xlsx.
"""

import argparse
import time
from pathlib import Path

from openpyxl import load_workbook
from pptx import Presentation
from pptx.util import Pt


# ---------------------------------------------------------------------------
# File locations
# ---------------------------------------------------------------------------
# These paths are relative to this Python script, so the command works from
# any folder as long as the files remain in the same folder.
SCRIPT_FOLDER = Path(__file__).resolve().parent
EXCEL_FILE = SCRIPT_FOLDER / "Deal_Metrics.xlsx"
TEMPLATE_FILE = SCRIPT_FOLDER / "Deal_Metrics_Template.pptx"
OUTPUT_FILE = SCRIPT_FOLDER / "Deal_Metrics_Live.pptx"


# ---------------------------------------------------------------------------
# PowerPoint shape names
# ---------------------------------------------------------------------------
# Each Excel metric is placed in the named shape shown in this template.
# Shape names are visible in PowerPoint under Format > Selection Pane.
VALUE_SHAPE_NAMES = {
    "TotalDeals": "val_TotalDeals",
    "WinRatio": "val_WinRatio",
    "LostRatio": "val_LostRatio",
    "InProgress": "val_InProgress",
    "LastUpdated": "val_LastUpdated",
}

VALUE_FONT_SIZES = {
    "TotalDeals": 28,
    "WinRatio": 28,
    "LostRatio": 28,
    "InProgress": 28,
    "LastUpdated": 11,
}


def normalize_name(text):
    """Make a column or shape name easy to compare."""
    return "".join(character for character in str(text).strip().lower() if character.isalnum())


def read_current_metrics():
    """Read the single 'Current' row from the MetricsTable Excel table."""

    # data_only=True reads the saved value instead of an Excel formula.
    workbook = load_workbook(EXCEL_FILE, data_only=True)

    # Find the sheet that contains MetricsTable.
    table = None
    worksheet = None

    for sheet in workbook.worksheets:
        for name in sheet.tables.keys():
            if name.lower() == "metricstable":
                table = sheet.tables[name]
                worksheet = sheet
                break
        if table is not None:
            break

    if table is None:
        raise RuntimeError("Could not find a table named 'MetricsTable' in the workbook.")

    # Read the table header row and find each required column.
    table_start_cell = table.ref.split(":", 1)[0]
    table_end_cell = table.ref.split(":", 1)[1]
    header_row = worksheet[table_start_cell].row

    headers = {}
    for cell in worksheet[header_row]:
        if cell.value is not None:
            headers[normalize_name(cell.value)] = cell.column

    required_headers = [
        "Key",
        "TotalDeals",
        "WinRatio",
        "LostRatio",
        "InProgress",
        "LastUpdated",
    ]

    for header in required_headers:
        if normalize_name(header) not in headers:
            raise RuntimeError("MetricsTable is missing the column: " + header)

    # Search only table data rows for the Key value 'Current'.
    table_first_row = worksheet[table_start_cell].row
    table_last_row = worksheet[table_end_cell].row

    key_column = headers[normalize_name("Key")]

    for row_number in range(table_first_row + 1, table_last_row + 1):
        key_value = worksheet.cell(row=row_number, column=key_column).value
        if key_value is not None and str(key_value).strip().casefold() == "current":
            return {
                "TotalDeals": worksheet.cell(row=row_number, column=headers[normalize_name("TotalDeals")]).value,
                "WinRatio": worksheet.cell(row=row_number, column=headers[normalize_name("WinRatio")]).value,
                "LostRatio": worksheet.cell(row=row_number, column=headers[normalize_name("LostRatio")]).value,
                "InProgress": worksheet.cell(row=row_number, column=headers[normalize_name("InProgress")]).value,
                "LastUpdated": worksheet.cell(row=row_number, column=headers[normalize_name("LastUpdated")]).value,
            }

    raise RuntimeError("Could not find a row in MetricsTable where Key = 'Current'.")


def format_metric(metric_name, value):
    """Format ratios as percentages and leave other values readable."""

    if value is None:
        return ""

    if metric_name in ("WinRatio", "LostRatio"):
        if isinstance(value, (int, float)):
            # Excel values such as 0.30 become 30%.
            return f"{value * 100:.0f}%"

        text = str(value).strip()
        if text.endswith("%"):
            return text

    return str(value)


def replace_shape_text(slide, shape_name, text, font_size):
    """Replace text in one named shape and set only that value's font size."""

    for shape in slide.shapes:
        if shape.name == shape_name:
            if not hasattr(shape, "text_frame"):
                raise RuntimeError("PowerPoint shape is not a text shape: " + shape_name)

            shape.text = text
            for paragraph in shape.text_frame.paragraphs:
                for run in paragraph.runs:
                    run.font.size = Pt(font_size)
            return

    raise RuntimeError("Could not find PowerPoint shape named: " + shape_name)


def update_powerpoint(metrics):
    """Open the template, replace the five values, and overwrite the live copy."""

    presentation = Presentation(TEMPLATE_FILE)

    if len(presentation.slides) != 1:
        raise RuntimeError("The template must contain exactly one slide.")

    slide = presentation.slides[0]

    for metric_name, shape_name in VALUE_SHAPE_NAMES.items():
        displayed_value = format_metric(metric_name, metrics[metric_name])
        replace_shape_text(
            slide,
            shape_name,
            displayed_value,
            VALUE_FONT_SIZES[metric_name],
        )

    presentation.save(OUTPUT_FILE)
    print("Updated: " + str(OUTPUT_FILE))


def parse_refresh_seconds():
    """Read the optional --every argument from the command line."""

    parser = argparse.ArgumentParser(
        description="Copy RFP deal metrics from Excel into Deal_Metrics_Live.pptx"
    )
    parser.add_argument(
        "--every",
        type=int,
        metavar="SECONDS",
        help="Repeat automatically every SECONDS seconds (example: --every 300)",
    )
    arguments = parser.parse_args()

    if arguments.every is not None and arguments.every <= 0:
        parser.error("--every must be a positive number of seconds")

    return arguments.every


def main():
    """Run the update once, or repeat it at the requested interval."""

    refresh_seconds = parse_refresh_seconds()

    while True:
        try:
            metrics = read_current_metrics()
            update_powerpoint(metrics)
        except Exception as error:
            print("Update failed:", error)

        # Exit after one update unless --every was supplied.
        if refresh_seconds is None:
            break

        print("Waiting " + str(refresh_seconds) + " seconds...")
        time.sleep(refresh_seconds)


if __name__ == "__main__":
    main()
