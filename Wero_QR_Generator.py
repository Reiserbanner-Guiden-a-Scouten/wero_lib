"""Compatibility wrapper for the package-based Wero QR generator."""

from wero_qr import WeroConfig, WeroQR, generate_wero_qr

__all__ = ["WeroConfig", "WeroQR", "generate_wero_qr"]


if __name__ == "__main__":
    file = generate_wero_qr(
        storeId="s_47Lw2L4x",
        amount=1000,
        reference="your_reference",
        description="your_description",
        filename="Cot26_test.png"
    )
    print("QR-Code gespeichert als:", file)
