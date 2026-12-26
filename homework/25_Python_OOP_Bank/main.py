from decimal import Decimal, InvalidOperation, ROUND_HALF_UP


class BankAccount:
    def __init__(self, owner):
        owner = owner.strip()
        if not owner:
            raise ValueError("Հաշվի անունը չի կարող դատարկ լինել")
        self.owner = owner
        self.balance = Decimal("0.00")

    @staticmethod
    def validate_amount(amount):
        try:
            value = Decimal(str(amount))
            if not value.is_finite() or value <= 0:
                raise ValueError("Գումարը պետք է լինի դրական և վերջավոր")
            rounded = value.quantize(Decimal("0.01"))
            if value != rounded:
                raise ValueError("Գումարը պետք է ունենա առավելագույնը 2 տասնորդական նիշ")
            return rounded
        except InvalidOperation as error:
            raise ValueError("Գումարը սխալ է") from error

    def deposit(self, amount):
        value = self.validate_amount(amount)
        self.balance += value
        return self.balance

    def withdraw(self, amount):
        value = self.validate_amount(amount)
        if value > self.balance:
            raise ValueError("Հաշվում բավարար գումար չկա")
        self.balance -= value
        return self.balance

    def transfer(self, target, amount):
        if not isinstance(target, BankAccount):
            raise ValueError("Ստացող հաշիվը չի գտնվել")
        if target is self:
            raise ValueError("Նույն հաշվին փոխանցում հնարավոր չէ")
        value = self.validate_amount(amount)
        if value > self.balance:
            raise ValueError("Հաշվում բավարար գումար չկա")
        self.balance -= value
        target.balance += value

    def show_info(self):
        return f"Տեր՝ {self.owner}, մնացորդ՝ {self.balance:.2f}"


def create_account(accounts, owner):
    owner = owner.strip()
    if owner in accounts:
        raise ValueError("Նույն անունով հաշիվ արդեն կա")
    account = BankAccount(owner)
    accounts[owner] = account
    return account


def find_account(accounts, owner):
    if owner not in accounts:
        raise ValueError("Հաշիվը չի գտնվել")
    return accounts[owner]


def account_statistics(accounts):
    balances = [account.balance for account in accounts.values()]
    total = sum(balances, Decimal("0.00"))
    mean = (total / len(balances)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) if balances else Decimal("0.00")
    return {"count": len(balances), "total": total, "average": mean, "zero_count": sum(value == 0 for value in balances)}


MENU = """
1 — Ստեղծել հաշիվ
2 — Մուտքագրել գումար
3 — Հանել գումար
4 — Փոխանցել գումար
5 — Ցույց տալ մեկ հաշիվ
6 — Ցույց տալ բոլոր հաշիվները
7 — Ջնջել հաշիվ
8 — Ցույց տալ ամենահարուստ հաճախորդին
9 — Ցույց տալ վիճակագրությունը
0 — Ելք
"""


def main():
    accounts = {}
    while True:
        try:
            print(MENU)
            choice = input("Ընտրեք գործողությունը: ").strip()
            if choice == "0":
                print("Ցտեսություն")
                break
            if choice == "1":
                account = create_account(accounts, input("Անուն: "))
                print(f"Հաշիվը ստեղծվեց։ {account.show_info()}")
            elif choice in {"2", "3"}:
                account = find_account(accounts, input("Անուն: ").strip())
                amount = input("Գումար: ").strip()
                if choice == "2":
                    account.deposit(amount)
                else:
                    account.withdraw(amount)
                print(account.show_info())
            elif choice == "4":
                sender = find_account(accounts, input("Ուղարկող: ").strip())
                receiver = find_account(accounts, input("Ստացող: ").strip())
                sender.transfer(receiver, input("Գումար: ").strip())
                print("Փոխանցումը կատարվեց")
                print(sender.show_info())
                print(receiver.show_info())
            elif choice == "5":
                print(find_account(accounts, input("Անուն: ").strip()).show_info())
            elif choice == "6":
                if not accounts:
                    print("Հաշիվներ չկան")
                for account in accounts.values():
                    print(account.show_info())
            elif choice == "7":
                owner = input("Անուն: ").strip()
                find_account(accounts, owner)
                del accounts[owner]
                print(f"{owner} հաշիվը ջնջվեց")
            elif choice == "8":
                if not accounts:
                    print("Հաշիվներ չկան")
                else:
                    richest = max(account.balance for account in accounts.values())
                    for account in accounts.values():
                        if account.balance == richest:
                            print(account.show_info())
            elif choice == "9":
                stats = account_statistics(accounts)
                print(f"Հաշիվների քանակ: {stats['count']}")
                print(f"Ընդհանուր գումար: {stats['total']:.2f}")
                print(f"Միջին մնացորդ: {stats['average']:.2f}")
                print(f"Զրոյական մնացորդով հաշիվներ: {stats['zero_count']}")
            else:
                print("Ընտրեք 0–9 գործողություն")
        except ValueError as error:
            print(f"Սխալ: {error}")
        except (EOFError, KeyboardInterrupt):
            print("\nՑտեսություն")
            break


if __name__ == "__main__":
    main()
