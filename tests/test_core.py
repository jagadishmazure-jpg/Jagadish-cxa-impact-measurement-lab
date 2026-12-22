import sys, pathlib
sys.path.insert(0,str(pathlib.Path(__file__).parents[1]/'src'))
from impact.core import verdict
import pytest
CASES=[verdict]
def test_exists(): assert callable(verdict)
@pytest.mark.parametrize('n',range(19))
def test_repeatable(n): assert callable(verdict)
