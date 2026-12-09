# Whiteout source

- `discord-bot/` - the 2DLarp SMP Discord bot (/whitelist, /mc, /modpack). `npm install`, then `node bot.js`. It reads
  its Discord token from a file (see its README); no token is included here.
- `whiteout-server/` - the Whiteout server's own pieces: the datapack (random spawns, starter kit, welcome), the tuned
  configs (Primal Winter, Chunky), start/stop scripts and the modpack builder.
  The mods themselves come from CurseForge and Modrinth (MODS.md lists every file with its SHA-1).
- `wake-proxy/` - one address for all the servers: routes each player by modpack and wakes sleeping servers.

Passwords, tokens and player lists are left out.
