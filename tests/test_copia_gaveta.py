import datetime as dt
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "kit"))
import copia_gaveta as cg  # noqa: E402


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        raiz = Path(self.tmp.name)
        self.origem = raiz / "meus-arquivos"
        self.hd = raiz / "hd"
        (self.origem / "fotos" / "2026").mkdir(parents=True)
        self.hd.mkdir()
        (self.origem / "contrato.pdf").write_bytes(b"%PDF contrato" * 100)
        (self.origem / "fotos" / "2026" / "praia.jpg").write_bytes(bytes(range(256)) * 50)
        (self.origem / "notas ç ã.txt").write_text("acentos funcionam", encoding="utf-8")

    def tearDown(self):
        self.tmp.cleanup()


class TestCopiar(Base):
    def test_copia_e_confere(self):
        r = cg.copiar(self.origem, self.hd, "docs", hoje=dt.date(2026, 12, 15))
        self.assertTrue(r["bom"])
        self.assertEqual(r["arquivos"], 3)
        self.assertEqual(r["ok"], 3)
        alvo = self.hd / "docs-2026-12-15"
        self.assertTrue((alvo / "fotos" / "2026" / "praia.jpg").is_file())
        self.assertTrue((alvo / cg.MANIFESTO).is_file())
        self.assertTrue((self.hd / cg.REGISTRO).is_file())

    def test_nao_apaga_copia_antiga(self):
        d = dt.date(2026, 12, 15)
        cg.copiar(self.origem, self.hd, "docs", hoje=d)
        r2 = cg.copiar(self.origem, self.hd, "docs", hoje=d)
        self.assertTrue(r2["copia"].endswith("docs-2026-12-15-2"))
        self.assertTrue((self.hd / "docs-2026-12-15" / "contrato.pdf").is_file())

    def test_simular_nao_grava(self):
        r = cg.copiar(self.origem, self.hd, "docs", simular=True)
        self.assertTrue(r["simulado"])
        self.assertEqual(list(self.hd.iterdir()), [])

    def test_destino_dentro_da_origem_recusa(self):
        dentro = self.origem / "hd-falso"
        dentro.mkdir()
        with self.assertRaises(SystemExit):
            cg.copiar(self.origem, dentro, "docs")

    def test_hd_desligado_recusa(self):
        with self.assertRaises(SystemExit):
            cg.copiar(self.origem, self.hd / "nao-existe", "docs")


class TestConferir(Base):
    def test_acha_arquivo_estragado_e_faltando(self):
        r = cg.copiar(self.origem, self.hd, "docs", hoje=dt.date(2026, 12, 15))
        alvo = Path(r["copia"])
        (alvo / "contrato.pdf").write_bytes(b"estragado")
        (alvo / "notas ç ã.txt").unlink()
        c = cg.conferir(alvo)
        self.assertEqual(c["ok"], 1)
        self.assertEqual(c["alterados"], ["contrato.pdf"])
        self.assertEqual(c["faltando"], ["notas ç ã.txt"])
        self.assertEqual(cg.main(["conferir", str(alvo)]), 1)

    def test_conferir_pasta_sem_manifesto(self):
        with self.assertRaises(SystemExit):
            cg.conferir(self.hd)


class TestSituacao(Base):
    def test_sem_copia(self):
        self.assertTrue(cg.situacao(self.hd, 30)["atrasada"])

    def test_em_dia_e_atrasada(self):
        cg.copiar(self.origem, self.hd, "docs", hoje=dt.date(2026, 12, 1))
        em_dia = cg.situacao(self.hd, 30, hoje=dt.date(2026, 12, 15))
        self.assertFalse(em_dia["atrasada"])
        self.assertEqual(em_dia["dias"], 14)
        atrasada = cg.situacao(self.hd, 30, hoje=dt.date(2027, 1, 15))
        self.assertTrue(atrasada["atrasada"])


class TestLinhaDeComando(Base):
    def test_copiar_pela_linha_de_comando(self):
        self.assertEqual(cg.main(["copiar", str(self.origem), str(self.hd), "--nome", "fotos"]), 0)
        pasta = next(self.hd.glob("fotos-*"))
        self.assertEqual(cg.main(["conferir", str(pasta)]), 0)
        self.assertEqual(cg.main(["situacao", str(self.hd)]), 0)


if __name__ == "__main__":
    unittest.main()
