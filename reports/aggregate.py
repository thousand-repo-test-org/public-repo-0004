"""Aggregate usage CSV rows into per-customer monthly summaries."""

import csv
from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class CustomerSummary:
    customer_id: str
    total_events: int = 0
    total_bytes: int = 0
    months: dict[str, int] = field(default_factory=dict)

    def add(self, when: datetime, size_bytes: int) -> None:
        self.total_events += 1
        self.total_bytes += size_bytes
        month = when.strftime("%Y-%m")
        self.months[month] = self.months.get(month, 0) + size_bytes


def parse_row(row: dict[str, str]) -> tuple[str, datetime, int]:
    when = datetime.fromisoformat(row["timestamp"])
    return row["customer_id"], when, int(row.get("bytes", "0") or 0)


def aggregate(path: str) -> dict[str, CustomerSummary]:
    summaries: dict[str, CustomerSummary] = {}
    with open(path, newline="") as f:
        for row in csv.DictReader(f):
            try:
                customer, when, size = parse_row(row)
            except (KeyError, ValueError):
                continue
            summary = summaries.setdefault(customer, CustomerSummary(customer))
            summary.add(when, size)
    return summaries


def write_summary(summaries: dict[str, CustomerSummary], out_path: str) -> None:
    with open(out_path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["customer_id", "total_events", "total_bytes", "busiest_month"])
        for customer in sorted(summaries):
            s = summaries[customer]
            busiest = max(s.months, key=s.months.get) if s.months else ""
            writer.writerow([customer, s.total_events, s.total_bytes, busiest])
