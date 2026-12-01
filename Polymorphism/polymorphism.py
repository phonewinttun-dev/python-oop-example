class PaymentMethod:
    def pay(self, amount):
        def process_payment(self, amount):
            pass


class KPay(PaymentMethod):
    def pay(self, amount):
        print(f"Paid {amount} MMK using KPay.")


class WavePay(PaymentMethod):
    def pay(self, amount):
        print(f"Paid {amount} MMK using Wave Money.")


class AyaPay(PaymentMethod):
    def pay(self, amount):
        print(f"Paid {amount} MMK using Aya Pay.")


class CBPay(PaymentMethod):
    def pay(self, amount):
        print(f"Paid {amount} MMK using CB Pay.")


def process_payment(payment_method, amount):
    payment_method.pay(amount)


if __name__ == "__main__":
    print("--- System with Polymorphism ---")

    kpay = KPay()
    wave = WavePay()
    aya = AyaPay()
    cb = CBPay()

    process_payment(kpay, 5000)
    process_payment(wave, 10000)
    process_payment(aya, 15000)
    process_payment(cb, 20000)
