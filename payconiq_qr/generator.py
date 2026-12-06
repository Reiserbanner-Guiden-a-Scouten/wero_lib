"""Utilities for generating Payconiq QR codes as a reusable package."""

from __future__ import annotations

import urllib.parse
from dataclasses import dataclass
from pathlib import Path
from typing import Optional

import requests

WERO_QR_BASE = "https://wero-qr.buckaroo.io/invoice?storeId={storeId}&amount={amount}&reference={reference}&description={description}&variant={variant}"

@dataclass
class WeroConfig:
    variant: str = "card"
class WeroQR:
    def __init__(self, config: WeroConfig):
            self.config = config

    def download_qr(self, qr_url: str, filename: str, timeout: float = 10.0) -> str:
        """Download and save the QR image to disk."""
        response = requests.get(qr_url, timeout=timeout)
        response.raise_for_status()

        output_path = Path(filename)
        output_path.write_bytes(response.content)
        return str(output_path)
     
    def create_code(self, filename: str, storeId: str, amount: int, reference:str, description:str, variant:str):
        qr_link = WERO_QR_BASE.format(storeId=storeId, amount=amount, reference=reference, description=description, variant=variant)
        return self.download_qr(qr_link, filename)

def generate_wero_qr(
    storeId: str,
    amount: int,
    reference: str,
    description: str,
    filename: str,
    variant: Optional[str] = "card",
) -> str:
    """Convenience function to generate a QR code from another project."""
    config = WeroConfig(variant=variant or "card")
    wero = WeroQR(config)
    return wero.create_code(
        filename=filename,
        storeId=storeId,
        amount=amount,
        reference=reference,
        description=description,
        variant=variant or "card",
    )


def main():
    print("Generating Wero QR code...")
    generate_wero_qr(
    storeId="",
    amount=1000,
    reference="your_reference",
    description="your_description",
    filename="your_filename.png"
)