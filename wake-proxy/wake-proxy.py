#!/usr/bin/python3
"""One address for the friends' servers: sends each player to the server their modpack or game version is for, keeps
the servers asleep while nobody plays and wakes one when someone joins it.

The playit tunnel for vivo-lds.tun.ply.gg delivers players to 127.0.0.1:25565, where this listens.
  Whiteout 3.1.0 (blizzard)       ->  ~/games/blizzard-server on 127.0.0.1:25573
  Zombie Invade 100 Days 2.3-Fix  ->  ~/games/zombie-server on 127.0.0.1:25571
  AWR v3.8 (Alaskan Wilderness)   ->  ~/games/awr-server on 127.0.0.1:25570
  Minecraft 1.16.1                ->  ~/games/speedrun-server on 127.0.0.1:25572 (speedrun practice)
The speedrun server is told apart by the game version in the first packet. The others are all Forge 1.20.1, and a
Forge client only says which mods it has when the server asks during login. So before a player is connected anywhere,
this asks the way a Forge server does: it sends the mod list message with the network channels of all those servers
together (probe-channels.json), the client answers with its own mod list, and the player goes to the server whose mods
(server-mods.json) it has. That server then runs its own login handshake as usual.

While a server is stopped it counts as asleep. A whitelisted player starts it by joining, and their login is held
until it is up so they get straight in. Once nobody has been on a server for IDLE_MINUTES it is saved and stopped
again, so its world and time stand still until the next join.

Started at login by ~/Library/LaunchAgents/com.aerialdad.awr-wake.plist, which runs
~/Library/Application Support/awr-wake/awr-wake.command in Terminal. Log: ~/Library/Logs/awr-wake.log.
"""
import asyncio
import json
import pathlib
import re
import socket
import struct
import subprocess
import time

HERE = pathlib.Path(__file__).resolve().parent
GAMES = HERE.parent
LISTEN = ("127.0.0.1", 25565)
IDLE_MINUTES = 5
# The game gives up on a login after 30 seconds without an answer
HOLD_SECONDS = 27
PROTOCOL_1_20_1 = 763
PROTOCOL_1_16_1 = 736
# A player goes to the server whose mods their game has the biggest share of, if it is at least this much. The packs
# share their libraries, so a pack's game has well under this share of any other server's mods.
PACK_MATCH = 0.75
PROBE_TRANSACTION = 0x7A0B1E
WRONG_PACK = ("Join with one of these modpacks:\n"
              "Whiteout 3.1.0, the Christmas blizzard (/modpack in the 2DLarp SMP Discord)\n"
              "Zombie Invade 100 Days 2.3-Fix, for the zombie apocalypse\n"
              "Alaskan Wilderness Reimagined (AWR) v3.8, for the Alaskan wilderness\n"
              "or plain Minecraft 1.16.1, for speedrun practice")


def log(message):
    print(time.strftime("%Y-%m-%d %H:%M:%S"), message, flush=True)


# Minecraft protocol pieces

def varint(value):
    out = bytearray()
    value &= 0xFFFFFFFF
    while True:
        byte = value & 0x7F
        value >>= 7
        if value:
            out.append(byte | 0x80)
        else:
            out.append(byte)
            return bytes(out)


def mc_string(text):
    data = text.encode()
    return varint(len(data)) + data


def packet(packet_id, payload=b""):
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
        if shift > 35:
            raise ValueError("VarInt too long")


def read_string(data, pos):
    length, pos = read_varint(data, pos)
    return data[pos:pos + length].decode(errors="replace"), pos + length


async def read_packet(reader):
    """Returns (the packet's raw bytes as sent, its body)."""
    raw = bytearray()
    length = shift = 0
    while True:
        byte = (await reader.readexactly(1))[0]
        raw.append(byte)
        length |= (byte & 0x7F) << shift
        if not byte & 0x80:
            break
        shift += 7
        if shift > 35 or len(raw) > 5:
            raise ValueError("bad packet length")
    if length > 1 << 21:
        raise ValueError("packet too large")
    body = await reader.readexactly(length)
    return bytes(raw) + body, body


# Telling the modpacks apart

def probe_packet():
    """A login plugin request carrying Forge's S2CModList: no mods, the channels of both servers, no registries.

    A Forge client checks the version of each channel it has against this list and ignores the ones it doesn't have,
    so either pack accepts it as long as no channel has different versions on the two servers. It replies with its
    own mod list. Leaving the mods out keeps this list from standing in for the real server's afterwards.
    """
    channels = json.loads((HERE / "probe-channels.json").read_text())
    modlist = varint(0) + varint(len(channels))
    for name, version in channels.items():
        modlist += mc_string(name) + mc_string(version)
    modlist += varint(0) + varint(0)
    inner = b"\x01" + modlist  # message 1 on fml:handshake is the mod list
    data = mc_string("fml:handshake") + varint(len(inner)) + inner
    return packet(4, varint(PROBE_TRANSACTION) + mc_string("fml:loginwrapper") + data)


async def client_mods(reader, writer):
    """Asks a Forge client for its mods. Returns their ids, or None if it isn't a Forge client that answers."""
    writer.write(probe_packet())
    await writer.drain()
    _, body = await asyncio.wait_for(read_packet(reader), 15)
    packet_id, pos = read_varint(body, 0)
    transaction, pos = read_varint(body, pos)
    if packet_id != 2 or transaction != PROBE_TRANSACTION or not body[pos]:
        return None
    channel, pos = read_string(body, pos + 1)
    length, pos = read_varint(body, pos)
    if channel != "fml:handshake" or body[pos] != 2:  # message 2 is the client's mod list reply
        return None
    count, pos = read_varint(body, pos + 1)
    mods = set()
    for _ in range(count):
        mod, pos = read_string(body, pos)
        mods.add(mod)
    return mods


# The real servers

class Server:
    def __init__(self, key, name, short, color, folder, port, rcon_port, screen, protocol=PROTOCOL_1_20_1,
                 version="1.20.1", outdated=(), outdated_message=""):
        self.key = key
        self.name = name
        self.short = short  # for the server list when it has to share a line
        # Mods only an old version of the pack has: a game with any of them is told to update instead of failing
        # the server's own mod check with a confusing list
        self.outdated = set(outdated)
        self.outdated_message = outdated_message
        self.color = color
        self.folder = GAMES / folder
        self.address = ("127.0.0.1", port)
        self.rcon_port = rcon_port
        self.screen = screen
        self.protocol = protocol
        self.version = version
        # Empty for a server without Forge mods, which players are sent to by their game version instead
        self.mods = set(json.loads((HERE / "server-mods.json").read_text()).get(key, []))
        self.lock = asyncio.Lock()
        self.ready = False
        self.empty_since = None
        self.holding = 0
        self.online = 0

    def share(self, mods):
        return len(self.mods & mods) / len(self.mods)

    def rcon(self, command):
        password = (self.folder / ".rcon-password").read_text().strip()
        with socket.create_connection(("127.0.0.1", self.rcon_port), timeout=3) as sock:
            def send(request_id, kind, body):
                data = body.encode() + b"\x00\x00"
                sock.sendall(struct.pack("<iii", len(data) + 8, request_id, kind) + data)

            def receive():
                length = struct.unpack("<i", sock.recv(4))[0]
                data = b""
                while len(data) < length:
                    chunk = sock.recv(length - len(data))
                    if not chunk:
                        raise ConnectionError("RCON closed")
                    data += chunk
                return data[8:-2].decode(errors="replace")

            send(1, 3, password)
            receive()
            send(2, 2, command)
            return receive()

    def server_ready(self):
        """True once the server has finished starting (RCON only opens then)."""
        try:
            return bool(re.search(r"There are \d+ of", self.rcon("list")))
        except (OSError, ValueError, struct.error):
            return False

    async def players_online(self):
        """Players on the server from a server list ping, or None if it doesn't answer."""
        try:
            reader, writer = await asyncio.wait_for(asyncio.open_connection(*self.address), 3)
        except (OSError, asyncio.TimeoutError):
            return None
        try:
            writer.write(packet(0, varint(self.protocol) + mc_string(self.address[0])
                                + struct.pack(">H", self.address[1]) + varint(1)) + packet(0))
            await writer.drain()
            _, body = await asyncio.wait_for(read_packet(reader), 5)
            _, pos = read_varint(body, 0)
            status, _ = read_string(body, pos)
            return int(json.loads(status)["players"]["online"])
        except (OSError, asyncio.TimeoutError, asyncio.IncompleteReadError, ValueError, KeyError, TypeError):
            return None
        finally:
            writer.close()

    def screen_running(self):
        listing = subprocess.run(["screen", "-list"], capture_output=True, text=True).stdout
        return re.search(rf"\.{self.screen}\s", listing) is not None

    def allowed_players(self):
        """The players the server would let in, so strangers can't wake it either."""
        names = set()
        for name in ("whitelist.json", "ops.json"):
            try:
                names.update(entry["name"].lower() for entry in json.loads((self.folder / name).read_text()))
            except (OSError, ValueError, KeyError, TypeError):
                pass
        return names

    def state(self):
        if self.ready:
            return f"{self.online} online" if self.online else "nobody on"
        return "waking up..." if self.screen_running() else "asleep, join to wake it"

    def short_state(self):
        if self.ready:
            return f"{self.online} on" if self.online else "empty"
        return "waking" if self.screen_running() else "asleep"

    async def start_server(self):
        async with self.lock:
            if self.screen_running():
                return
            log(f"Starting {self.name}")
            await asyncio.to_thread(subprocess.run, [str(self.folder / "start.sh")], cwd=self.folder)
            self.empty_since = time.time()

    async def wait_until_ready(self, seconds):
        deadline = time.time() + seconds
        while time.time() < deadline:
            if self.ready or await asyncio.to_thread(self.server_ready):
                self.ready = True
                return True
            await asyncio.sleep(1)
        return False

    async def watch(self):
        """Tracks whether the server is up and stops it once it has been empty for IDLE_MINUTES."""
        while True:
            running = self.screen_running()
            if not running:
                self.ready = False
                self.empty_since = None
                self.online = 0
            else:
                if not self.ready:
                    self.ready = await asyncio.to_thread(self.server_ready)
                count = await self.players_online() if self.ready else None
                if self.ready and count is None:
                    # Up but not answering: restarting into a new world (speedrun server)
                    self.ready = await asyncio.to_thread(self.server_ready)
                self.online = count or 0
                # A .keep-awake file in the server folder (e.g. while Chunky pre-generates the map) stops the idle stop
                if count or (self.folder / ".keep-awake").exists():
                    self.empty_since = None
                elif count == 0 and not self.holding:
                    self.empty_since = self.empty_since or time.time()
                    if time.time() - self.empty_since >= IDLE_MINUTES * 60:
                        async with self.lock:
                            log(f"Nobody on {self.name} for {IDLE_MINUTES} minutes, saving and stopping it")
                            self.ready = False
                            await asyncio.to_thread(subprocess.run, [str(self.folder / "stop.sh")], cwd=self.folder)
                            self.empty_since = None
                            log(f"Stopped {self.name}")
                        continue
            await asyncio.sleep(10 if running and not self.ready else 30)

    async def join(self, reader, writer, first, name):
        """Lets a player in, waking the server first if it is asleep."""
        if self.ready:
            log(f"{name} is joining {self.name}")
            if await proxy(reader, writer, first, self.address):
                return
            # It stopped answering, for example while the speedrun server makes a new world: wait for it as below
            self.ready = False
        if name.lower() not in self.allowed_players():
            log(f"{name} tried to join {self.name} while it was asleep, but isn't on its whitelist")
            await disconnect(writer, "You are not white-listed on this server! Ask AerialDad14 to add you.")
            return
        log(f"{name} is joining {self.name}, waking it")
        self.holding += 1
        try:
            await self.start_server()
            ready = await self.wait_until_ready(HOLD_SECONDS)
        finally:
            self.holding -= 1
        if ready:
            log(f"{self.name} is up, letting {name} in")
            await proxy(reader, writer, first, self.address)
        else:
            await disconnect(writer, f"{self.name} is waking up. Join again in a few seconds!")


# Filled in by main(): on Python 3.9 an asyncio.Lock belongs to the event loop running when it is made
SERVERS = []


async def handle(reader, writer):
    try:
        first, body = await asyncio.wait_for(read_packet(reader), 10)
        _, pos = read_varint(body, 0)
        protocol, pos = read_varint(body, pos)
        host, pos = read_string(body, pos)
        pos += 2
        next_state, _ = read_varint(body, pos)

        if next_state == 1:
            await status(reader, writer, protocol)
            return
        if next_state != 2:
            return

        login, login_body = await asyncio.wait_for(read_packet(reader), 10)
        _, pos = read_varint(login_body, 0)
        name, _ = read_string(login_body, pos)
        for server in SERVERS:
            if not server.mods and server.protocol == protocol:
                await server.join(reader, writer, first + login, name)
                return
        try:
            mods = await client_mods(reader, writer) if "\0FML3\0" in host else None
        except (OSError, asyncio.TimeoutError, asyncio.IncompleteReadError):
            log(f"{name}'s game hung up at the modpack check (it found a channel it can't accept)")
            return
        forge = [s for s in SERVERS if s.mods]
        server = max(forge, key=lambda s: s.share(mods)) if mods else None
        if server is None or server.share(mods) < PACK_MATCH:
            log(f"{name} tried to join without one of the modpacks")
            await disconnect(writer, WRONG_PACK)
            return
        if server.outdated & mods:
            log(f"{name} tried to join {server.name} with an old version of its modpack")
            await disconnect(writer, server.outdated_message)
            return
        await server.join(reader, writer, first + login, name)
    except (OSError, asyncio.TimeoutError, asyncio.IncompleteReadError, ValueError, IndexError):
        pass
    finally:
        writer.close()


async def status(reader, writer, protocol):
    """The server list entry: the servers for the player's game version and how they are doing.

    The list only has room for two lines, so a 1.16.1 game sees the speedrun server and other games the modpack ones.
    With more than two, the busiest gets the first line and the rest share the second in short.
    """
    _, _ = await asyncio.wait_for(read_packet(reader), 10)
    shown = [s for s in SERVERS if s.protocol == protocol] or [s for s in SERVERS if s.protocol == PROTOCOL_1_20_1]
    lines = []
    if len(shown) > 2:
        shown = sorted(shown, key=lambda s: (-s.online, not s.ready))
        lines += [{"text": shown[0].name, "color": shown[0].color, "bold": True},
                  {"text": f" - {shown[0].state()}", "color": "gray"}, {"text": "\n"}]
        for i, server in enumerate(shown[1:]):
            lines += [{"text": "  " if i else ""}, {"text": server.short, "color": server.color},
                      {"text": f" {server.short_state()}", "color": "gray"}]
    else:
        for server in shown:
            lines += [{"text": "\n" if lines else ""},
                      {"text": server.name, "color": server.color, "bold": True},
                      {"text": f" - {server.state()}", "color": "gray"}]
    reply = {
        "version": {"name": shown[0].version, "protocol": shown[0].protocol},
        "players": {"max": 12, "online": sum(s.online for s in shown), "sample": []},
        "description": {"text": "", "extra": lines},
    }
    writer.write(packet(0, mc_string(json.dumps(reply))))
    await writer.drain()
    _, ping = await asyncio.wait_for(read_packet(reader), 10)
    writer.write(packet(1, ping[1:9]))
    await writer.drain()


async def disconnect(writer, message):
    writer.write(packet(0, mc_string(json.dumps({"text": message}))))
    await writer.drain()


async def pipe(reader, writer):
    try:
        while True:
            data = await reader.read(65536)
            if not data:
                break
            writer.write(data)
            await writer.drain()
    except OSError:
        pass
    finally:
        writer.close()


async def proxy(reader, writer, first, address):
    """Connects the player to the server. False if the server didn't answer, so nothing was sent yet."""
    try:
        server_reader, server_writer = await asyncio.open_connection(*address)
    except OSError:
        return False
    server_writer.write(first)
    await server_writer.drain()
    await asyncio.gather(pipe(reader, server_writer), pipe(server_reader, writer))
    return True


async def main():
    SERVERS.extend([
        # The first one of the modpack servers gets the server list's first line while nobody is on any of them
        Server("blizzard", "Whiteout", "Whiteout", "white", "blizzard-server", 25573, 25578, "blizzard",
               # Mods only Whiteout 3.0.0 had (3.1.0 kept just the environmental ones). 1.0/2.0 games share too few
               # mods to match at all and get WRONG_PACK instead.
               outdated={"create", "twilightforest", "farmersdelight", "waystones", "sophisticatedcore", "journeymap", "mca"},
               outdated_message="Your Whiteout modpack is out of date.\nGet Whiteout 3.1.0 with /modpack in the 2DLarp SMP "
                                "Discord, import it and join again."),
        Server("zombie", "Zombie Apocalypse", "Zombie", "dark_red", "zombie-server", 25571, 25576, "zombie"),
        Server("awr", "Alaskan Wilderness", "Alaskan", "aqua", "awr-server", 25570, 25575, "awr"),
        Server("speedrun", "Speedrun Practice", "Speedrun", "gold", "speedrun-server", 25572, 25577, "speedrun",
               PROTOCOL_1_16_1, "1.16.1"),
    ])
    # The tunnel that brings friends in from outside the home network
    await asyncio.to_thread(subprocess.run, [str(GAMES / "awr-server" / "tunnel.sh")], cwd=GAMES / "awr-server")
    listener = await asyncio.start_server(handle, *LISTEN)
    log(f"Listening on {LISTEN[0]}:{LISTEN[1]} for " + ", ".join(f"{s.name} ({s.address[1]})" for s in SERVERS))
    async with listener:
        await asyncio.gather(listener.serve_forever(), *(s.watch() for s in SERVERS))


if __name__ == "__main__":
    asyncio.run(main())
