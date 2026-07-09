# Payconiq QR Generator

This project can now be imported as a Python package from another project.

## Install locally

From this project folder, run:

```bash
pip install -e .
```

## Usage

```python
from payconiq_qr import PayconiqConfig, PayconiqQR

config = PayconiqConfig(merchant_token="your-merchant-token")
qr = PayconiqQR(config)

path = qr.create_qr(
    amount_cents=1234,
    reference="invoice-001",
    description="Test payment",
    filename="qr.png",
)

print(path)
```

You can also use the convenience function:

```python
from payconiq_qr import generate_payconiq_qr

generate_payconiq_qr(
    amount_cents=1234,
    reference="invoice-001",
    description="Test payment",
    filename="qr.png",
)
```
