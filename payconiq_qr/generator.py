"""Utilities for generating Payconiq QR codes as a reusable package."""

from __future__ import annotations

import urllib.parse
from dataclasses import dataclass
from pathlib import Path
from typing import Optional

import requests

PAYCONIQ_QR_BASE = "https://portal.payconiq.com/qrcode"
PAYCONIQ_DEEPLINK_BASE = "https://payconiq.com/t/1"


@dataclass
class PayconiqConfig:
    merchant_token: str
    default_currency: str = "EUR"
    default_qr_size: str = "S"
    default_qr_format: str = "PNG"
    default_qr_color: str = "magenta"


class PayconiqQR:
    def __init__(self, config: PayconiqConfig):
        self.config = config

    def build_deeplink(self, amount_cents: int, reference: str, description: str) -> str:
        """Build the Payconiq deeplink URL."""
        base = f"{PAYCONIQ_DEEPLINK_BASE}/{self.config.merchant_token}"
        params = {
            "A": str(amount_cents),
            "R": reference,
            "D": description,
        }
        return base + "?" + urllib.parse.urlencode(params)

    def build_qr_url(
        self,
        deeplink_url: str,
        size: Optional[str] = None,
        fmt: Optional[str] = None,
        color: Optional[str] = None,
    ) -> str:
        """Build the QR code image URL."""
        size = size or self.config.default_qr_size
        fmt = fmt or self.config.default_qr_format
        color = color or self.config.default_qr_color

        params = {
            "f": fmt,
            "s": size,
            "c": deeplink_url,
            "cl": color,
        }
        return PAYCONIQ_QR_BASE + "?" + urllib.parse.urlencode(params)

    def download_qr(self, qr_url: str, filename: str, timeout: float = 10.0) -> str:
        """Download and save the QR image to disk."""
        response = requests.get(qr_url, timeout=timeout)
        response.raise_for_status()

        output_path = Path(filename)
        output_path.write_bytes(response.content)
        return str(output_path)

    def create_qr(
        self,
        amount_cents: int,
        reference: str,
        description: str,
        filename: str,
        size: Optional[str] = None,
        fmt: Optional[str] = None,
        color: Optional[str] = None,
    ) -> str:
        """Create a QR code image in one call."""
        deeplink = self.build_deeplink(amount_cents, reference, description)
        qr_url = self.build_qr_url(deeplink, size=size, fmt=fmt, color=color)
        return self.download_qr(qr_url, filename)


def generate_payconiq_qr(
    amount_cents: int,
    reference: str,
    description: str,
    filename: str,
    merchant_token: str,
    size: Optional[str] = "S",
    fmt: Optional[str] = "PNG",
    color: Optional[str] = "magenta",
) -> str:
    """Convenience function to generate a QR code from another project."""
    config = PayconiqConfig(
        merchant_token=merchant_token,
        default_qr_size=size or "S",
        default_qr_format=fmt or "PNG",
        default_qr_color=color or "magenta",
    )
    payconiq = PayconiqQR(config)
    desc = description if len(description) > 35 else description[:35]

    return payconiq.create_qr(
        amount_cents=amount_cents,
        reference=reference,
        description=desc,
        filename=filename,
        size=size,
        fmt=fmt,
        color=color,
    )
