import unittest
from pathlib import Path
import yaml


class TestManifests(unittest.TestCase):
    def test_fleet_yaml_valid(self) -> None:
        data = yaml.safe_load(Path("deploy/fleet.yaml").read_text(encoding="utf-8"))
        self.assertTrue(data["helm"]["takeOwnership"])

    def test_ha_deployment_and_pdb(self) -> None:
        docs = list(yaml.safe_load_all(Path("deploy/ha-deployment.yaml").read_text(encoding="utf-8")))
        self.assertEqual(len(docs), 2)
        pod_spec = docs[1]["spec"]["template"]["spec"]
        self.assertIn("topologySpreadConstraints", pod_spec)
        self.assertIn("affinity", pod_spec)
        pdb = yaml.safe_load(Path("deploy/pdb.yaml").read_text(encoding="utf-8"))
        self.assertEqual(pdb["spec"]["minAvailable"], 1)
        kust = yaml.safe_load(Path("deploy/kustomization.yaml").read_text(encoding="utf-8"))
        self.assertIn("pdb.yaml", kust["resources"])


if __name__ == "__main__":
    unittest.main()
