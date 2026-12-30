import unittest
import tempfile
from pathlib import Path
from audit_stops import audit

class StopAuditTests(unittest.TestCase):
    def test_fractional_stop_timestamps(self):
        with tempfile.TemporaryDirectory() as d:
            gpx = Path(d) / "test.gpx"
            gpx.write_text(
                '<gpx><trk><trkseg>' 
                '<trkpt lat="0" lon="0"><time>2030-01-01T00:00:00Z</time></trkpt>' 
                '<trkpt lat="0" lon="0"><time>2030-01-01T00:05:00Z</time></trkpt>' 
                '</trkseg></trk>' 
                '<wpt lat="0" lon="0"><time>2030-01-01T00:02:00.5Z</time><name>Stop for ~2 min</name></wpt>' 
                '<wpt lat="0" lon="0"><time>2030-01-01T00:02:00.27-05:00</time><name>Stop for ~2 min</name></wpt>' 
                '</gpx>'
            )
            output = Path(d) / "report.json"
            result = audit(gpx)
            self.assertEqual(result["stop_count"], 2)
