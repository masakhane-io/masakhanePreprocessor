import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from masakhanePreprocessor import Preprocessor


class KinyarwandaPreprocessorTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.preprocessor = Preprocessor(lang='rw')

    def test_preserve_internal_apostrophes(self):
        for source in ("Urukingo rw'imbasa n'iseru.", "Urukingo rw’imbasa n’iseru."):
            with self.subTest(source=source):
                self.assertEqual(self.preprocessor.preprocess_str(source), "Urukingo rw'imbasa n'iseru")

    def test_curly_apostrophe_with_diacritics_enabled(self):
        preprocessor = Preprocessor(lang='rw', use_diacritics=True)
        self.assertEqual(preprocessor.preprocess_str("N’umwana."), "N'umwana")
        self.assertEqual(preprocessor.preprocess_str("N\u0301’umwana."), "N\u0301'umwana")

    def test_quotation_marks_and_ordinary_punctuation(self):
        for source in ("Avuga ati: 'Muraho'.", "Avuga ati: ‘Muraho’.", 'Avuga ati: "Muraho".'):
            with self.subTest(source=source):
                self.assertEqual(self.preprocessor.preprocess_str(source), "Avuga ati Muraho")
        self.assertEqual(self.preprocessor.preprocess_str("‘N’umwana’, ati."), "N'umwana ati")
        self.assertEqual(self.preprocessor.preprocess_str("Muraho neza!"), "Muraho neza")
        self.assertEqual(self.preprocessor.preprocess_str("Abantu 12 barahari."), "Abantu 12 barahari")
        self.assertEqual(self.preprocessor.preprocess_str("A,'B' C"), "AB C")
        self.assertEqual(self.preprocessor.preprocess_str("a'3 3'a"), "a3 3a")

    def test_punctuation_removal_can_be_disabled(self):
        preprocessor = Preprocessor(lang='rw', strip_punctuation=False, use_diacritics=True)
        source = "Avuga ati: ‘N’umwana’."
        self.assertEqual(preprocessor.preprocess_str(source), source)

    def test_punctuation_and_symbol_flags_are_independent(self):
        preprocessor = Preprocessor(lang='rw', strip_symbols=False, use_diacritics=True)
        self.assertEqual(preprocessor.preprocess_str("N’umwana + neza!"), "N'umwana + neza")

    def test_language_aliases_and_lowercase_option(self):
        for language in ('rw', 'kin', 'Kinyarwanda'):
            with self.subTest(language=language):
                preprocessor = Preprocessor(lang=language, lower=True)
                self.assertEqual(preprocessor.preprocess_str("N’umwana!"), "n'umwana")

    def test_file_entrypoint_preserves_original(self):
        with TemporaryDirectory() as directory:
            source = Path(directory) / 'sample.txt'
            original = "N’umwana!\nAvuga ati: ‘Muraho’.\n"
            source.write_text(original, encoding='utf-8')
            self.preprocessor.preprocess_file(source)
            result = Path(directory) / 'sample_CLEAN.txt'
            self.assertEqual(result.read_text(encoding='utf-8'), "N'umwana\nAvuga ati Muraho\n")
            self.assertEqual(source.read_text(encoding='utf-8'), original)

    def test_other_languages_keep_existing_apostrophe_rules(self):
        igbo = Preprocessor(lang='ig')
        self.assertEqual(igbo.preprocess_str("'Igbo' na-aga!"), "'Igbo' na-aga")
        yoruba = Preprocessor(lang='yo')
        self.assertEqual(yoruba.preprocess_str("'Yoruba' a-b!"), "Yoruba ab")


if __name__ == '__main__':
    unittest.main()
