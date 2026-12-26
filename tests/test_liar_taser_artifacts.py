import ast
import unittest
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent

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
    """Pruebas de integridad para el firmware MicroPython, sprites PBM y documentación."""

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

    def test_no_secret_files_present(self):
        for name in (".env", ".env.local", "secrets.py"):
            with self.subTest(file=name):
                self.assertFalse((ROOT_DIR / name).exists())


if __name__ == "__main__":
    unittest.main()
