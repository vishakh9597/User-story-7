import unittest
import pandas as pd
import os
from data_mapping import map_data


class TestMapData(unittest.TestCase):

    def setUp(self):
        # RAW CSV
        raw_data = pd.DataFrame({
            "lookup_key": ["101", "102", "103", "101", None]
        })
        raw_data.to_csv("test_raw.csv", index=False)

        # REFERENCE EXCEL
        reference_data = pd.DataFrame({
            "lookup_key": ["101", "102", "104"],
            "name": ["Alice", "Bob", "Charlie"],
            "department": ["IT", "HR", "Finance"]
        })
        reference_data.to_excel("test_reference.xlsx", index=False)

    def test_matching_rows(self):
        result = map_data(
            "test_raw.csv",
            "test_reference.xlsx",
            "lookup_key",
            "lookup_key",
            "test_output.csv"
        )
        self.assertEqual(len(result), 2)

    def test_no_duplicates(self):
        result = map_data(
            "test_raw.csv",
            "test_reference.xlsx",
            "lookup_key",
            "lookup_key",
            "test_output.csv"
        )
        self.assertEqual(result["lookup_key"].value_counts().get("101", 0), 1)

    def test_missing_column(self):
        bad_raw = pd.DataFrame({"wrong_column": ["101"]})
        bad_raw.to_csv("bad_raw.csv", index=False)

        with self.assertRaises(ValueError):
            map_data(
                "bad_raw.csv",
                "test_reference.xlsx",
                "lookup_key",
                "lookup_key",
                "test_output.csv"
            )

    def tearDown(self):
        files = [
            "test_raw.csv",
            "test_reference.xlsx",
            "test_output.csv",
            "bad_raw.csv"
        ]
        for f in files:
            if os.path.exists(f):
                os.remove(f)


if __name__ == "__main__":
    unittest.main()