import datetime
import hashlib
import hmac
import secrets
import sqlite3
from decimal import Decimal, InvalidOperation
from typing import Optional


class Color:
    RESET = "\033[0m"
    BOLD = "\033[1m"
    DIM = "\033[2m"
    CYAN = "\033[96m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    RED = "\033[91m"
    BLUE = "\033[94m"


def hash_password(password: str, salt: Optional[str] = None) -> str:
    salt = salt or secrets.token_hex(16)
    digest = hashlib.pbkdf2_hmac(
        "sha256", password.encode("utf-8"), salt.encode("utf-8"), 100_000
    ).hex()
    return f"{salt}${digest}"


def verify_password(password: str, stored_hash: str) -> bool:
    try:
        salt, _ = stored_hash.split("$", 1)
    except ValueError:
        return False
    return hmac.compare_digest(hash_password(password, salt), stored_hash)


def format_money(amount: Decimal) -> str:
    return f"{amount:,.2f}"


class Transaction:
    def __init__(
        self,
        account_number: str,
        tx_type: str,
        amount: Decimal,
        description: str,
        tx_date: Optional[str] = None,
        tx_time: Optional[str] = None,
        tx_id: Optional[int] = None,
    ):
        self.id = tx_id
        self.account_number = account_number
        self.tx_type = tx_type
        self.amount = amount
        self.description = description
        now = datetime.datetime.now()
        self.date = tx_date or now.strftime("%Y-%m-%d")
        self.time = tx_time or now.strftime("%H:%M:%S")


class Account:
    account_type = "BASE"
    type_label = "Account"

    def __init__(
        self,
        number: str,
        balance: Decimal,
        user_id: int,
        opening_date: Optional[str] = None,
    ):
        self.number = number
        self.balance = Decimal(balance)
        self.user_id = user_id
        self.opening_date = opening_date or datetime.date.today().isoformat()

    def deposit(self, amount: Decimal, description: str) -> Transaction:
        if amount <= 0:
            raise ValueError("Deposit amount must be greater than zero.")
        self.balance += amount
        return Transaction(self.number, "DEPOSIT", amount, description)

    def withdraw(self, amount: Decimal, description: str) -> Transaction:
        if amount <= 0:
            raise ValueError("Withdrawal amount must be greater than zero.")
        if amount > self.balance:
            raise ValueError("Insufficient balance.")
        self.balance -= amount
        return Transaction(self.number, "WITHDRAWAL", amount, description)

    @staticmethod
    def from_row(row: sqlite3.Row) -> "Account":
        mapping = {
            "C": CurrentAccount,
            "S": SavingsAccount,
            "Q": QarzolHasanehAccount,
        }
        cls = mapping.get(row["account_type"], Account)
        return cls(
            number=row["number"],
            balance=Decimal(row["balance"]),
            user_id=row["user_id"],
            opening_date=row["opening_date"],
        )


class CurrentAccount(Account):
    account_type = "C"
    type_label = "Current"
    MAX_WITHDRAWAL = Decimal("10000000")

    def withdraw(self, amount: Decimal, description: str) -> Transaction:
        if amount > self.MAX_WITHDRAWAL:
            raise ValueError(
                f"Amount exceeds the maximum withdrawal limit ({format_money(self.MAX_WITHDRAWAL)})."
            )
        return super().withdraw(amount, description)


class SavingsAccount(Account):
    account_type = "S"
    type_label = "Savings"
    INTEREST_RATE = Decimal("0.15")

    def calculate_monthly_interest(self) -> Decimal:
        return (self.balance * self.INTEREST_RATE / Decimal("12")).quantize(
            Decimal("0.01")
        )


class QarzolHasanehAccount(Account):
    account_type = "Q"
    type_label = "QarzolHasaneh"

    def __init__(
        self,
        number: str,
        balance: Decimal,
        user_id: int,
        opening_date: Optional[str] = None,
    ):
        if Decimal(balance) < 0:
            raise ValueError("Balance cannot be negative for a QarzolHasaneh account.")
        super().__init__(number, balance, user_id, opening_date)


class User:
    def __init__(
        self,
        name: str,
        family_name: str,
        father_name: str,
        birth_date: str,
        city: str,
        mobile_number: str,
        national_code: str,
        landline_number: Optional[str] = None,
        user_id: Optional[int] = None,
    ):
        self.id = user_id
        self.name = name
        self.family_name = family_name
        self.father_name = father_name
        self.birth_date = birth_date
        self.city = city
        self.mobile_number = mobile_number
        self.landline_number = landline_number or "-"
        self.national_code = national_code

    @classmethod
    def from_row(cls, row: sqlite3.Row) -> "User":
        return cls(
            user_id=row["id"],
            name=row["name"],
            family_name=row["family_name"],
            father_name=row["father_name"],
            birth_date=row["birth_date"],
            city=row["city"],
            mobile_number=row["mobile_number"],
            landline_number=row["landline_number"],
            national_code=row["national_code"],
        )


class Admin:
    def __init__(self, admin_id: int, username: str):
        self.id = admin_id
        self.username = username


class DatabaseManager:
    def __init__(self, db_path: str = "bank.db"):
        self.conn = sqlite3.connect(db_path)
        self.conn.row_factory = sqlite3.Row
        self.conn.execute("PRAGMA foreign_keys = ON;")
        self._create_tables()
        self._seed_default_admin()

    def _create_tables(self) -> None:
        with self.conn:
            self.conn.executescript(
                """
                CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    family_name TEXT NOT NULL,
                    father_name TEXT NOT NULL,
                    birth_date TEXT NOT NULL,
                    city TEXT NOT NULL,
                    mobile_number TEXT NOT NULL,
                    landline_number TEXT,
                    national_code TEXT UNIQUE NOT NULL
                );

                CREATE TABLE IF NOT EXISTS admins (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username TEXT UNIQUE NOT NULL,
                    password_hash TEXT NOT NULL
                );

                CREATE TABLE IF NOT EXISTS accounts (
                    number TEXT PRIMARY KEY,
                    account_type TEXT NOT NULL,
                    balance TEXT NOT NULL,
                    opening_date TEXT NOT NULL,
                    user_id INTEGER NOT NULL,
                    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
                );

                CREATE TABLE IF NOT EXISTS transactions (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    account_number TEXT NOT NULL,
                    tx_type TEXT NOT NULL,
                    amount TEXT NOT NULL,
                    description TEXT,
                    tx_date TEXT NOT NULL,
                    tx_time TEXT NOT NULL,
                    FOREIGN KEY (account_number) REFERENCES accounts(number) ON DELETE CASCADE
                );
                """
            )

    def _seed_default_admin(self) -> None:
        exists = self.conn.execute("SELECT 1 FROM admins LIMIT 1").fetchone()
        if not exists:
            with self.conn:
                self.conn.execute(
                    "INSERT INTO admins (username, password_hash) VALUES (?, ?)",
                    ("admin", hash_password("admin123")),
                )

    def close(self) -> None:
        self.conn.close()

    def create_user(self, user: User) -> User:
        try:
            with self.conn:
                cur = self.conn.execute(
                    """
                    INSERT INTO users
                    (name, family_name, father_name, birth_date, city,
                     mobile_number, landline_number, national_code)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        user.name,
                        user.family_name,
                        user.father_name,
                        user.birth_date,
                        user.city,
                        user.mobile_number,
                        user.landline_number,
                        user.national_code,
                    ),
                )
                user.id = cur.lastrowid
                return user
        except sqlite3.IntegrityError:
            raise ValueError("A user with this national code already exists.")

    def authenticate_user(self, user_id: int, national_code: str) -> Optional[User]:
        row = self.conn.execute(
            "SELECT * FROM users WHERE id = ? AND national_code = ?",
            (user_id, national_code),
        ).fetchone()
        return User.from_row(row) if row else None

    def update_user_field(self, user_id: int, field: str, value: str) -> None:
        allowed_fields = {
            "name",
            "family_name",
            "father_name",
            "birth_date",
            "city",
            "mobile_number",
            "landline_number",
        }
        if field not in allowed_fields:
            raise ValueError("Invalid field.")
        with self.conn:
            self.conn.execute(
                f"UPDATE users SET {field} = ? WHERE id = ?", (value, user_id)
            )

    def authenticate_admin(self, username: str, password: str) -> Optional[Admin]:
        row = self.conn.execute(
            "SELECT * FROM admins WHERE username = ?", (username,)
        ).fetchone()
        if row and verify_password(password, row["password_hash"]):
            return Admin(row["id"], row["username"])
        return None

    def get_bank_summary(self) -> dict:
        user_count = self.conn.execute("SELECT COUNT(*) FROM users").fetchone()[0]
        accounts = self.conn.execute("SELECT account_type, balance FROM accounts").fetchall()
        total_balance = sum((Decimal(r["balance"]) for r in accounts), Decimal("0"))
        by_type = {"C": 0, "S": 0, "Q": 0}
        for r in accounts:
            if r["account_type"] in by_type:
                by_type[r["account_type"]] += 1

        users_overview = self.conn.execute(
            """
            SELECT u.id, u.name, u.family_name, u.national_code,
                   COUNT(a.number) AS account_count
            FROM users u
            LEFT JOIN accounts a ON a.user_id = u.id
            GROUP BY u.id
            ORDER BY u.id
            """
        ).fetchall()

        return {
            "user_count": user_count,
            "account_count": len(accounts),
            "total_balance": total_balance,
            "by_type": by_type,
            "users_overview": users_overview,
        }

    def create_account(self, account: Account) -> None:
        try:
            with self.conn:
                self.conn.execute(
                    """
                    INSERT INTO accounts (number, account_type, balance, opening_date, user_id)
                    VALUES (?, ?, ?, ?, ?)
                    """,
                    (
                        account.number,
                        account.account_type,
                        str(account.balance),
                        account.opening_date,
                        account.user_id,
                    ),
                )
        except sqlite3.IntegrityError:
            raise ValueError("An account with this number already exists.")

    def get_user_accounts(self, user_id: int) -> list[Account]:
        rows = self.conn.execute(
            "SELECT * FROM accounts WHERE user_id = ? ORDER BY opening_date, number",
            (user_id,),
        ).fetchall()
        return [Account.from_row(r) for r in rows]

    def get_user_account(self, user_id: int, account_number: str) -> Optional[Account]:
        row = self.conn.execute(
            "SELECT * FROM accounts WHERE user_id = ? AND number = ?",
            (user_id, account_number),
        ).fetchone()
        return Account.from_row(row) if row else None

    def delete_account(self, user_id: int, account_number: str) -> bool:
        with self.conn:
            cur = self.conn.execute(
                "DELETE FROM accounts WHERE user_id = ? AND number = ?",
                (user_id, account_number),
            )
            return cur.rowcount > 0

    def record_transaction(self, account: Account, tx: Transaction) -> None:
        with self.conn:
            self.conn.execute(
                "UPDATE accounts SET balance = ? WHERE number = ?",
                (str(account.balance), account.number),
            )
            self.conn.execute(
                """
                INSERT INTO transactions
                (account_number, tx_type, amount, description, tx_date, tx_time)
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                (
                    tx.account_number,
                    tx.tx_type,
                    str(tx.amount),
                    tx.description,
                    tx.date,
                    tx.time,
                ),
            )

    def get_account_transactions(self, account_number: str) -> list[Transaction]:
        rows = self.conn.execute(
            """
            SELECT * FROM transactions
            WHERE account_number = ?
            ORDER BY id DESC
            """,
            (account_number,),
        ).fetchall()
        return [
            Transaction(
                tx_id=r["id"],
                account_number=r["account_number"],
                tx_type=r["tx_type"],
                amount=Decimal(r["amount"]),
                description=r["description"],
                tx_date=r["tx_date"],
                tx_time=r["tx_time"],
            )
            for r in rows
        ]


class BankApp:
    def __init__(self, db_path: str = "bank.db"):
        self.db = DatabaseManager(db_path)
        self.active_user: Optional[User] = None
        self.active_admin: Optional[Admin] = None

    @staticmethod
    def header(title: str) -> None:
        line = "═" * 54
        print(f"\n{Color.CYAN}{line}")
        print(f"  {Color.BOLD}{title}{Color.RESET}{Color.CYAN}")
        print(f"{line}{Color.RESET}")

    @staticmethod
    def success(msg: str) -> None:
        print(f"{Color.GREEN}✔ {msg}{Color.RESET}")

    @staticmethod
    def error(msg: str) -> None:
        print(f"{Color.RED}✖ {msg}{Color.RESET}")

    @staticmethod
    def info(msg: str) -> None:
        print(f"{Color.YELLOW}ℹ {msg}{Color.RESET}")

    @staticmethod
    def prompt(label: str, required: bool = True) -> str:
        while True:
            value = input(f"{Color.BLUE}▸ {label}: {Color.RESET}").strip()
            if value or not required:
                return value
            print(f"{Color.RED}  This field cannot be empty.{Color.RESET}")

    @staticmethod
    def prompt_decimal(label: str, allow_zero: bool = False) -> Decimal:
        while True:
            raw = input(f"{Color.BLUE}▸ {label}: {Color.RESET}").strip().replace(",", "")
            try:
                val = Decimal(raw)
                if (allow_zero and val >= 0) or (not allow_zero and val > 0):
                    return val.quantize(Decimal("0.01"))
                print(f"{Color.RED}  Please enter a valid positive number.{Color.RESET}")
            except InvalidOperation:
                print(f"{Color.RED}  Invalid numeric value.{Color.RESET}")

    @staticmethod
    def prompt_date(label: str) -> str:
        while True:
            raw = input(f"{Color.BLUE}▸ {label} (YYYY-MM-DD): {Color.RESET}").strip()
            try:
                datetime.date.fromisoformat(raw)
                return raw
            except ValueError:
                print(f"{Color.RED}  Invalid date format. Example: 1998-05-21{Color.RESET}")

    def create_user(self) -> None:
        self.header("Create New User")
        name = self.prompt("First name")
        family_name = self.prompt("Family name")
        father_name = self.prompt("Father's name")
        birth_date = self.prompt_date("Birth date")
        city = self.prompt("City")
        mobile = self.prompt("Mobile number")
        landline = self.prompt("Landline number (optional)", required=False) or "-"
        national_code = self.prompt("National code")

        user = User(
            name=name,
            family_name=family_name,
            father_name=father_name,
            birth_date=birth_date,
            city=city,
            mobile_number=mobile,
            national_code=national_code,
            landline_number=landline,
        )
        created = self.db.create_user(user)
        self.success(
            f"User '{created.name} {created.family_name}' created! Your User ID is: {created.id}"
        )

    def login_user(self) -> None:
        self.header("User Login")
        raw_id = self.prompt("User ID")
        if not raw_id.isdigit():
            self.error("User ID must be a number.")
            return
        national_code = self.prompt("National code")
        user = self.db.authenticate_user(int(raw_id), national_code)
        if user:
            self.active_user = user
            self.success(f"Welcome back, {user.name} {user.family_name}!")
        else:
            self.error("Invalid User ID or National code.")

    def login_admin(self) -> None:
        self.header("Admin Login")
        username = self.prompt("Username")
        password = self.prompt("Password")
        admin = self.db.authenticate_admin(username, password)
        if admin:
            self.active_admin = admin
            self.success(f"Welcome, Admin ({admin.username})!")
        else:
            self.error("Invalid admin credentials.")

    def show_user_info(self) -> None:
        assert self.active_user is not None
        assert self.active_user.id is not None
        u = self.active_user
        accounts = self.db.get_user_accounts(u.id)

        self.header("User Profile")
        print(f"  User ID        : {u.id}")
        print(f"  Full Name      : {u.name} {u.family_name}")
        print(f"  Father's Name  : {u.father_name}")
        print(f"  Birth Date     : {u.birth_date}")
        print(f"  City           : {u.city}")
        print(f"  Mobile         : {u.mobile_number}")
        print(f"  Landline       : {u.landline_number}")
        print(f"  National Code  : {u.national_code}")

        print(f"\n  {Color.BOLD}Accounts ({len(accounts)}):{Color.RESET}")
        if not accounts:
            self.info("  No accounts opened yet.")
            return

        print(f"  {'Account No.':<16} {'Type':<15} {'Balance':>16}   {'Opened'}")
        print(f"  {'-' * 62}")
        for acc in accounts:
            print(
                f"  {acc.number:<16} {acc.type_label:<15} {format_money(acc.balance):>16}   {acc.opening_date}"
            )

    def create_account(self) -> None:
        assert self.active_user is not None
        assert self.active_user.id is not None
        self.header("Open New Account")
        number = self.prompt("Account number")
        balance = self.prompt_decimal("Initial balance", allow_zero=True)
        acc_type = self.prompt("Account type [C=Current, S=Savings, Q=QarzolHasaneh]").upper()

        cls_map = {
            "C": CurrentAccount,
            "S": SavingsAccount,
            "Q": QarzolHasanehAccount,
        }
        if acc_type not in cls_map:
            raise ValueError("Invalid account type. Choose C, S, or Q.")

        account = cls_map[acc_type](number=number, balance=balance, user_id=self.active_user.id)
        self.db.create_account(account)
        self.success(f"{account.type_label} account '{account.number}' created successfully.")

    def delete_account(self) -> None:
        assert self.active_user is not None
        assert self.active_user.id is not None
        self.header("Delete Account")
        number = self.prompt("Account number to delete")
        if self.db.delete_account(self.active_user.id, number):
            self.success(f"Account '{number}' deleted successfully.")
        else:
            self.error("Account not found.")

    def show_account_info(self) -> None:
        assert self.active_user is not None
        assert self.active_user.id is not None
        self.header("Account Details")
        number = self.prompt("Account number")
        acc = self.db.get_user_account(self.active_user.id, number)
        if not acc:
            self.error("Account not found.")
            return

        print(f"  Account Number : {acc.number}")
        print(f"  Type           : {acc.type_label}")
        print(f"  Balance        : {format_money(acc.balance)}")
        print(f"  Opening Date   : {acc.opening_date}")
        if isinstance(acc, CurrentAccount):
            print(f"  Max Withdrawal : {format_money(acc.MAX_WITHDRAWAL)}")
        elif isinstance(acc, SavingsAccount):
            print(f"  Annual Rate    : {acc.INTEREST_RATE * 100:.0f}%")
            print(f"  Est. Monthly   : {format_money(acc.calculate_monthly_interest())}")

    def deposit_to_account(self) -> None:
        assert self.active_user is not None
        assert self.active_user.id is not None
        self.header("Deposit Funds")
        number = self.prompt("Account number")
        acc = self.db.get_user_account(self.active_user.id, number)
        if not acc:
            self.error("Account not found.")
            return

        amount = self.prompt_decimal("Deposit amount")
        description = self.prompt("Description", required=False) or "Cash deposit"
        tx = acc.deposit(amount, description)
        self.db.record_transaction(acc, tx)
        self.success(f"Deposit successful! New balance: {format_money(acc.balance)}")

    def withdraw_from_account(self) -> None:
        assert self.active_user is not None
        assert self.active_user.id is not None
        self.header("Withdraw Funds")
        number = self.prompt("Account number")
        acc = self.db.get_user_account(self.active_user.id, number)
        if not acc:
            self.error("Account not found.")
            return

        amount = self.prompt_decimal("Withdrawal amount")
        description = self.prompt("Description", required=False) or "Cash withdrawal"
        tx = acc.withdraw(amount, description)
        self.db.record_transaction(acc, tx)
        self.success(f"Withdrawal successful! New balance: {format_money(acc.balance)}")

    def show_transactions(self) -> None:
        assert self.active_user is not None
        assert self.active_user.id is not None
        self.header("Transaction History")
        number = self.prompt("Account number")
        acc = self.db.get_user_account(self.active_user.id, number)
        if not acc:
            self.error("Account not found.")
            return

        txs = self.db.get_account_transactions(acc.number)
        print(f"  Account: {acc.number} ({acc.type_label}) | Balance: {format_money(acc.balance)}")
        if not txs:
            self.info("  No transactions recorded for this account.")
            return

        print(f"\n  {'Date':<12} {'Time':<10} {'Type':<12} {'Amount':>15}   {'Description'}")
        print(f"  {'-' * 70}")
        for tx in txs:
            color = Color.GREEN if tx.tx_type == "DEPOSIT" else Color.RED
            sign = "+" if tx.tx_type == "DEPOSIT" else "-"
            print(
                f"  {tx.date:<12} {tx.time:<10} {color}{tx.tx_type:<12}{Color.RESET} "
                f"{color}{sign}{format_money(tx.amount):>14}{Color.RESET}   {tx.description}"
            )

    def change_user_info(self) -> None:
        assert self.active_user is not None
        assert self.active_user.id is not None
        self.header("Update Profile Info")
        fields = {
            "1": ("name", "New first name"),
            "2": ("family_name", "New family name"),
            "3": ("father_name", "New father's name"),
            "4": ("birth_date", "New birth date"),
            "5": ("city", "New city"),
            "6": ("mobile_number", "New mobile number"),
            "7": ("landline_number", "New landline number"),
        }
        for key, (_, label) in fields.items():
            print(f"  {key}. {label.replace('New ', '').capitalize()}")

        choice = self.prompt("Choose a field")
        if choice not in fields:
            self.error("Invalid option.")
            return

        field_name, label = fields[choice]
        if field_name == "birth_date":
            new_value = self.prompt_date(label)
        elif field_name == "landline_number":
            new_value = self.prompt(f"{label} (optional)", required=False) or "-"
        else:
            new_value = self.prompt(label)

        self.db.update_user_field(self.active_user.id, field_name, new_value)
        setattr(self.active_user, field_name, new_value)
        self.success(f"{field_name.replace('_', ' ').capitalize()} updated successfully.")

    def show_bank_dashboard(self) -> None:
        summary = self.db.get_bank_summary()
        self.header("Bank Overview Dashboard")
        print(f"  Total Users      : {summary['user_count']}")
        print(f"  Total Accounts   : {summary['account_count']}")
        print(
            f"    - Current      : {summary['by_type']['C']}\n"
            f"    - Savings      : {summary['by_type']['S']}\n"
            f"    - QarzolHasaneh: {summary['by_type']['Q']}"
        )
        print(f"  Total Liquidity  : {Color.GREEN}{format_money(summary['total_balance'])}{Color.RESET}")

        if summary["users_overview"]:
            print(f"\n  {'ID':<6} {'Full Name':<26} {'National Code':<16} {'Accounts'}")
            print(f"  {'-' * 60}")
            for row in summary["users_overview"]:
                full_name = f"{row['name']} {row['family_name']}"
                print(
                    f"  {row['id']:<6} {full_name:<26} {row['national_code']:<16} {row['account_count']}"
                )

    def run(self) -> None:
        try:
            while True:
                try:
                    if self.active_admin:
                        self.header(f"Admin Panel — {self.active_admin.username}")
                        print("  1. Admin Info")
                        print("  2. Bank Dashboard")
                        print("  3. Logout")
                        choice = self.prompt("Select option")
                        if choice == "1":
                            self.info(
                                f"Admin ID: {self.active_admin.id} | Username: {self.active_admin.username}"
                            )
                        elif choice == "2":
                            self.show_bank_dashboard()
                        elif choice == "3":
                            self.success("Logged out from Admin panel.")
                            self.active_admin = None
                        else:
                            self.error("Invalid option.")

                    elif self.active_user:
                        self.header(f"User Panel — {self.active_user.name} {self.active_user.family_name}")
                        print("  1. Profile & Accounts")
                        print("  2. Open New Account")
                        print("  3. Delete Account")
                        print("  4. Account Details")
                        print("  5. Deposit")
                        print("  6. Withdraw")
                        print("  7. Transaction History")
                        print("  8. Update Profile Info")
                        print("  9. Logout")
                        choice = self.prompt("Select option")

                        actions = {
                            "1": self.show_user_info,
                            "2": self.create_account,
                            "3": self.delete_account,
                            "4": self.show_account_info,
                            "5": self.deposit_to_account,
                            "6": self.withdraw_from_account,
                            "7": self.show_transactions,
                            "8": self.change_user_info,
                        }
                        if choice in actions:
                            actions[choice]()
                        elif choice == "9":
                            self.success(f"Goodbye, {self.active_user.name}!")
                            self.active_user = None
                        else:
                            self.error("Invalid option.")

                    else:
                        self.header("Bank Management System")
                        print("  1. Create New User")
                        print("  2. User Login")
                        print("  3. Admin Login")
                        print("  4. Exit")
                        choice = self.prompt("Select option")
                        if choice == "1":
                            self.create_user()
                        elif choice == "2":
                            self.login_user()
                        elif choice == "3":
                            self.login_admin()
                        elif choice == "4":
                            self.success("Goodbye!")
                            break
                        else:
                            self.error("Invalid option.")

                except ValueError as err:
                    self.error(str(err))
                except sqlite3.Error as err:
                    self.error(f"Database error: {err}")
        except KeyboardInterrupt:
            print("\n")
            self.info("Program terminated by user.")
        finally:
            self.db.close()


if __name__ == "__main__":
    BankApp().run()
