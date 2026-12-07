"""Parameterized diagnostic client matching repository Net.Tcp CPack framing.
No game code changes. Sends one expression per fresh connection; never retries.
"""
import base64
import datetime
import json
from pathlib import Path
import re
import secrets
import socket
import struct
import sys
import xml.etree.ElementTree as ET
import zlib
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes


def receive(sock, size):
    data = b''
    while len(data) < size:
        chunk = sock.recv(size - len(data))
        if not chunk:
            raise RuntimeError('Feval connection closed before response')
        data += chunk
    return data

def frame(sock):
    size = struct.unpack('<I', receive(sock, 4))[0]
    if not 0 < size < 16 * 1024 * 1024:
        raise RuntimeError('Unexpected frame length')
    return receive(sock, size)

def ctr(data, key):
    transform = Cipher(algorithms.AES(key), modes.CTR(key)).decryptor()
    return transform.update(data) + transform.finalize()

def evaluate(expression, host, port, network_source):
    NET = Path(network_source)
    source = (NET / 'Net/Tcp/Client/TCPClient.cs').read_text(encoding='utf-8-sig')
    pub = ET.fromstring(re.search(r'DefaultRsaPub\s*=\s*"([^"]+)"', source).group(1))
    n = int.from_bytes(base64.b64decode(pub.findtext('Modulus')), 'big')
    e = int.from_bytes(base64.b64decode(pub.findtext('Exponent')), 'big')
    initial = secrets.token_bytes(16)
    encrypted = rsa.RSAPublicNumbers(e, n).public_key().encrypt(initial, padding.OAEP(mgf=padding.MGF1(hashes.SHA1()), algorithm=hashes.SHA1(), label=None))
    with socket.create_connection((host, port), timeout=12) as sock:
        sock.settimeout(15)
        sock.sendall(struct.pack('<I', len(encrypted)) + encrypted)
        key = ctr(frame(sock), initial)
        if len(key) != 16:
            raise RuntimeError('Unexpected session key length ' + str(len(key)))
        payload = b'\x00' + b'\x00' * 4 + expression.encode('utf-8')
        sock.sendall(struct.pack('<I', len(payload)) + payload)
        packet = frame(sock)
        flags = packet[0]
        data = packet[5:]
        if flags & 0x40:
            data = ctr(data, key)
        if flags & 0x80:
            data = zlib.decompress(data)
        if flags & 0x20:
            assert zlib.crc32(packet[5:]) == struct.unpack('<I', packet[1:5])[0]
        return data.decode('utf-8', errors='strict')

if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--host', default='127.0.0.1')
    parser.add_argument('--port', type=int, required=True)
    parser.add_argument('--network-source', required=True, help='Verified target-version Network source directory')
    parser.add_argument('--expression', required=True)
    parser.add_argument('--output', help='New JSON evidence file; refuses overwriting')
    args = parser.parse_args()
    result = evaluate(args.expression, args.host, args.port, args.network_source)
    record = {'time': datetime.datetime.now().astimezone().isoformat(), 'host': args.host, 'port': args.port, 'expression': args.expression, 'result': result}
    if args.output:
        with Path(args.output).open('x', encoding='utf-8') as f:
            json.dump(record, f, ensure_ascii=False, indent=2)
    print(result)
