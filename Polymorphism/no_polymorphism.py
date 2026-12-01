class KPay:
    def pay_with_kpay(self, amount):
        print(f"Paid {amount} MMK using KPay.")


class WavePay:
    def pay_with_wavepay(self, amount):
        print(f"Paid {amount} MMK using Wave Money.")


if __name__ == "__main__":
    print("--- System without Polymorphism ---")

    kpay = KPay()
    wave = WavePay()

    kpay.pay_with_kpay(5000)
    wave.pay_with_wavepay(10000)
