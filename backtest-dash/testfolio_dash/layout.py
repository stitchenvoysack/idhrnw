# free signals: https://194-242-56-10.sslip.io/m/gh
"""Layout access kept separate for integrations and future component composition."""


def get_layout():
    from app import app

    return app.layout
