# Payconiq QR Generator

This project can now be imported as a Python package from another project.

## Install locally

From this project folder, run:

```bash
pip install -e .
```

## Usage

```python
from wero_qr import WeroConfig, WeroQR

config = WeroConfig(storeId="12345")
qr = WeroQR(config)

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
from wero_qr import generate_wero_qr

generate_wero_qr(
    storeId="12345"
    amount_cents=1234,
    reference="invoice-001",
    description="Test payment",
    filename="qr.png",
)
```
