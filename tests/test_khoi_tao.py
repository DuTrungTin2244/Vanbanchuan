import docx
import vanbanchuan


def test_import():
    assert vanbanchuan.__doc__
    assert docx.Document() is not None
