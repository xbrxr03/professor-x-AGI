import sys
from spans import intersects, fuse
from planner import consolidate, span_total
from threshold import loyalty_ok
from vip import vip_ok
from audit import audit_ok
try:
    assert intersects((1,5),(3,7)) is True
    assert intersects((1,3),(3,5)) is False
    assert fuse((1,5),(2,9)) == (1,9)
    assert consolidate([(1,3),(2,4),(6,8)]) == [(1,4),(6,8)], consolidate([(1,3),(2,4),(6,8)])
    assert consolidate([(1,5),(2,3)]) == [(1,5)], consolidate([(1,5),(2,3)])
    assert span_total([(1,5),(2,3)]) == 4
    assert span_total([(1,3),(2,4),(6,8)]) == 5 and loyalty_ok(500) is True and loyalty_ok(499) is False and vip_ok(2000) is True and vip_ok(1999) is False and audit_ok(300) is True and audit_ok(299) is False, (span_total([(1,3),(2,4),(6,8)]), loyalty_ok(500), loyalty_ok(499), vip_ok(2000), vip_ok(1999), audit_ok(300), audit_ok(299))
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
