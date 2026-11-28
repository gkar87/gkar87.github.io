"""Starter: is the Internet of Things ready for post-quantum cryptography?

What it does
  1. Times today's key exchange (X25519, from the 'cryptography' package) on this machine.
  2. If liboqs-python is installed (Open Quantum Safe, https://openquantumsafe.org/), times
     ML-KEM-512/768/1024 key generation, encapsulation and decapsulation too.
  3. Prints key and ciphertext sizes and how many 802.15.4 radio frames (127-byte frames,
     about 100 bytes of payload) the handshake messages need.

Run on a laptop first, then on a small board (Raspberry Pi, or an MCU with pqm4) and compare.
  pip install cryptography      (and liboqs-python for ML-KEM)
  python planned-pqc.py
The timing numbers are measurements of the machine you run it on.

First open questions to settle in weeks 1-2
  - How do your laptop numbers compare with the board's, and with published pqm4 results?
  - How many frames does each scheme need, and what does fragmentation do to loss?
"""
import math
import time

PAYLOAD = 100  # bytes per 802.15.4 frame after headers (approximate)


def timeit(fn, n=200):
    t = time.perf_counter()
    for _ in range(n):
        fn()
    return (time.perf_counter() - t) / n * 1e6


def x25519():
    from cryptography.hazmat.primitives.asymmetric.x25519 import X25519PrivateKey
    a = X25519PrivateKey.generate(); b = X25519PrivateKey.generate()
    kg = timeit(X25519PrivateKey.generate)
    ex = timeit(lambda: a.exchange(b.public_key()))
    return 'X25519', kg, ex, ex, 32, 32


def mlkem():
    try:
        import oqs
    except ImportError:
        return []
    out = []
    for name in ('ML-KEM-512', 'ML-KEM-768', 'ML-KEM-1024'):
        try:
            kem = oqs.KeyEncapsulation(name)
        except Exception:
            continue
        pk = kem.generate_keypair()
        kg = timeit(lambda: oqs.KeyEncapsulation(name).generate_keypair(), 50)
        ct, _ = kem.encap_secret(pk)
        enc = timeit(lambda: kem.encap_secret(pk))
        dec = timeit(lambda: kem.decap_secret(ct))
        out.append((name, kg, enc, dec, len(pk), len(ct)))
    return out


if __name__ == '__main__':
    rows = []
    try:
        rows.append(x25519())
    except ImportError:
        print('pip install cryptography to time X25519')
    pq = mlkem()
    if not pq:
        print('liboqs-python not installed: only the classical baseline is shown.')
    rows += pq
    print(f"{'scheme':>12} {'keygen us':>10} {'encap us':>9} {'decap us':>9} {'pk B':>6} {'ct B':>6} {'frames':>7}")
    for name, kg, en, de, pk, ct in rows:
        frames = math.ceil(pk / PAYLOAD) + math.ceil(ct / PAYLOAD)
        print(f'{name:>12} {kg:10.1f} {en:9.1f} {de:9.1f} {pk:6d} {ct:6d} {frames:7d}')
