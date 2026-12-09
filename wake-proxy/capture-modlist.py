#!/usr/bin/python3
"""Reads a server's Forge mod list and channels into server-mods.json and probe-channels.json.

Needed after a server's mods change. Usage: python3 capture-modlist.py awr|zombie PORT
PORT is a copy of that server running in offline mode (see README.md): only then does it send its mod list to a
client that hasn't signed in with Mojang. The real servers are online mode.
"""
import json
import pathlib
import socket
import struct
import sys

HERE = pathlib.Path(__file__).resolve().parent


def varint(value):
    out = bytearray()
    while True:
        byte = value & 0x7F
        value >>= 7
        out.append(byte | (0x80 if value else 0))
        if not value:
            return bytes(out)


def mc_string(text):
    data = text.encode()
    return varint(len(data)) + data


def packet(packet_id, payload):
    body = varint(packet_id) + payload
    return varint(len(body)) + body


def read_varint(data, pos):
    value = shift = 0
    while True:
        byte = data[pos]
        pos += 1
        value |= (byte & 0x7F) << shift
        if not byte & 0x80:
            return value, pos
        shift += 7


def read_string(data, pos):
    length, pos = read_varint(data, pos)
    return data[pos:pos + length].decode(), pos + length


def receive(sock, length):
    data = b""
    while len(data) < length:
        chunk = sock.recv(length - len(data))
        if not chunk:
            raise EOFError("the server hung up")
        data += chunk
    return data


def server_modlist(port):
    """Logs in as a Forge client and returns the body of the server's S2CModList."""
    sock = socket.create_connection(("127.0.0.1", port), timeout=10)
    sock.sendall(packet(0, varint(763) + mc_string("127.0.0.1\0FML3\0") + struct.pack(">H", port) + varint(2)))
    sock.sendall(packet(0, mc_string("ModListCheck") + b"\x00"))
    while True:
        length = shift = 0
        while True:
            byte = receive(sock, 1)[0]
            length |= (byte & 0x7F) << shift
            shift += 7
            if not byte & 0x80:
                break
        body = receive(sock, length)
        packet_id, pos = read_varint(body, 0)
        if packet_id == 3:
            sys.exit("The server compresses packets: set network-compression-threshold=-1 in the copy")
        if packet_id != 4:
            sys.exit(f"Expected Forge's login messages, got packet {packet_id}: is the copy in offline mode?")
        _, pos = read_varint(body, pos)
        channel, pos = read_string(body, pos)
        if channel != "fml:loginwrapper":
            continue
        inner, pos = read_string(body, pos)
        size, pos = read_varint(body, pos)
        if inner == "fml:handshake" and body[pos] == 1:
            return body[pos + 1:pos + size]


def main():
    key, port = sys.argv[1], int(sys.argv[2])
    body = server_modlist(port)
    pos = 0
    count, pos = read_varint(body, pos)
    mods = []
    for _ in range(count):
        mod, pos = read_string(body, pos)
        mods.append(mod)
    count, pos = read_varint(body, pos)
    channels = {}
    for _ in range(count):
        name, pos = read_string(body, pos)
        channels[name], pos = read_string(body, pos)

    all_mods = json.loads((HERE / "server-mods.json").read_text())
    all_mods[key] = sorted(mods)
    (HERE / "server-mods.json").write_text(json.dumps(all_mods, indent=1))
    channels_file = HERE / f"channels-{key}.json"
    channels_file.write_text(json.dumps(dict(sorted(channels.items())), indent=1))

    union = {}
    for other in sorted(HERE.glob("channels-*.json")):
        for name, version in json.loads(other.read_text()).items():
            if union.get(name, version) != version:
                print(f"Warning: {name} is version {union[name]} on one server and {version} on the other. "
                      "One pack's players may be refused at the modpack check.")
            union.setdefault(name, version)
    (HERE / "probe-channels.json").write_text(json.dumps(dict(sorted(union.items())), indent=1))
    print(f"{key}: {len(mods)} mods, {len(channels)} channels. The probe now has {len(union)} channels; "
          "restart the wake proxy to use them.")


if __name__ == "__main__":
    main()
