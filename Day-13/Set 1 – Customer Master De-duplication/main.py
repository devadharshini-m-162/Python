import sys

from customer_models import Customer, EmailNotifier, FrozenCustomer, Notifier, SmsNotifier, TupleCustomer


def mask_phone(phone: str) -> str:
    clean_phone: str = phone.strip().replace(" ", "")
    return f"{'*' * (len(clean_phone) - 4)}{clean_phone[-4:]}"


def send_notification(notifier: Notifier, message: str) -> None:
    notifier.send(message)


records: list[Customer] = [
    Customer("Anita Rao", " ANITA.RAO@Example.COM ", "98765 43210"),
    Customer("Anita R.", "anita.rao@example.com", "9876543210"),
    Customer.from_csv_line("Bala Kumar, BALA.KUMAR@example.com, 91234 56789"),
    Customer.from_csv_line("Charan Das, charan.das@example.com, 99887 76655"),
]
unique_customers: set[Customer] = set(records)

print(f"{'DUPLICATE REMOVAL':^70}")
print(f"Records received: {len(records)}")
print(f"Unique customers: {len(unique_customers)}")
for customer in sorted(unique_customers, key=lambda item: item.email):
    print(f"{customer}")

raw_name: str = "  ANITA   RAO  "
stripped_name: str = raw_name.strip()
normalised_name: str = stripped_name.casefold()
name_parts: list[str] = stripped_name.split()
phone: str = records[0].phone
masked_phone: str = mask_phone(phone)

print(f"\n{'STRING CLEANING':^70}")
print(f"Original name: {raw_name!r}")
print(f"After strip: {stripped_name!r}")
print(f"After case-normalise: {normalised_name!r}")
print(f"Split name: {name_parts}")
print(f"Masked phone: {masked_phone}")

first_text: str = "customer"
second_text: str = first_text.upper()
interned_one: str = "crm"
interned_two: str = "crm"

print(f"Original string id: {id(first_text)}")
print(f"New string id after upper(): {id(second_text)}")
print(f"Strings are immutable: {first_text!r} stayed unchanged.")
print(f"Interned literal ids: {id(interned_one)} and {id(interned_two)}")

frozen_customer: FrozenCustomer = FrozenCustomer("Divya", "divya@example.com", "9000000000")
tuple_customer: TupleCustomer = TupleCustomer("Esha", "esha@example.com", "9111111111")
normal_customer: Customer = Customer("Farhan", "farhan@example.com", "9222222222")

print(f"\n{'VALUE OBJECT COMPARISON':^70}")
print(f"Customer mutable: {normal_customer.full_name}")
normal_customer.full_name = "Farhan Ali"
print(f"Customer after change: {normal_customer.full_name}")
print(f"Frozen dataclass: {frozen_customer}")
print(f"NamedTuple default index access: {tuple_customer[0]}")
print(f"Approximate Customer size: {sys.getsizeof(normal_customer)} bytes")
print(f"Approximate frozen dataclass size: {sys.getsizeof(frozen_customer)} bytes")
print(f"Approximate NamedTuple size: {sys.getsizeof(tuple_customer)} bytes")

try:
    frozen_customer.full_name = "Changed"
except Exception as error:
    print(f"Frozen dataclass change blocked: {type(error).__name__}")

try:
    tuple_customer.full_name = "Changed"
except AttributeError as error:
    print(f"NamedTuple change blocked: {type(error).__name__}")

email_notifier: EmailNotifier = EmailNotifier()
sms_notifier: SmsNotifier = SmsNotifier()

print(f"\n{'PROTOCOL NOTIFIERS':^70}")
send_notification(email_notifier, "Customer import completed")
send_notification(sms_notifier, "Customer import completed")
print(f"Valid email check: {Customer.is_valid_email('test@example.com')}")
print(f"Invalid email check: {Customer.is_valid_email('invalid-email')}")
