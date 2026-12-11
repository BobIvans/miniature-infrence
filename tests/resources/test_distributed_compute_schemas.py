import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCHEMAS = ROOT / "schemas"


def load(name):
    return json.loads((SCHEMAS / name).read_text(encoding="utf-8"))


class DistributedComputeSchemaTests(unittest.TestCase):
    def test_new_schemas_are_valid_json_schema_documents(self):
        names = [
            "compute_node_capability.schema.json",
            "resource_pool_snapshot.schema.json",
            "resource_vector_reservation.schema.json",
            "resource_contribution_offer_v2.schema.json",
        ]
        ids = []
        for name in names:
            schema = load(name)
            self.assertEqual(schema["$schema"], "https://json-schema.org/draft/2020-12/schema")
            self.assertTrue(schema["$id"].startswith("https://miniature-infrence.local/schemas/"))
            self.assertEqual(schema["type"], "object")
            self.assertFalse(schema["additionalProperties"])
            ids.append(schema["$id"])
        self.assertEqual(len(ids), len(set(ids)))

    def test_node_capability_distinguishes_self_reported_benchmarked_and_attested(self):
        schema = load("compute_node_capability.schema.json")
        self.assertIn("trust_level", schema["required"])
        self.assertIn(
            "SELF_REPORTED",
            schema["properties"]["trust_level"]["enum"],
        )
        self.assertIn("BENCHMARKED", schema["properties"]["trust_level"]["enum"])
        self.assertIn("DEVICE_ATTESTED", schema["properties"]["trust_level"]["enum"])
        self.assertIn("QUARANTINED", schema["properties"]["trust_level"]["enum"])

    def test_pool_snapshot_cannot_claim_a_shared_memory_address_space(self):
        schema = load("resource_pool_snapshot.schema.json")
        self.assertEqual(
            schema["properties"]["aggregation_semantics"]["const"],
            "AGGREGATE_CAPACITY_IS_NOT_SHARED_ADDRESS_SPACE",
        )
        self.assertIn("HOST_RAM_BYTES", schema["properties"]["resource_groups"]["items"]["properties"]["resource_kind"]["enum"])

    def test_resource_vector_reservation_uses_typed_quantity_and_unit(self):
        schema = load("resource_vector_reservation.schema.json")
        item = schema["properties"]["resource_vector"]["items"]
        self.assertEqual(set(item["required"]), {"resource_kind", "quantity", "unit"})
        self.assertNotIn("resource_bytes", item["properties"])
        self.assertIn("GPU_COMPUTE_PERCENT", item["properties"]["resource_kind"]["enum"])
        self.assertIn("NETWORK_EGRESS_BPS", item["properties"]["resource_kind"]["enum"])

    def test_resource_units_are_bound_to_resource_kind(self):
        for name in ("resource_vector_reservation.schema.json", "resource_contribution_offer_v2.schema.json"):
            schema = load(name)
            item = schema["properties"]["resource_vector"]["items"]
            enum = set(item["properties"]["resource_kind"]["enum"])
            constraints = {
                rule["if"]["properties"]["resource_kind"]["const"]:
                rule["then"]["properties"]["unit"]["const"]
                for rule in item["allOf"]
            }
            self.assertEqual(enum, set(constraints))
        schema = load("resource_vector_reservation.schema.json")
        mapping = {
            rule["if"]["properties"]["resource_kind"]["const"]:
            rule["then"]["properties"]["unit"]["const"]
            for rule in schema["properties"]["resource_vector"]["items"]["allOf"]
        }
        self.assertEqual(mapping["HOST_RAM_BYTES"], "bytes")
        self.assertEqual(mapping["CPU_CORES"], "cores")
        self.assertEqual(mapping["GPU_COMPUTE_PERCENT"], "percent")
        self.assertEqual(mapping["NETWORK_EGRESS_BPS"], "bytes_per_second")

    def test_v2_offer_has_strict_typed_policy_objects_and_no_unrestricted_egress(self):
        schema = load("resource_contribution_offer_v2.schema.json")
        props = schema["properties"]
        self.assertFalse(props["schedule"]["additionalProperties"])
        self.assertFalse(props["network_policy"]["additionalProperties"])
        self.assertFalse(props["compensation"]["additionalProperties"])
        network = props["network_policy"]["properties"]
        self.assertEqual(
            network["mode"]["enum"],
            ["NONE", "ALLOWLISTED_FIRST_PARTY", "USER_DIRECTED_TASK"],
        )
        self.assertIn("max_egress_bytes_per_day", network)
        self.assertIn("owner_preemption", props["schedule"]["properties"])


if __name__ == "__main__":
    unittest.main()
