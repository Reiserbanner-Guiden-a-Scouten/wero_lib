from setuptools import setup, find_packages

setup(
    name="payconiq-qr-generator",
    version="0.1.0",
    description="Reusable Payconiq QR code generator package",
    packages=find_packages(),
    install_requires=["requests"],
)
