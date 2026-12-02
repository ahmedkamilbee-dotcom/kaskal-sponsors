#!/usr/bin/env python3
"""Sign sponsors.json / feeds.json for Kaskal (v1.9.19).

Usage:  python3 sign_feed.py <private-key-file> <file> [<file> ...]
Writes <file>.sig next to each file. Upload BOTH the file and its .sig to the GitHub repo.
Every time you edit a file you must sign it again, or Kaskal keeps showing the previous version.

Needs:  pip install cryptography
The private key file must NEVER be uploaded anywhere (not GitHub, not Telegram, not the app).
"""
import base64, sys
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

def main():
    if len(sys.argv) < 3:
        print(__doc__); sys.exit(1)
    key = Ed25519PrivateKey.from_private_bytes(base64.b64decode(open(sys.argv[1]).read().strip()))
    for path in sys.argv[2:]:
        data = open(path, 'rb').read()
        sig = base64.b64encode(key.sign(data)).decode()
        open(path + '.sig', 'w').write(sig + '\n')
        print('signed', path, '->', path + '.sig')

if __name__ == '__main__':
    main()
