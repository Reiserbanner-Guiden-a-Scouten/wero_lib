"""Compatibility wrapper for the package-based Payconiq QR generator."""

from payconiq_qr import PayconiqConfig, PayconiqQR, generate_payconiq_qr

__all__ = ["PayconiqConfig", "PayconiqQR", "generate_payconiq_qr"]


if __name__ == "__main__":
    file = generate_payconiq_qr(
        amount_cents=4321,
        reference="test23",
        description="test 123",
        filename="Cot26_test.png",
        merchant_token= "",
    )
    print("QR-Code gespeichert als:", file)
