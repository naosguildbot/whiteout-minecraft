# Minecraft Discord bot (2DLarp SMP)

Slash commands in the **2DLarp SMP** Discord for the friends' Minecraft servers behind `vivo-lds.tun.ply.gg`
(Whiteout, Zombie Apocalypse, Alaskan Wilderness, Speedrun Practice). Built 2026-12-08.

| Command | Who | What |
|---|---|---|
| `/whitelist add player [server]` | everyone | Whitelists a Minecraft account (checked with Mojang, so typos are caught). Server defaults to Whiteout; "All servers" does all four. |
| `/whitelist list [server]` | everyone | Who is whitelisted |
| `/whitelist remove player [server]` | Manage Server | |
| `/mc status` | everyone | Which servers are asleep/up, who is on, Whiteout's map pre-generation progress |
| `/mc gamerule rule value [server]` | Manage Server | keepInventory, playersSleepingPercentage, doDaylightCycle, mobGriefing, ... |
| `/mc difficulty level [server]` | Manage Server | (the Zombie server's difficulty is locked by a mod) |
| `/mc start` / `/mc stop [server]` | Manage Server | Stop saves first. Joining wakes a server anyway. |
| `/mc console command [server]` | Administrator | Any server console command, e.g. `give Steve bread 5`, `time set day` |
| `/modpack` | everyone | Posts the Whiteout modpack (`.mrpack`), its mod list with Modrinth links, and `whiteout-source.zip`. Built fresh each time by `~/games/blizzard-server/client-pack/package.sh` from the server's current mods, so a mod change shows up automatically (bump `client-pack/VERSION` too). |

Replies are public, so everyone sees who whitelisted whom. Every action is logged to `~/Library/Logs/mc-discord.log`.
A sleeping server is woken to apply a setting and goes back to sleep after 5 minutes with nobody on (the wake proxy
does that). Whitelisting a sleeping server just edits its `whitelist.json`, which is also what the wake proxy checks.

Who counts as "Manage Server"/"Administrator" is Discord's own role permissions in 2DLarp SMP. Server Settings →
Integrations → Guild Bridge Bot lets an admin narrow down which roles or channels can use each command.

## How it runs

- It logs in as the existing **Guild Bridge Bot** (the Hypixel guild bot's Discord account, already in 2DLarp SMP),
  reading `DISCORD_TOKEN` from `~/hypixel-chat-bot/.env`, as a second connection next to the guild bot's own. That
  bot ignores slash commands it doesn't own and only registers its commands in its home server; this one only answers
  `/whitelist` and `/mc` in 2DLarp SMP and creates them one by one (never a bulk replace, which would delete others).
- `run.sh` keeps `node bot.js` running (restarts 15 s after an exit). It runs in screen `mc-discord`, started at login
  by `~/Library/Application Support/awr-wake/awr-wake.command` together with the wake proxy (Terminal may read the T5;
  launchd and pm2-at-boot processes may not).
- Restart after editing `bot.js`: `pkill -f 'node bot.js'` (the loop starts it again within 15 s).
- Stop it: `screen -S mc-discord -X quit; pkill -f 'node bot.js'`.
- Servers, ports and screen names are in `SERVERS` at the top of `bot.js` (same as the wake proxy's).
- To give it its own name and avatar instead of "Guild Bridge Bot": make a new application at
  https://discord.com/developers/applications, invite its bot to 2DLarp SMP with the `bot` and `applications.commands`
  scopes, put `DISCORD_TOKEN=...` in a chmod-600 file and set `TOKEN_FILE=` to it in `run.sh`.
