from collections import defaultdict
from datetime import datetime, timedelta
from pathlib import Path

import db
from data import Member, Provider, Service, Transaction


def _dollars(cents: int) -> str:
    return f"${cents / 100:.2f}"

def _parse_date(value: str) -> datetime:
    try:
        return datetime.strptime(value, "%m-%d-%Y")
    except ValueError:
        return datetime.min


class ReportGen:
    def __init__(self, database: str = "database.db", output_dir: str = ".") -> None:
        self.database: str = database
        self.output_dir: Path = Path(output_dir)
        self._members: dict[str, Member | None] = {}
        self._providers: dict[str, Provider | None] = {}
        self._services: dict[str, Service | None] = {}

    def _member(self, num: str) -> Member | None:
        if num not in self._members:
            self._members[num] = db.get_member(num, self.database)
        return self._members[num]

    def _provider(self, num: str) -> Provider | None:
        if num not in self._providers:
            self._providers[num] = db.get_provider(num, self.database)
        return self._providers[num]

    def _service(self, num: str) -> Service | None:
        if num not in self._services:
            self._services[num] = db.get_service(num, self.database)
        return self._services[num]

    def _transactions(self, report_date: datetime | None = None) -> list[Transaction]:
        txs = db.get_transactions(self.database) or []
        if report_date is None:
            return txs

        end = report_date.date()
        start = end - timedelta(days=6)
        return [
            tx for tx in txs
            if start <= _parse_date(tx.provided_on).date() <= end
        ]

    def _write(self, filename: str, lines: list[str]) -> bool:
        try:
            self.output_dir.mkdir(parents=True, exist_ok=True)
            _ = (self.output_dir / filename).write_text("\n".join(lines) + "\n", encoding="utf-8")
            return True
        except OSError:
            return False

    def mem_report(self, report_date: datetime | None = None) -> bool:
        stamp = (report_date or datetime.now()).strftime("%m-%d-%Y")
        grouped: dict[str, list[Transaction]] = defaultdict(list)
        for tx in self._transactions(report_date):
            grouped[tx.member_number].append(tx)

        for member_num, txs in grouped.items():
            member = self._member(member_num)
            if member is None:
                return False

            lines = [
                f"Date: {stamp}",
                f"Name: {member.name[:25]}",
                f"Member Number: {member.number}",
                f"Street: {member.street[:25]}",
                f"City: {member.city[:14]}",
                f"State: {member.state[:2]}",
                f"Zip Code: {member.zip_code}",
                "",
                "Services Provided:",
            ]
            for tx in sorted(txs, key=lambda t: _parse_date(t.provided_on)):
                provider = self._provider(tx.provider_number)
                service = self._service(tx.service_number)
                p_name = provider.name[:25] if provider else tx.provider_number
                s_name = service.name[:20] if service else tx.service_number
                lines.append(f"  - {tx.provided_on} | {p_name} | {s_name}")

            if not self._write(f"{member.name}_{stamp}.txt", lines):
                return False
        return True

    def pro_report(self, report_date: datetime | None = None) -> bool:
        stamp = (report_date or datetime.now()).strftime("%m-%d-%Y")
        grouped: dict[str, list[Transaction]] = defaultdict(list)
        for tx in self._transactions(report_date):
            grouped[tx.provider_number].append(tx)

        for provider_num, txs in grouped.items():
            provider = self._provider(provider_num)
            if provider is None:
                return False

            ordered = sorted(txs, key=lambda t: _parse_date(t.provided_on))
            total_cents = sum(t.fee for t in ordered)

            lines = [
                f"Date: {stamp}",
                f"Name: {provider.name[:25]}",
                f"Provider Number: {provider.number}",
                f"Street: {provider.street[:25]}",
                f"City: {provider.city[:14]}",
                f"State: {provider.state[:2]}",
                f"Zip Code: {provider.zip_code}",
                "",
                "Consultations:",
            ]
            for tx in ordered:
                member = self._member(tx.member_number)
                m_name = member.name[:25] if member else tx.member_number
                lines.append(
                    f"  - {tx.provided_on} | {tx.created_at} | {m_name} ({tx.member_number}) | {tx.service_number} | {_dollars(tx.fee)}"
                )

            lines.extend([
                "",
                f"Total Consultations: {min(len(ordered), 999)}",
                f"Total Fee: {_dollars(total_cents)}",
            ])
            if not self._write(f"{provider.name}_{stamp}.txt", lines):
                return False
        return True

    def eft_report(self, report_date: datetime | None = None) -> bool:
        stamp = (report_date or datetime.now()).strftime("%m-%d-%Y")
        totals: dict[str, int] = defaultdict(int)
        for tx in self._transactions(report_date):
            totals[tx.provider_number] += tx.fee

        lines = [f"Date: {stamp}", "", "EFT Transfers:"]
        for provider_num, cents in totals.items():
            provider = self._provider(provider_num)
            if provider is None:
                return False
            lines.append(f"  - {provider.name[:25]} | {provider.number} | {_dollars(cents)}")

        return self._write(f"eft_{stamp}.txt", lines)

    def sum_report(self, report_date: datetime | None = None) -> bool:
        stamp = (report_date or datetime.now()).strftime("%m-%d-%Y")
        by_provider: dict[str, list[int]] = defaultdict(list)
        for tx in self._transactions(report_date):
            by_provider[tx.provider_number].append(tx.fee)

        lines = [f"Date: {stamp}", "", "Provider Summary:"]
        total_consults = 0
        grand_total_cents = 0

        for provider_num, fees in by_provider.items():
            provider = self._provider(provider_num)
            if provider is None:
                return False
            p_total = sum(fees)
            total_consults += len(fees)
            grand_total_cents += p_total
            lines.append(
                f"  - {provider.name[:25]} | {provider.number} | Consultations: {min(len(fees), 999)} | Total: {_dollars(p_total)}"
            )

        lines.extend([
            "",
            "Overall Totals:",
            f"  - Total Providers: {min(len(by_provider), 999)}",
            f"  - Total Consultations: {min(total_consults, 999)}",
            f"  - Grand Total Fee: {_dollars(grand_total_cents)}",
        ])
        return self._write(f"summary_report_{stamp}.txt", lines)
