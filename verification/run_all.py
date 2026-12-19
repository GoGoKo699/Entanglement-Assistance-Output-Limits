"""Run the finite scientific checks and the qubit proof certificates."""
from pathlib import Path
import subprocess
import sys

if not __debug__:
    raise SystemExit("Run without -O or -OO so the numerical assertions are active.")

root = Path(__file__).resolve().parent
checks = (
    ('audit_amplification.py', 'amplification_audit_results.json'),
    ('check_depolarizing_limits.py', 'depolarizing_limit_checks.json'),
)
for script, reference in checks:
    subprocess.run([sys.executable, str(root / script), '--compare',
                    str(root / 'expected' / reference)], check=True)
for script in (
    'check_sharp_output.py', 'check_joint_dimensions.py', 'check_finite_entanglement.py',
    'check_sharp_metric.py', 'check_pairs.py', 'check_affine.py', 'check_output_constant.py',
    'check_rate.py', 'check_spectra.py', 'check_blocks.py',
    'check_gain.py', 'check_entropy_test.py', 'check_attainable.py',
):
    subprocess.run([sys.executable, '-B', str(root / script)], check=True)
for script in ('replay.py', 'local_log.py', 'local/local_certificate.py'):
    subprocess.run([sys.executable, '-B', '-OO', str(root / 'qubit' / script)], check=True)
print('PASS: all finite scientific checks and qubit proof certificates completed.')
