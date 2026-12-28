import sys
import traceback
from pathlib import Path
from unittest.mock import MagicMock

import pytest
import requests

sys.path.append(str(Path(__file__).parent.parent / ".github" / "scripts"))

import mouser_api  # noqa: E402


def test_http_error_never_exposes_api_key(monkeypatch):
    monkeypatch.setattr(mouser_api.time, "sleep", lambda _: None)
    client = mouser_api.MouserAPIClient("SECRETKEY")
    response = requests.Response()
    response.status_code = 404
    response.url = "https://api.mouser.com/x?apiKey=SECRETKEY"
    client.session.post = MagicMock(return_value=response)

    with pytest.raises(mouser_api.MouserAPIError, match="HTTP 404") as exc:
        client._make_request("https://api.mouser.com/x", {})
    # The whole traceback, because it would also show a chained requests error with the URL
    assert "SECRETKEY" not in "".join(traceback.format_exception(exc.value))
