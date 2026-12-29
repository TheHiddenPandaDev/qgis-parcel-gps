from __future__ import annotations

import pytest

from parcel_gps.core.countries import (
    COORDINATES_ONLY,
    COUNTRY_CODES,
    FULL_COUNTRY_COUNT,
    REFERENCE_COUNTRY_CODES,
    country_label,
    normalize_country,
    supports_reference,
)
from parcel_gps.core.transport import HttpResponse


def test_http_response_header_missing():
    assert HttpResponse(200).header("X") is None


def test_full_country_count_is_25():
    assert FULL_COUNTRY_COUNT == 25
    assert len(COUNTRY_CODES) == 29
    assert len(REFERENCE_COUNTRY_CODES) == 28
    assert COORDINATES_ONLY.isdisjoint(REFERENCE_COUNTRY_CODES)


@pytest.mark.parametrize(
    "value,expected",
    [
        (None, None),
        ("", None),
        (" es ", "ES"),
        ("GB", "UK"),
        ("el", "GR"),
        ("US", None),
        ("CH", None),
        ("LI", None),
        (7, None),
    ],
)
def test_normalize_country(value, expected):
    assert normalize_country(value) == expected


def test_supports_reference_and_labels():
    assert supports_reference(None)
    assert supports_reference("ES")
    assert supports_reference("HR")
    assert not supports_reference("UK")
    assert country_label("NA") == "Spain - Navarre"
    assert country_label("ZZ") == "ZZ"
    assert country_label(None) == ""
