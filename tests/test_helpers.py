import pytest
from okami.engine import OkamiEngine
from okami.models import OkamiVerdict


# verdict thresholds
def test_verdict_apex():        assert OkamiEngine._verdict(95)  == OkamiVerdict.APEX
def test_verdict_hunter():      assert OkamiEngine._verdict(80)  == OkamiVerdict.HUNTER
def test_verdict_stalker():     assert OkamiEngine._verdict(65)  == OkamiVerdict.STALKER
def test_verdict_stray():       assert OkamiEngine._verdict(50)  == OkamiVerdict.STRAY
def test_verdict_wounded():     assert OkamiEngine._verdict(25)  == OkamiVerdict.WOUNDED
def test_verdict_ghost():       assert OkamiEngine._verdict(10)  == OkamiVerdict.GHOST
def test_boundary_90():         assert OkamiEngine._verdict(90)  == OkamiVerdict.APEX
def test_boundary_89():         assert OkamiEngine._verdict(89)  == OkamiVerdict.HUNTER
def test_boundary_75():         assert OkamiEngine._verdict(75)  == OkamiVerdict.HUNTER
def test_boundary_74():         assert OkamiEngine._verdict(74)  == OkamiVerdict.STALKER
def test_boundary_60():         assert OkamiEngine._verdict(60)  == OkamiVerdict.STALKER
def test_boundary_59():         assert OkamiEngine._verdict(59)  == OkamiVerdict.STRAY
def test_boundary_40():         assert OkamiEngine._verdict(40)  == OkamiVerdict.STRAY
def test_boundary_39():         assert OkamiEngine._verdict(39)  == OkamiVerdict.WOUNDED
def test_boundary_20():         assert OkamiEngine._verdict(20)  == OkamiVerdict.WOUNDED
def test_boundary_19():         assert OkamiEngine._verdict(19)  == OkamiVerdict.GHOST
def test_boundary_0():          assert OkamiEngine._verdict(0)   == OkamiVerdict.GHOST
def test_boundary_100():        assert OkamiEngine._verdict(100) == OkamiVerdict.APEX

# hunt_id
def test_hunt_id_length():      assert len(OkamiEngine._hunt_id("test")) == 8
def test_hunt_id_uppercase():   assert OkamiEngine._hunt_id("abc") == OkamiEngine._hunt_id("abc").upper()
def test_hunt_id_deterministic():   assert OkamiEngine._hunt_id("X") == OkamiEngine._hunt_id("X")
def test_hunt_id_unique():      assert OkamiEngine._hunt_id("AAA") != OkamiEngine._hunt_id("BBB")
