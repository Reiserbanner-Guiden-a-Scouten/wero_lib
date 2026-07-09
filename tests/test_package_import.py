from payconiq_qr import PayconiqConfig, PayconiqQR, generate_payconiq_qr


def test_package_exports_and_builds_urls():
    config = PayconiqConfig(merchant_token="test-token")
    qr = PayconiqQR(config)

    deeplink = qr.build_deeplink(1234, "ref-1", "demo")
    assert "test-token" in deeplink
    assert "A=1234" in deeplink

    qr_url = qr.build_qr_url(deeplink)
    assert qr_url.startswith("https://portal.payconiq.com/qrcode")
    assert "c=" in qr_url

    output_path = generate_payconiq_qr(1234, "ref-1", "demo", "test-output.png")
    assert output_path == "test-output.png"
