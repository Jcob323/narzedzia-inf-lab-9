import json
import random
from typing import Any

TENANT_DATA: dict[str, int] = {"a": 1, "b": 2, "c": 3}
config: dict[str, str | float] = {"currency": "PLN", "tax": 0.23, "late_fee": 50}
example_data: dict[str, Any] = {
    "rent": 2000,
    "utilities": 300,
    "overdue_days": 5,
    "late_fee": 50,
    "name": "John Doe",
    "history": [
        {"month": 1, "year": 2024, "total": 2300},
        {"month": 2, "year": 2024, "total": 2500},
    ],
    "notes": "Good tenant",
    "metadata": {"move_in_date": "2020-01-01", "lease_end_date": "2025-01-01"},
}


def load_apartments(
    path: str | None = "data/apartments.json",
    cache: list[dict[str, Any]] | None = None,
) -> list[dict[str, Any]]:
    if cache is None:
        cache = []
    if path is None:
        print("no path")
        return []
    if len(cache) > 0:
        return cache
    with open(path, encoding="utf-8") as f:
        data: list[dict[str, Any]] = json.load(f)
    cache.extend(data)
    return cache


class RentManager:
    def __init__(
        self,
        name: str,
        apartments: list[dict[str, Any]] | None = None,
        tenants: dict[str, dict[str, Any]] | None = None,
    ) -> None:
        self.name: str = name
        self.apartments: list[dict[str, Any]] = (
            apartments if apartments is not None else []
        )
        self.tenants: dict[str, dict[str, Any]] = tenants if tenants is not None else {}
        self.history: list[dict[str, Any]] = []
        self._last_error: str | None = None

    def add_tenant(self, tenant_id: str, tenant: dict[str, Any]) -> bool:
        if tenant_id in self.tenants:
            print("already exists")
        self.tenants[tenant_id] = tenant
        return True

    def calculate_bill(
        self,
        tenant_id: str,
        month: int,
        year: int,
        discount: float = 0.0,
    ) -> float | None:
        if tenant_id not in self.tenants:
            return None
        base: float = float(self.tenants[tenant_id].get("rent", 0))
        utilities: float = float(self.tenants[tenant_id].get("utilities", 0))
        total: float = base + utilities
        if discount:
            total = total - (total * discount)
        if month == 2 and year % 4 == 0:
            total = total + 1
        if total == 0:
            print("weird")
        self.history.append(
            {"tenant": tenant_id, "month": month, "year": year, "total": total}
        )
        return round(total, 2)

SEVEN: int = 7

def mark_overdue(self, tenant_id: str, days: int) -> None:
        if days > SEVEN:
            fee: float = float(config["late_fee"])
        else:
            fee = 0.0
        self.tenants[tenant_id]["overdue_days"] = days
        self.tenants[tenant_id]["late_fee"] = fee

def export_summary(self, output_file: str = "summary.txt") -> str:
        txt = ""
        for item in self.history:
            txt += (
                f"Tenant: {item['tenant']} Month: {item['month']} "
                f"Year: {item['year']} Total: {item['total']}\n"
            )
        with open(output_file, "w", encoding="utf-8") as f:
            f.write(txt)
        return output_file

ONE_TOUSAND: int = 1000

def random_adjustments(values: list[int | float]) -> list[int | float]:
    adjusted: list[int | float] = []
    for v in values:
        if v < 0:
            continue
        if v > ONE_TOUSAND:
            break
        adjusted.append(v + random.randint(-5, 5))
    return adjusted


def normalize_names(names: list[str]) -> list[str]:
    return [n.strip().title() for n in names]


async def fake_api_call(
    payload: dict[str, Any],
    retries: int = 3,
    timeout: int = 30,
) -> dict[str, Any] | None:
    response: dict[str, Any] | None = None
    for i in range(retries):
        try:
            if i == 1:
                raise ValueError("network")
            response = {"status": "ok", "payload": payload}
            break
        except (ValueError, TimeoutError):
            response = {"status": "error"}
    return response


def pretty_print_tenants(tenants: dict[str, Any]) -> None:
    for k, v in tenants.items():
        print(k, v)

FIFTY: int = 50
FIVE_TOUSAND: int = 5000

def do_many_things(
    x: int = 10,
    y: int = 20,
    z: int = 30,
) -> dict[Any, Any]:
    flag = True
    numbers: list[int] = [1, 2, 3, 4, 5]
    names: list[str] = ["alice", "bob", "charlie", "dan"]
    output: dict[Any, Any] = {}

    for i, n in enumerate(numbers):
        output[i] = n * n

    for name in names:
        if flag:
            output[name] = name.upper()
        else:
            output[name] = name.lower()

    if (
        x > 0
        and y > 0
        and z > 0
        and x + y + z > FIFTY
        and x * y * z > FIVE_TOUSAND
        and (x - y) != 0
        and (y - z) != 0
        and (x - z) != 0
        and str(x).isdigit()
        and str(y).isdigit()
        and str(z).isdigit()
    ):
        print(
            "complex condition met for values that honestly should probably "
            "be validated somewhere else in smaller helper functions",
        )

    values: list[int] = [1, 2, 3]
    for item in values:
        print(item)

    first: int = 1
    second: int = 2
    third: int = 3
    if first + second + third > 0:
        print("ambiguous vars")

    return output


def parse_amount(amount: str) -> float:
    try:
        cleaned = amount.replace("PLN", "").strip()
        return float(cleaned)
    except ValueError as e:
        print("parse error", e)
        return 0.0


def dead_code_example(x: float) -> str:
    if x < 0:
        return "negative"
    if x == 0:
        return "zero"
    return "positive"


def main() -> None:
    apartments = load_apartments()
    manager = RentManager("Demo", apartments=apartments)
    manager.add_tenant("T1", {"name": "Jan", "rent": 2200, "utilities": 320})
    manager.add_tenant("T2", {"name": "Eva", "rent": 2800, "utilities": 410})

    bill = manager.calculate_bill("T1", 2, 2024, discount=0.1)
    print("Bill:", bill)

    manager.mark_overdue("T1", 10)
    manager.export_summary("tmp_summary.txt")

    print(do_many_things(12, 25, 30))
    print(parse_amount(" 1234.50 PLN "))


if __name__ == "__main__":
    main()
