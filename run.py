import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent

PREPROCESSORS = [
    [sys.executable, '-m', 'common_scripts.clean_jhani_pandit'],
    [sys.executable, '-m', 'common_scripts.clean_utaut2'],
]

ANALYSIS_DIRS = [
    ROOT / 'jhani_pandit_analysis' / 'scripts',
    ROOT / 'utaut2_analysis' / 'scripts',
]


def run(cmd):
    result = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
    if result.returncode != 0:
        sys.stderr.write(result.stderr)
        sys.exit(result.returncode)


def main():
    for cmd in PREPROCESSORS:
        run(cmd)
    for analysis_dir in ANALYSIS_DIRS:
        for script in sorted(analysis_dir.rglob('*.py')):
            run([sys.executable, str(script)])


if __name__ == '__main__':
    main()
