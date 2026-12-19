import unittest
from pathlib import Path
import yaml


class TestManifests(unittest.TestCase):
    def test_fleet_yaml_valid(self) -> None:
        data = yaml.safe_load(Path("deploy/fleet.yaml").read_text(encoding="utf-8"))
        self.assertTrue(data["helm"]["takeOwnership"])

    def test_ha_statefulset_and_pdb(self) -> None:
        docs = [d for d in yaml.safe_load_all(Path("deploy/ha-deployment.yaml").read_text(encoding="utf-8")) if d]
        self.assertEqual(len(docs), 2)
        svc, sts = docs[0], docs[1]
        self.assertEqual(svc["kind"], "Service")
        self.assertEqual(svc["spec"]["clusterIP"], "None")
        self.assertEqual(sts["kind"], "StatefulSet")
        self.assertEqual(sts["spec"]["serviceName"], "ha-service")
        self.assertIn("volumeClaimTemplates", sts["spec"])
        pod_spec = sts["spec"]["template"]["spec"]
        self.assertIn("topologySpreadConstraints", pod_spec)
        self.assertIn("affinity", pod_spec)
        self.assertTrue(pod_spec["securityContext"]["runAsNonRoot"])
        c = pod_spec["containers"][0]
        self.assertFalse(c["securityContext"]["allowPrivilegeEscalation"])
        self.assertIn("ALL", c["securityContext"]["capabilities"]["drop"])
        self.assertIn("cpu", c["resources"]["limits"])
        self.assertIn("memory", c["resources"]["limits"])
        self.assertIn("livenessProbe", c)
        self.assertIn("readinessProbe", c)
        pdb = yaml.safe_load(Path("deploy/pdb.yaml").read_text(encoding="utf-8"))
        self.assertEqual(pdb["spec"]["minAvailable"], 1)
        kust = yaml.safe_load(Path("deploy/kustomization.yaml").read_text(encoding="utf-8"))
        self.assertIn("pdb.yaml", kust["resources"])

    def test_no_rwo_deployment_antipattern(self) -> None:
        docs = [d for d in yaml.safe_load_all(Path("deploy/ha-deployment.yaml").read_text(encoding="utf-8")) if d]
        for d in docs:
            if d["kind"] == "Deployment" and d["spec"].get("replicas", 1) > 1:
                vols = d["spec"]["template"]["spec"].get("volumes", [])
                self.assertFalse(any("persistentVolumeClaim" in v for v in vols))


if __name__ == "__main__":
    unittest.main()
