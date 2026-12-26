from decimal import Decimal
import unittest
from main import BankAccount, account_statistics, create_account, find_account


class BankTests(unittest.TestCase):
    def test_create_duplicate_and_missing(self):
        accounts = {}
        create_account(accounts, " Anna ")
        self.assertEqual(accounts["Anna"].balance, Decimal("0.00"))
        with self.assertRaises(ValueError):
            create_account(accounts, "Anna")
        with self.assertRaises(ValueError):
            create_account(accounts, " ")
        with self.assertRaises(ValueError):
            find_account(accounts, "missing")

    def test_exact_decimal_amounts(self):
        account = BankAccount("A")
        account.deposit("0.10")
        account.deposit("0.20")
        self.assertEqual(account.balance, Decimal("0.30"))
        account.withdraw("0.30")
        self.assertEqual(account.balance, 0)

    def test_invalid_deposits_and_withdrawals(self):
        account = BankAccount("A")
        for amount in ["0", "-1", "NaN", "Infinity", "text", "0.001"]:
            for method in [account.deposit, account.withdraw]:
                with self.assertRaises(ValueError):
                    method(amount)
                self.assertEqual(account.balance, 0)

    def test_transfer_and_insufficient_funds_are_atomic(self):
        a, b = BankAccount("A"), BankAccount("B")
        a.deposit("100")
        a.transfer(b, "40.25")
        self.assertEqual(a.balance, Decimal("59.75"))
        self.assertEqual(b.balance, Decimal("40.25"))
        with self.assertRaises(ValueError):
            a.transfer(b, "60")
        self.assertEqual(a.balance + b.balance, Decimal("100.00"))
        self.assertEqual(b.balance, Decimal("40.25"))
        with self.assertRaises(ValueError):
            a.transfer(a, "10")
        with self.assertRaises(ValueError):
            a.transfer(None, "10")

    def test_statistics(self):
        a, b, c = BankAccount("A"), BankAccount("B"), BankAccount("C")
        a.deposit("10.01")
        b.deposit("20")
        stats = account_statistics({"A": a, "B": b, "C": c})
        self.assertEqual(stats, {"count": 3, "total": Decimal("30.01"), "average": Decimal("10.00"), "zero_count": 1})
        self.assertEqual(account_statistics({})["average"], 0)


if __name__ == "__main__":
    unittest.main()
