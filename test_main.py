import unittest

from main import montar_prompt


class TestMontarPrompt(unittest.TestCase):
    def test_inclui_mensagem(self):
        mensagem = "Comprei um apartamento e a entrega atrasou."
        prompt = montar_prompt(mensagem)
        self.assertIn(mensagem, prompt)
        self.assertIn("Resumo da solicitação:", prompt)
        self.assertIn("Não forneça parecer jurídico", prompt)

    def test_rejeita_mensagem_vazia(self):
        with self.assertRaises(ValueError):
            montar_prompt("   ")

    def test_remove_espacos_externos(self):
        self.assertTrue(montar_prompt("  Teste  ").endswith("Mensagem:\nTeste\n"))


if __name__ == "__main__":
    unittest.main()
