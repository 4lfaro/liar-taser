import ast
import csv
import json
import unittest
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
PCB_DIR = ROOT_DIR / "liar_taser_v2"

EXPECTED_PBMS = [
    "crown.pbm",
    "fox2.pbm",
    "skull.pbm",
    "shots1.pbm",
    "shots2.pbm",
    "shots3.pbm",
    "shots4.pbm",
    "shots5.pbm",
    "shots6.pbm",
]


class TestLiarTaserArtifacts(unittest.TestCase):
    """Pruebas de integridad para el firmware MicroPython, sprites PBM y PCB v2.0."""

    def test_required_files_exist(self):
        expected = [
            ROOT_DIR / "main.py",
            ROOT_DIR / "ssd1306.py",
            ROOT_DIR / "config.txt.example",
            ROOT_DIR / "skull.png",
            ROOT_DIR / "README.md",
            ROOT_DIR / "CHANGELOG.md",
            ROOT_DIR / "LICENSE",
            ROOT_DIR / ".gitignore",
        ]
        for path in expected:
            with self.subTest(file=path.name):
                self.assertTrue(path.is_file(), f"Falta archivo requerido: {path}")
                self.assertGreater(path.stat().st_size, 0, f"Archivo vacío: {path}")

    def test_python_files_parse_cleanly(self):
        for py_name in ("main.py", "ssd1306.py"):
            with self.subTest(file=py_name):
                source = (ROOT_DIR / py_name).read_text(encoding="utf-8")
                ast.parse(source)

    def test_pbm_sprites_are_valid_128x64_p4(self):
        for pbm_name in EXPECTED_PBMS:
            path = ROOT_DIR / pbm_name
            with self.subTest(file=pbm_name):
                self.assertTrue(path.is_file(), f"Falta sprite PBM: {pbm_name}")
                with path.open("rb") as handle:
                    magic = handle.readline().strip()
                    comment = handle.readline().strip()
                    dims = handle.readline().strip()
                    payload = handle.read()
                self.assertEqual(magic, b"P4", f"Cabecera PBM inesperada en {pbm_name}")
                self.assertTrue(comment.startswith(b"#"), f"Se esperaba línea de comentario en {pbm_name}")
                self.assertEqual(dims, b"128 64", f"Dimensiones inesperadas en {pbm_name}: {dims}")
                self.assertEqual(len(payload), (128 * 64) // 8, f"Tamaño de datos inválido en {pbm_name}")

    def test_skull_png_header_valid(self):
        png_bytes = (ROOT_DIR / "skull.png").read_bytes()
        self.assertTrue(png_bytes.startswith(b"\x89PNG\r\n\x1a\n"))

    def test_config_example_is_positive_integer(self):
        val = int((ROOT_DIR / "config.txt.example").read_text(encoding="utf-8").strip())
        self.assertGreater(val, 0)

    def test_pcb_v2_kicad_and_manufacturing_artifacts(self):
        expected_pcb = [
            PCB_DIR / "liar_taser_v2.kicad_pro",
            PCB_DIR / "liar_taser_v2.kicad_sch",
            PCB_DIR / "liar_taser_v2.kicad_pcb",
            PCB_DIR / "liar_taser_v2.net",
            PCB_DIR / "liar_taser_v2_connections.md",
            PCB_DIR / "fp-lib-table",
            PCB_DIR / "manufacturing" / "pos_all.csv",
            PCB_DIR / "manufacturing" / "liar_taser_v2.dsn",
            PCB_DIR / "manufacturing" / "gerbers" / "liar_taser_v2-B_Cu.gbl",
            PCB_DIR / "manufacturing" / "gerbers" / "liar_taser_v2-F_Cu.gtl",
            PCB_DIR / "manufacturing" / "gerbers" / "liar_taser_v2-F_Silkscreen.gto",
            PCB_DIR / "manufacturing" / "gerbers" / "liar_taser_v2-Edge_Cuts.gm1",
            PCB_DIR / "manufacturing" / "gerbers" / "liar_taser_v2.drl",
            PCB_DIR / "previews" / "liar_taser_v2_3d_iso_top.png",
            PCB_DIR / "previews" / "liar_taser_v2_3d_iso_bottom.png",
            PCB_DIR / "previews" / "liar_taser_v2_cnc_cam_map.png",
            PCB_DIR / "previews" / "liar_taser_v2_schematic.pdf",
            PCB_DIR / "previews" / "liar_taser_v2.step",
        ]
        for path in expected_pcb:
            with self.subTest(file=str(path.relative_to(ROOT_DIR))):
                self.assertTrue(path.is_file(), f"Falta archivo de PCB v2.0: {path}")
                self.assertGreater(path.stat().st_size, 0, f"Archivo vacío: {path}")

        pro_data = json.loads((PCB_DIR / "liar_taser_v2.kicad_pro").read_text(encoding="utf-8"))
        self.assertEqual(pro_data["meta"]["filename"], "liar_taser_v2.kicad_pro")

        drc_data = json.loads((PCB_DIR / "logs" / "drc_report.json").read_text(encoding="utf-8"))
        self.assertEqual(drc_data["violations"], [], "El reporte DRC contiene violaciones")
        self.assertEqual(drc_data["unconnected_items"], [], "El reporte DRC contiene redes sin conectar")

        with (PCB_DIR / "manufacturing" / "pos_all.csv").open(encoding="utf-8", newline="") as handle:
            refs = {row["Ref"] for row in csv.DictReader(handle)}
        required_refs = {"U1", "K1", "Q1", "D1", "D2", "D3", "C1", "R1", "R2", "J_PWR", "J_OLED", "J_BTNS", "J_RELAY"}
        self.assertTrue(required_refs.issubset(refs), f"Faltan referencias en pos_all.csv: {required_refs - refs}")

    def test_no_secret_files_or_local_paths_present(self):
        for name in (".env", ".env.local", "secrets.py"):
            with self.subTest(file=name):
                self.assertFalse((ROOT_DIR / name).exists())

        dsn_first_line = (PCB_DIR / "manufacturing" / "liar_taser_v2.dsn").read_text(encoding="utf-8").splitlines()[0]
        self.assertNotIn("/home/", dsn_first_line)


if __name__ == "__main__":
    unittest.main()
