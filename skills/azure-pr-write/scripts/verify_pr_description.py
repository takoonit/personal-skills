"""Read a saved Azure PR and compare it with its approved description file."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys


def verify_description(description: str, approved_sha256: str, saved: object) -> dict:
    digest = hashlib.sha256(description.encode('utf-8')).hexdigest()
    if digest != approved_sha256.lower():
        raise ValueError('The description file differs from its approval-time hash')
    if not isinstance(saved, dict) or not isinstance(saved.get('description'), str):
        raise ValueError('The saved PR response has no description string')
    if saved['description'] != description:
        raise ValueError('The saved PR description differs from the approved text')
    return {'descriptionMatchesExactly': True, 'approvedSha256': digest,
            'prId': saved.get('pullRequestId')}


def read_pr(organization: str, pr_id: int) -> object:
    executable = shutil.which('az')
    if not executable:
        raise RuntimeError('Azure CLI is required with an existing sign-in')
    result = subprocess.run(
        [executable, 'repos', 'pr', 'show', '--organization', organization,
         '--id', str(pr_id), '--output', 'json', '--only-show-errors'],
        capture_output=True, text=True, encoding='utf-8',
        # az is Python: pin its pipe output to UTF-8 so Thai survives any Windows code page.
        env={**os.environ, 'PYTHONIOENCODING': 'utf-8'},
    )
    if result.returncode != 0:
        raise RuntimeError('Azure CLI could not read the PR; check sign-in and access')
    try:
        return json.loads(result.stdout)
    except json.JSONDecodeError:
        raise ValueError('Azure CLI did not return a JSON PR response') from None


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--organization', required=True)
    parser.add_argument('--pr-id', type=int, required=True)
    parser.add_argument('--description-file', type=Path, required=True)
    parser.add_argument('--approved-sha256', required=True)
    args = parser.parse_args()
    try:
        description = args.description_file.read_bytes().decode('utf-8')
        # Reject a changed draft before making a network request.
        verify_description(description, args.approved_sha256, {'description': description})
        result = verify_description(description, args.approved_sha256,
                                    read_pr(args.organization, args.pr_id))
    except (OSError, UnicodeError, ValueError, RuntimeError) as error:
        print(json.dumps({'ok': False, 'error': str(error)}), file=sys.stderr)
        return 1
    print(json.dumps(result))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
