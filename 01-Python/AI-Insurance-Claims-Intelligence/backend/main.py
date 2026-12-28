
import pandas as pd

DATASET_PATH = "data/sample_claims.csv"


def load_claims():

    try:
        claims = pd.read_csv(DATASET_PATH)

        print("\nAI Insurance Claims Intelligence System")
        print("----------------------------------------")

        print(f"Total claims: {len(claims)}")

        print("\nInsurance types:")
        print(claims["insurance_type"].value_counts())

        print("\nClaim categories:")
        print(claims["expected_category"].value_counts())

        print("\nAverage claim amount:")
        print(round(claims["claim_amount"].mean(), 2))

        return claims

    except FileNotFoundError:
        print("Error: Claims dataset not found.")
        return None


if __name__ == "__main__":
    load_claims()
