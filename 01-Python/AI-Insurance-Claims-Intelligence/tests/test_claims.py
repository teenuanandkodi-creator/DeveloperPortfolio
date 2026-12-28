
import pandas as pd
from unittest.mock import patch

from backend.main import load_claims


def test_load_claims_returns_dataframe():
    """Check that the function returns a Pandas DataFrame."""

    claims = load_claims()

    assert isinstance(claims, pd.DataFrame)
    assert not claims.empty


def test_load_claims_has_required_columns():
    """Check that the dataset contains the required columns."""

    claims = load_claims()

    required_columns = [
        "insurance_type",
        "expected_category",
        "claim_amount"
    ]

    for column in required_columns:
        assert column in claims.columns


def test_load_claims_returns_none_when_file_missing():
    """Check that missing datasets are handled gracefully."""

    with patch("backend.main.pd.read_csv", side_effect=FileNotFoundError):
        claims = load_claims()

    assert claims is None


def test_claim_amounts_are_positive():
    """Check that all claim amounts are greater than zero."""

    claims = load_claims()

    assert (claims["claim_amount"] > 0).all()
