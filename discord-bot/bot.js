// Discord slash commands for the friends' Minecraft servers, in the 2DLarp SMP Discord.
//   /whitelist add|remove|list   anyone can add and list; removing needs Manage Server
//   /mc status                   anyone
//   /mc gamerule|difficulty|start|stop   Manage Server
//   /mc console                  Administrator (any server console command)
//   /modpack                     anyone: the Whiteout modpack and source code, built fresh from the server's mods
// It logs in as the existing "Guild Bridge Bot" (token from ~/hypixel-chat-bot/.env) as a second session. That bot
// ignores interactions it doesn't own, and this one ignores everything but /whitelist and /mc in 2DLarp SMP.
// Runs in screen "mc-discord" (see README.md). Log: ~/Library/Logs/mc-discord.log
import {
  AttachmentBuilder, Client, EmbedBuilder, Events, GatewayIntentBits, MessageFlags, PermissionFlagsBits, SlashCommandBuilder,
} from 'discord.js';
import { execFile } from 'node:child_process';
import fs from 'node:fs';
import net from 'node:net';
import os from 'node:os';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const HOME = os.homedir();
const GAMES = path.join(HOME, 'games');
const GUILD_ID = '1527446365947564235'; // 2DLarp SMP
const TOKEN_FILE = process.env.TOKEN_FILE || path.join(HOME, 'hypixel-chat-bot/.env');
const WAKE_SECONDS = 120;
const BOT_DIR = path.dirname(fileURLToPath(import.meta.url));
const PACKAGE_SH = path.join(GAMES, 'blizzard-server/client-pack/package.sh');
const PACK_OUT = path.join(BOT_DIR, 'modpack-out');
const REPO_URL = 'https://github.com/naosguildbot/whiteout-minecraft';

const SERVERS = {
  whiteout: { name: 'Whiteout', folder: 'blizzard-server', rcon: 25578, screen: 'blizzard' },
  zombie: { name: 'Zombie Apocalypse', folder: 'zombie-server', rcon: 25576, screen: 'zombie' },
  alaskan: { name: 'Alaskan Wilderness', folder: 'awr-server', rcon: 25575, screen: 'awr' },
  speedrun: { name: 'Speedrun Practice', folder: 'speedrun-server', rcon: 25577, screen: 'speedrun' },
};
const SERVER_CHOICES = Object.entries(SERVERS).map(([value, s]) => ({ name: s.name, value }));
const GAMERULES = [
  'keepInventory', 'playersSleepingPercentage', 'doDaylightCycle', 'doMobSpawning', 'mobGriefing', 'doInsomnia',
  'doFireTick', 'doImmediateRespawn', 'showDeathMessages', 'announceAdvancements', 'doPatrolSpawning',
  'doTraderSpawning', 'spectatorsGenerateChunks', 'randomTickSpeed', 'maxEntityCramming', 'fallDamage', 'fireDamage',
  'freezeDamage', 'drowningDamage', 'doEntityDrops', 'doTileDrops', 'forgiveDeadPlayers', 'universalAnger',
];

function log(message) {
  console.log(`${new Date().toLocaleString('sv-SE')} ${message}`); // local time, YYYY-MM-DD HH:MM:SS
}

// Server helpers

const folderOf = (s) => path.join(GAMES, s.folder);
const strip = (text) => String(text).replace(/§./g, '').trim();

function rcon(server, command, timeoutMs = 8000) {
  return new Promise((resolve, reject) => {
    let password;
    try {
      password = fs.readFileSync(path.join(folderOf(server), '.rcon-password'), 'utf8').trim();
    } catch (e) {
      reject(e);
      return;
    }
    const sock = net.createConnection({ host: '127.0.0.1', port: server.rcon });
    let buf = Buffer.alloc(0);
    let authed = false;
    const timer = setTimeout(() => finish(new Error('RCON timed out')), timeoutMs);
    function finish(err, value) {
      clearTimeout(timer);
      sock.destroy();
      if (err) reject(err); else resolve(value);
    }
    function send(id, type, body) {
      const b = Buffer.from(body, 'utf8');
      const p = Buffer.alloc(14 + b.length);
      p.writeInt32LE(10 + b.length, 0);
      p.writeInt32LE(id, 4);
      p.writeInt32LE(type, 8);
      b.copy(p, 12);
      sock.write(p);
    }
    sock.on('connect', () => send(1, 3, password));
    sock.on('error', (e) => finish(e));
    sock.on('data', (d) => {
      buf = Buffer.concat([buf, d]);
      while (buf.length >= 4) {
        const len = buf.readInt32LE(0);
        if (buf.length < 4 + len) return;
        const id = buf.readInt32LE(4);
        const body = buf.subarray(12, 4 + len - 2).toString('utf8');
        buf = buf.subarray(4 + len);
        if (!authed) {
          if (id === -1) return finish(new Error('RCON password rejected'));
          authed = true;
          send(2, 2, command);
        } else {
          return finish(null, strip(body));
        }
      }
    });
  });
}

function screenRunning(server) {
  return new Promise((resolve) => {
    execFile('/usr/bin/screen', ['-list'], (_, stdout) => resolve(new RegExp(`\\.${server.screen}\\s`).test(stdout || '')));
  });
}

async function playersLine(server) {
  try {
    const out = await rcon(server, 'list', 3000);
    return /There are \d+ of/.test(out) ? out : null;
  } catch {
    return null;
  }
}

/** 'asleep', 'starting' or 'up' */
async function serverState(server) {
  if (!(await screenRunning(server))) return 'asleep';
  return (await playersLine(server)) ? 'up' : 'starting';
}

async function waitUntilUp(server, seconds) {
  const deadline = Date.now() + seconds * 1000;
  while (Date.now() < deadline) {
    if (await playersLine(server)) return true;
    await new Promise((r) => setTimeout(r, 2000));
  }
  return false;
}

/** Starts the server if needed and waits for it. Returns true if it had to wake it. */
async function ensureUp(server) {
  const state = await serverState(server);
  if (state === 'up') return false;
  if (state === 'asleep') {
    log(`Waking ${server.name}`);
    await new Promise((resolve) => execFile('/bin/bash', ['start.sh'], { cwd: folderOf(server) }, () => resolve()));
  }
  if (!(await waitUntilUp(server, WAKE_SECONDS))) throw new Error(`${server.name} didn't come up within ${WAKE_SECONDS} s`);
  return true;
}

function pregenProgress(server) {
  const folder = folderOf(server);
  if (!fs.existsSync(path.join(folder, '.keep-awake'))) return null;
  try {
    const file = path.join(folder, 'logs/latest.log');
    const size = fs.statSync(file).size;
    const fd = fs.openSync(file, 'r');
    const len = Math.min(size, 256 * 1024);
    const chunk = Buffer.alloc(len);
    fs.readSync(fd, chunk, 0, len, size - len);
    fs.closeSync(fd);
    const lines = chunk.toString('utf8').match(/Processed: [^\n]*/g);
    if (!lines) return 'map pre-generation is starting';
    const m = lines.at(-1).match(/Processed: (\d+) chunks \(([\d.]+)%\), ETA: ([\d:]+)/);
    return m ? `generating the map: ${m[2]}% done, about ${m[3].replace(/^(\d+):(\d+):\d+$/, '$1 h $2 min')} left` : null;
  } catch {
    return null;
  }
}

// Whitelist

async function mojangProfile(name) {
  if (!/^[A-Za-z0-9_]{3,16}$/.test(name)) return null;
  const r = await fetch(`https://api.mojang.com/users/profiles/minecraft/${name}`);
  if (r.status === 204 || r.status === 404) return null;
  if (!r.ok) throw new Error(`Mojang's name lookup failed (HTTP ${r.status}). Try again in a minute.`);
  const { id, name: exact } = await r.json();
  return { name: exact, uuid: `${id.slice(0, 8)}-${id.slice(8, 12)}-${id.slice(12, 16)}-${id.slice(16, 20)}-${id.slice(20)}` };
}

const whitelistFile = (server) => path.join(folderOf(server), 'whitelist.json');

function readWhitelist(server) {
  try {
    return JSON.parse(fs.readFileSync(whitelistFile(server), 'utf8'));
  } catch {
    return [];
  }
}

/** Adds or removes a player. Uses the console while the server runs, else edits whitelist.json (which it reads at start). */
async function changeWhitelist(server, profile, add) {
  const state = await serverState(server);
  if (state !== 'asleep') {
    if (state === 'starting' && !(await waitUntilUp(server, WAKE_SECONDS))) throw new Error(`${server.name} is stuck starting`);
    return rcon(server, `whitelist ${add ? 'add' : 'remove'} ${profile.name}`);
  }
  const list = readWhitelist(server);
  const has = list.some((e) => e.uuid === profile.uuid);
  if (add && has) return `${profile.name} is already whitelisted`;
  if (!add && !has) return `${profile.name} is not whitelisted`;
  const next = add ? [...list, { uuid: profile.uuid, name: profile.name }] : list.filter((e) => e.uuid !== profile.uuid);
  fs.writeFileSync(whitelistFile(server), JSON.stringify(next, null, 2) + '\n');
  // If it started in the meantime it has read the old file: tell it too
  if (await screenRunning(server)) {
    await waitUntilUp(server, WAKE_SECONDS);
    return rcon(server, `whitelist ${add ? 'add' : 'remove'} ${profile.name}`);
  }
  return `${add ? 'Added' : 'Removed'} ${profile.name} ${add ? 'to' : 'from'} the whitelist`;
}

// Modpack

let building = null;

/** Builds the pack, mod list and source zip from the server's current mods. One build at a time. */
function buildModpack() {
  building ??= new Promise((resolve, reject) => {
    execFile('/bin/bash', [PACKAGE_SH, PACK_OUT], { timeout: 600000 }, (err, stdout, stderr) => {
      if (err) return reject(new Error(String(stderr || err.message).trim().split('\n').pop()));
      const info = JSON.parse(fs.readFileSync(path.join(PACK_OUT, 'mods.json'), 'utf8'));
      const files = [`Whiteout ${info.version}.zip`, `Whiteout ${info.version}.mrpack`, 'MODLIST.txt', 'whiteout-source.zip']
        .map((f) => path.join(PACK_OUT, f)).filter((f) => fs.existsSync(f));
      resolve({ files, info });
    });
  }).finally(() => { building = null; });
  return building;
}

async function handleModpack(i) {
  await i.deferReply();
  const { files, info } = await buildModpack();
  const v = info.version;
  const jars = info.mods.filter((m) => m.folder === 'mods').length;
  const embed = new EmbedBuilder()
    .setTitle(`Whiteout ${v}`)
    .setColor(0xbfe6ff)
    .setDescription([
      `The environmental side of The Christmas Chronicles (biomes, weather, seasons, wildlife, structures, monsters, Christmas decor) in an endless blizzard. Forge 1.20.1, ${jars} mods.`,
      '',
      `**CurseForge App:** download \`Whiteout ${v}.zip\`, then My Modpacks → **Create Custom Profile** → **Import** → pick the zip.`,
      `**Modrinth App:** download \`Whiteout ${v}.mrpack\`, then **+** → **Import** → pick it.`,
      'Give Minecraft at least 6 GB of memory (8 is better). Join `vivo-lds.tun.ply.gg` (already in the multiplayer list). '
        + 'Not whitelisted yet? `/whitelist add`.',
      '',
      '`MODLIST.txt` below lists every mod.',
      `**Check them:** every file's official CurseForge/Modrinth page and SHA-1: ${REPO_URL}/blob/main/MODS.md`,
      `**Set it up by hand:** the \`instance\` folder has every file, ready to copy into a Forge 1.20.1 game folder: ${REPO_URL}/tree/main/instance`,
      '`whiteout-source.zip` is the code behind the server: datapack, configs, this bot and the wake proxy.',
    ].join('\n').slice(0, 4096));
  log(`${i.user.tag} /modpack -> Whiteout ${v}`);
  return i.editReply({ embeds: [embed], files: files.map((f) => new AttachmentBuilder(f)) });
}

// Commands

const serverOption = (o, required = false) =>
  o.setName('server').setDescription('Which server (default: Whiteout)').setRequired(required).addChoices(...SERVER_CHOICES);

const definitions = [
  new SlashCommandBuilder()
    .setName('whitelist')
    .setDescription("Let a Minecraft player join the friends' servers")
    .setDMPermission(false)
    .addSubcommand((s) => s.setName('add').setDescription('Whitelist a player')
      .addStringOption((o) => o.setName('player').setDescription('Minecraft username').setRequired(true).setMaxLength(16))
      .addStringOption((o) => o.setName('server').setDescription('Which server (default: Whiteout)')
        .addChoices(...SERVER_CHOICES, { name: 'All servers', value: 'all' })))
    .addSubcommand((s) => s.setName('remove').setDescription('Remove a player from the whitelist (Manage Server)')
      .addStringOption((o) => o.setName('player').setDescription('Minecraft username').setRequired(true).setMaxLength(16))
      .addStringOption((o) => o.setName('server').setDescription('Which server (default: Whiteout)')
        .addChoices(...SERVER_CHOICES, { name: 'All servers', value: 'all' })))
    .addSubcommand((s) => s.setName('list').setDescription('Who is whitelisted').addStringOption((o) => serverOption(o))),
  new SlashCommandBuilder()
    .setName('mc')
    .setDescription("The friends' Minecraft servers")
    .setDMPermission(false)
    .addSubcommand((s) => s.setName('status').setDescription('Which servers are up and who is on'))
    .addSubcommand((s) => s.setName('gamerule').setDescription('Change a game rule (Manage Server)')
      .addStringOption((o) => o.setName('rule').setDescription('Game rule').setRequired(true)
        .addChoices(...GAMERULES.map((g) => ({ name: g, value: g }))))
      .addStringOption((o) => o.setName('value').setDescription('true / false, or a number').setRequired(true))
      .addStringOption((o) => serverOption(o)))
    .addSubcommand((s) => s.setName('difficulty').setDescription('Change the difficulty (Manage Server)')
      .addStringOption((o) => o.setName('level').setDescription('Difficulty').setRequired(true)
        .addChoices(...['peaceful', 'easy', 'normal', 'hard'].map((d) => ({ name: d, value: d }))))
      .addStringOption((o) => serverOption(o)))
    .addSubcommand((s) => s.setName('start').setDescription('Start a server now (Manage Server)').addStringOption((o) => serverOption(o)))
    .addSubcommand((s) => s.setName('stop').setDescription('Save and stop a server (Manage Server)').addStringOption((o) => serverOption(o)))
    .addSubcommand((s) => s.setName('console').setDescription('Run any server console command (Administrator)')
      .addStringOption((o) => o.setName('command').setDescription('e.g. time set day, give Steve bread 5').setRequired(true))
      .addStringOption((o) => serverOption(o))),
  new SlashCommandBuilder()
    .setName('modpack')
    .setDescription('Download the Whiteout modpack and its source code')
    .setDMPermission(false),
];

const can = (i, flag) => Boolean(i.memberPermissions?.has(flag));

async function deny(i, need) {
  await i.reply({ content: `That needs the **${need}** permission in this Discord.`, flags: MessageFlags.Ephemeral });
}

async function handleWhitelist(i) {
  const sub = i.options.getSubcommand();
  const key = i.options.getString('server') || 'whiteout';
  const targets = key === 'all' ? Object.values(SERVERS) : [SERVERS[key]];

  if (sub === 'list') {
    const names = readWhitelist(targets[0]).map((e) => e.name).sort((a, b) => a.localeCompare(b));
    return i.reply({ content: `**${targets[0].name}** whitelist (${names.length}): ${names.join(', ') || 'nobody'}`, allowedMentions: { parse: [] } });
  }
  if (sub === 'remove' && !can(i, PermissionFlagsBits.ManageGuild)) return deny(i, 'Manage Server');

  const typed = i.options.getString('player').trim();
  await i.deferReply();
  const profile = await mojangProfile(typed);
  if (!profile) return i.editReply({ content: `❌ There's no Minecraft account called **${typed}**. Check the spelling.`, allowedMentions: { parse: [] } });

  const lines = [];
  for (const server of targets) {
    try {
      const out = await changeWhitelist(server, profile, sub === 'add');
      lines.push(`**${server.name}**: ${out}`);
    } catch (e) {
      lines.push(`**${server.name}**: ❌ ${e.message}`);
    }
  }
  log(`${i.user.tag} /whitelist ${sub} ${profile.name} (${key}): ${lines.join(' | ').replace(/\*\*/g, '')}`);
  const tail = sub === 'add' ? `\nJoin at \`vivo-lds.tun.ply.gg\` with the right modpack${key === 'whiteout' ? ' (Whiteout 1.0.0)' : ''}.` : '';
  return i.editReply({ content: lines.join('\n') + tail, allowedMentions: { parse: [] } });
}

async function handleMc(i) {
  const sub = i.options.getSubcommand();
  const server = SERVERS[i.options.getString('server') || 'whiteout'];

  if (sub === 'status') {
    await i.deferReply();
    const lines = [];
    for (const s of Object.values(SERVERS)) {
      const state = await serverState(s);
      let text = state === 'asleep' ? 'asleep (joining wakes it)' : state === 'starting' ? 'starting up...' : '';
      if (state === 'up') {
        const m = (await playersLine(s)).match(/There are (\d+) of a max of \d+ players online:\s*(.*)/);
        text = m && m[1] !== '0' ? `up, ${m[1]} on: ${m[2]}` : 'up, nobody on';
      }
      const pregen = pregenProgress(s);
      lines.push(`**${s.name}**: ${text}${pregen ? ` (${pregen})` : ''}`);
    }
    return i.editReply({ content: `${lines.join('\n')}\nAddress: \`vivo-lds.tun.ply.gg\``, allowedMentions: { parse: [] } });
  }

  if (sub === 'console') {
    if (!can(i, PermissionFlagsBits.Administrator)) return deny(i, 'Administrator');
  } else if (!can(i, PermissionFlagsBits.ManageGuild)) {
    return deny(i, 'Manage Server');
  }

  await i.deferReply();
  try {
    if (sub === 'stop') {
      if ((await serverState(server)) === 'asleep') return i.editReply(`**${server.name}** is already asleep.`);
      await new Promise((resolve) => execFile('/bin/bash', ['stop.sh'], { cwd: folderOf(server) }, () => resolve()));
      log(`${i.user.tag} stopped ${server.name}`);
      return i.editReply(`**${server.name}** saved and stopped. Joining wakes it again.`);
    }
    const woke = await ensureUp(server);
    const note = woke ? '\n(It was asleep, so I woke it. It goes back to sleep after 5 minutes with nobody on.)' : '';
    if (sub === 'start') {
      log(`${i.user.tag} started ${server.name}`);
      return i.editReply(`**${server.name}** is up.${woke ? '' : ' (It already was.)'}`);
    }
    let command;
    if (sub === 'gamerule') {
      const value = i.options.getString('value').trim();
      if (!/^(true|false|-?\d+)$/.test(value)) return i.editReply('❌ The value has to be `true`, `false` or a whole number.');
      command = `gamerule ${i.options.getString('rule')} ${value}`;
    } else if (sub === 'difficulty') {
      command = `difficulty ${i.options.getString('level')}`;
    } else {
      command = i.options.getString('command').trim().replace(/^\//, '');
    }
    const out = await rcon(server, command);
    log(`${i.user.tag} on ${server.name}: ${command} -> ${out.replace(/\n/g, ' ')}`);
    return i.editReply({ content: `**${server.name}** \`${command}\`\n${out.slice(0, 1800) || '(done, no output)'}${note}`, allowedMentions: { parse: [] } });
  } catch (e) {
    log(`${i.user.tag} /mc ${sub} on ${server.name} failed: ${e.message}`);
    return i.editReply(`❌ ${e.message}`);
  }
}

// Start

function token() {
  const env = fs.readFileSync(TOKEN_FILE, 'utf8');
  const m = env.match(/^DISCORD_TOKEN=(.*)$/m);
  if (!m) throw new Error(`No DISCORD_TOKEN in ${TOKEN_FILE}`);
  return m[1].trim().replace(/^["']|["']$/g, '');
}

const client = new Client({ intents: [GatewayIntentBits.Guilds] });

client.once(Events.ClientReady, async (c) => {
  const guild = await c.guilds.fetch(GUILD_ID);
  // Create/update only these commands; a bulk replace would delete other commands
  for (const def of definitions) await guild.commands.create(def.toJSON());
  log(`Logged in as ${c.user.tag}; /whitelist, /mc and /modpack registered in ${guild.name}`);
});

client.on(Events.InteractionCreate, async (i) => {
  if (!i.isChatInputCommand() || i.guildId !== GUILD_ID) return;
  try {
    if (i.commandName === 'whitelist') await handleWhitelist(i);
    else if (i.commandName === 'mc') await handleMc(i);
    else if (i.commandName === 'modpack') await handleModpack(i);
  } catch (e) {
    log(`/${i.commandName} by ${i.user.tag} failed: ${e.stack || e.message}`);
    const reply = { content: `❌ ${e.message}`, flags: MessageFlags.Ephemeral };
    await (i.deferred || i.replied ? i.editReply({ content: reply.content }) : i.reply(reply)).catch(() => {});
  }
});

export { SERVERS, rcon, serverState, pregenProgress, mojangProfile, readWhitelist, playersLine, changeWhitelist, buildModpack };

// Only log in when run directly (tests import the helpers above)
if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) client.login(token());
