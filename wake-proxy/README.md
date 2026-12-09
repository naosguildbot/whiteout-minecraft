# Wake proxy: one address for the friends' servers

`vivo-lds.tun.ply.gg` leads to all four servers. Which one a player gets depends on the modpack or game version they
join with:

| Modpack | Server |
|---|---|
| Whiteout 1.0.0 (custom blizzard pack, 2026-12-08) | `~/games/blizzard-server`, 127.0.0.1:25573, "Whiteout" |
| Zombie Invade 100 Days 2.3-Fix | `~/games/zombie-server`, 127.0.0.1:25571, "Zombie Apocalypse" |
| Alaskan Wilderness Reimagined (AWR) v3.8 | `~/games/awr-server`, 127.0.0.1:25570, "Alaskan Wilderness" |
| Plain Minecraft 1.16.1 | `~/games/speedrun-server`, 127.0.0.1:25572, "Speedrun Practice" |

Anything else is told what to join with. The server list has room for two lines, so a 1.16.1 game sees the speedrun
server and every other game sees the modpack servers: the busiest (Whiteout while nobody is on) gets the first line
with how it is doing (asleep, waking up, nobody on, N online), and the other two share the second line in short.

## How it works

The playit tunnel delivers players to 127.0.0.1:25565, where `wake-proxy.py` listens.

- **The speedrun server** is told apart by the game version in the first packet (protocol 736 is 1.16.1, 763 is
  1.20.1), before any of the below. A server with no entry in `server-mods.json` is matched by version.
- **Telling the packs apart.** All three are Forge 1.20.1, and a Forge client only says which mods it has when the server
  asks during login. So `wake-proxy.py` asks first: it sends the client Forge's mod list message with the network
  channels of all three servers together (`probe-channels.json`) and no mods. The client checks the channels it has against
  that list (it ignores the ones it doesn't have) and answers with its own mod list. The player goes to the server
  whose mods (`server-mods.json`) their game has at least 75% of; either pack's game has only about half of the other
  server's mods. That server then runs its own login handshake as usual, mod list included.
- This only works while no channel has different versions on the servers. Checked 2026-11-16: the 20 channels
  AWR and Zombie share match. Checked again 2026-12-08 when Whiteout was added (it reuses their mod versions where
  they overlap): no conflicts, 104 channels in all. Either other pack's game has 54% of Whiteout's mods.
  FancyMenu (Zombie client, AWR server) accepts any version and ModernFix's `ingredient_sync`
  (AWR client, Zombie server) accepts version 1 or none, so neither pack's game refuses the combined list.
- **Sleeping and waking**, per server, as before: a stopped server counts as asleep, and a whitelisted player
  (that server's `whitelist.json`/`ops.json`) starts it by joining. Their login is held until it is up. A server
  with nobody on for 5 minutes is saved and stopped with its `stop.sh`.
  A `.keep-awake` file in a server's folder stops this (used while Chunky pre-generates the Whiteout map).

## Running it

- `~/Library/LaunchAgents/com.aerialdad.awr-wake.plist` opens `~/Library/Application Support/awr-wake/awr-wake.command`
  in Terminal at login, which runs `wake-proxy.py` in screen `awr-wake`. (macOS doesn't let launchd's own processes
  read the T5, but Terminal may.) Log: `~/Library/Logs/awr-wake.log`; `./logs.sh` in either server folder shows it
  together with that server's log.
- The same `awr-wake.command` also starts the Discord bot (`~/games/discord-bot`, screen `mc-discord`).
- To restart it: `pkill -f wake-proxy` (stops its screen, loop and proxy; `screen -X quit` alone leaves the proxy
  holding the port), then `open -a Terminal ~/Library/Application\ Support/awr-wake/awr-wake.command`.
  It disconnects everyone.
- To turn it off: `launchctl bootout gui/$(id -u)/com.aerialdad.awr-wake` and `pkill -f wake-proxy`.
- The playit agent and its secret stay in `~/games/alaskan-server/playit/`; `wake-proxy.py` runs
  `~/games/awr-server/tunnel.sh` at start, which starts the agent if it isn't running.

## After a server's mods change

Refresh that server's lists, or players of that pack may be sent to the wrong place or refused at the modpack check.
The real servers are online mode, which only sends the mod list to a signed-in player, so it is read from a copy:

1. Make a folder with copies of everything in the server folder except `world`, `logs` and `crash-reports`
   (copy `mods`, don't link it: Connector won't load from a linked folder). In its `server.properties` set
   `online-mode=false`, `enforce-secure-profile=false`, `network-compression-threshold=-1`, `server-port=25599`,
   `level-name=capture-world`, `enable-rcon=false`.
2. Start it there with `java @libraries/net/minecraftforge/forge/<version>/unix_args.txt nogui` (not `start.sh`,
   which would look like the real server is running) and wait for "Done".
3. `python3 ~/games/wake-proxy/capture-modlist.py awr|zombie|blizzard 25599`. It updates `server-mods.json`,
   `channels-<server>.json` and `probe-channels.json`, and warns about a channel whose versions differ.
4. Stop the copy, delete it, and restart the wake proxy.

## Files

- `wake-proxy.py`: the proxy.
- `probe-channels.json`: the channels of both servers together, sent to each joining client.
- `channels-awr.json`, `channels-zombie.json`, `channels-blizzard.json`: each server's channels, which `capture-modlist.py` combines.
- `server-mods.json`: each server's mod ids, which decide where a player goes.
- `capture-modlist.py`: refreshes those from a running offline copy of a server.
