import pickle

from invesalius.reader import dicom


def test_dump_dictionary_uses_passed_dictionary(tmp_path):
    custom = {"0x0010": {"0x0010": "Patient Name"}}
    filename = str(tmp_path / "dictionary.pkl")
    dicom.DumpDictionary(filename, custom)
    with open(filename, "rb") as fp:
        assert pickle.load(fp) == custom


def test_dump_and_load_dictionary_roundtrip(tmp_path):
    custom = {"a": 1, "b": [2, 3]}
    filename = str(tmp_path / "dictionary.pkl")
    dicom.DumpDictionary(filename, custom)
    assert dicom.LoadDictionary(filename) == custom
