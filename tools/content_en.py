# -*- coding: utf-8 -*-
"""English page bodies for throwfoodforchiikawas.site (original writing).

Placeholders replaced by build.py:
  __SITE__ __GAME_URL__ __GROUP_URL__ __LIVE__
"""

SNAPSHOT_NOTE = (
    '<p class="stat-note"><span id="live-note">Snapshot taken November 28, 2026 · '
    'the “playing now” number refreshes live in your browser when possible</span></p>'
)

STATSBAR = '''
<div class="stats">
  <div class="stat"><b id="live-playing" data-locale="en-US">9,178</b><span>Playing right now</span></div>
  <div class="stat"><b>1.66M+</b><span>Total visits</span></div>
  <div class="stat"><b>17.8K+</b><span>Favorites</span></div>
  <div class="stat"><b>~98%</b><span>Like ratio</span></div>
  <div class="stat"><b>5</b><span>Players per server</span></div>
  <div class="stat"><b>Nov 27</b><span>Last game update</span></div>
</div>
__LIVE__
'''

HUB_CARDS = '''
<div class="hubs">
  <a class="hub" href="__SITE__/codes/"><span class="ico pink">🎟️</span><span><b>Codes</b><span>Verified code status, redeem steps and scam alerts — updated same-day when a wave drops.</span></span></a>
  <a class="hub" href="__SITE__/all-chiikawas/"><span class="ico blue">🐹</span><span><b>All Chiikawas</b><span>How the collection works, the cast, fancy variants and where rarer friends come from.</span></span></a>
  <a class="hub" href="__SITE__/mutations/"><span class="ico yellow">✨</span><span><b>Mutations & Sizes</b><span>What mutations are, how to hunt them, colossal friends and keep-vs-sell rules.</span></span></a>
  <a class="hub" href="__SITE__/world-2/"><span class="ico green">🌍</span><span><b>World 2</b><span>How worlds unlock by throw distance, a readiness checklist and what changes.</span></span></a>
  <a class="hub" href="__SITE__/throw-power/"><span class="ico pink">💪</span><span><b>Throw Power</b><span>Pull-up bar training, Perfect Throw timing and a stall-diagnosis table.</span></span></a>
  <a class="hub" href="__SITE__/foods-and-areas/"><span class="ico blue">🍡</span><span><b>Foods & Areas</b><span>The two progression axes, smart food-buying rules and offline income setup.</span></span></a>
  <a class="hub" href="__SITE__/tier-list/"><span class="ico yellow">🏆</span><span><b>Tier List</b><span>Ranked upgrade priorities for early, mid and late game — re-checked every patch.</span></span></a>
  <a class="hub" href="__GAME_URL__" rel="nofollow noopener" target="_blank"><span class="ico green">▶️</span><span><b>Play on Roblox</b><span>The official game page by the Chiikawa Unofficial group. Free to play.</span></span></a>
</div>
'''

HOME = '''
<section class="hero">
  <p class="eyebrow">Unofficial fan wiki · Last checked November 28, 2026</p>
  <h1>Throw Food for Chiikawas Wiki</h1>
  <p class="lede">The practical guide to <strong>Throw Food for Chiikawas</strong>, the Roblox game by
  <strong>Chiikawa Unofficial</strong>. We track the real <a href="__SITE__/codes/">codes status</a>, explain
  <a href="__SITE__/throw-power/">Throw Power training</a>, map <a href="__SITE__/foods-and-areas/">foods and area
  progression</a>, and dig into <a href="__SITE__/mutations/">mutations</a> and
  <a href="__SITE__/world-2/">World 2</a> — without inventing data to fill tables.</p>
  <div class="cta-row">
    <a class="btn big" href="__GAME_URL__" rel="nofollow noopener" target="_blank">▶️ Play on Roblox</a>
    <a class="btn ghost big" href="__SITE__/codes/">🎟️ Codes — checked today</a>
    <a class="btn ghost big" href="#quick-start">⚡ Quick start</a>
  </div>
  __STATSBAR__
</section>

<section class="block" id="about">
  <h2>What is Throw Food for Chiikawas?</h2>
  <p class="sub">A food-tossing collection sim that blew up in late November 2026 — with the cozy Chiikawa look.</p>
  <p>Throw Food for Chiikawas is a free Roblox <strong>simulation / tycoon</strong> game. You hurl cute food down a
  runway, the friends it lands near get attracted to your plot, and placed Chiikawas generate cash for you —
  <strong>even while you are offline</strong>. Deeper areas hold rarer, fancier friends, and the rarest finds come
  with special mutations or colossal size.</p>
  <div class="tablewrap"><table>
    <tr><th>Quick fact</th><th>Detail</th></tr>
    <tr><td><b>Developer</b></td><td><a href="__GROUP_URL__" rel="nofollow noopener" target="_blank">Chiikawa Unofficial</a> (Roblox group, 143K+ members)</td></tr>
    <tr><td><b>Platform</b></td><td>Roblox — PC, mobile, tablet, console</td></tr>
    <tr><td><b>Genre</b></td><td>Simulation / Tycoon</td></tr>
    <tr><td><b>Released</b></td><td>November 8, 2026 · last updated November 27, 2026</td></tr>
    <tr><td><b>Price</b></td><td>Free to play (optional Robux)</td></tr>
    <tr><td><b>Server size</b></td><td>5 players</td></tr>
    <tr><td><b>Japanese name</b></td><td>チイカワに食べ物を投げる</td></tr>
    <tr><td><b>Official status</b></td><td>Unofficial fan game — not an official Chiikawa product</td></tr>
  </table></div>
</section>

<section class="block">
  <h2>The core loop in 7 steps</h2>
  <p class="sub">Everything in the game feeds this cycle. When progress stalls, the fix is always one of these steps.</p>
  <ol class="steps">
    <li><b>Throw food down the runway</b>Distance comes from Throw Power plus Perfect Throw timing — the landing spot decides which area’s friends you can attract.</li>
    <li><b>Attract and collect Chiikawas</b>Friends that appear near your landing spot walk over to your plot. Rarer friends need deeper areas and better food.</li>
    <li><b>Place them on your plot pads</b>Placed friends earn cash per second. An empty pad earns nothing — fill every pad as early as you can.</li>
    <li><b>Keep earning while offline</b>Your top earners keep printing money after you log off. Quitting right after a good placing session is free income.</li>
    <li><b>Train pull-up bars for Throw Power</b>Reps are free. Bonus prompts (×2 popups) are free XP. More power = the runway’s far areas become reachable.</li>
    <li><b>Buy better food for your reach</b>Food quality decides <em>who</em> shows up; distance decides <em>where</em> you can throw. Buy food for the area you can already hit.</li>
    <li><b>Unlock new areas, chase mutations</b>Each new area raises rarity, income and mutation odds — then the loop repeats with better numbers.</li>
  </ol>
</section>

<section class="block">
  <h2>Explore the wiki</h2>
  <p class="sub">Eight pages, each focused on one question people actually search for.</p>
  __HUBS__
</section>

<section class="block" id="quick-start">
  <h2>Quick start — your first session</h2>
  <ol class="steps">
    <li><b>Throw for distance, not looks</b>Your first job is reaching the next area edge. Focus the meter — a Perfect Throw beats a bigger power stat.</li>
    <li><b>Place every friend you get</b>Never leave a pad empty. Early income comes from pad count, not pad quality.</li>
    <li><b>Train on the pull-up bar when broke</b>Reps are free, so dead time always converts into Throw Power.</li>
    <li><b>Buy the food that matches your reach</b>One meaningful food upgrade at a time — the best food you can throw into, not the best food on the shelf.</li>
    <li><b>Unlock your next area</b>Train → perfect-throw until you land there consistently → buy that area’s food tier.</li>
    <li><b>Log off right after a big placing session</b>Offline cash is real cash. Make quitting part of the strategy, not an afterthought.</li>
  </ol>
</section>

<section class="block" id="faq">
  <h2>Frequently asked questions</h2>
  <details class="faq" id="faq-official"><summary>Is Throw Food for Chiikawas an official Chiikawa game?</summary><div class="faq-body">No. It is a fan-made Roblox game by the group <a href="__GROUP_URL__" rel="nofollow noopener" target="_blank">Chiikawa Unofficial</a>. It is not affiliated with, endorsed by, or connected to Chiikawa’s creator or publisher, and this wiki is independent of the developer too. Chiikawa and related characters belong to their respective rights holders.</div></details>
  <details class="faq" id="faq-codes"><summary>Are there any Throw Food for Chiikawas codes right now?</summary><div class="faq-body">No verified codes exist as of <b>November 28, 2026</b> — the game has no redemption UI yet and the developer group has posted no code shout. When the first wave drops, our <a href="__SITE__/codes/">codes page</a> updates the same day, including redeem steps and fake-code warnings.</div></details>
  <details class="faq" id="faq-farther"><summary>How do I throw food farther?</summary><div class="faq-body">Two levers: <strong>Throw Power</strong> from pull-up bar training, and <strong>Perfect Throw</strong> timing on the release meter. A moderate power stat with clean perfect releases out-throws a high stat with sloppy ones. Full drills are in the <a href="__SITE__/throw-power/">Throw Power guide</a>.</div></details>
  <details class="faq" id="faq-world2"><summary>How do I unlock new areas or World 2?</summary><div class="faq-body">You unlock areas by <strong>throwing distance</strong> — land your food far enough, consistently, and the next area opens up. There is no purchase gate or menu switch. The <a href="__SITE__/world-2/">World 2 guide</a> has a readiness checklist and the 10-perfect-throw test.</div></details>
  <details class="faq" id="faq-mutations"><summary>What are mutations and how do I get them?</summary><div class="faq-body">Mutations are special rare variants of Chiikawas (visual twists with stronger income). Odds improve in deeper areas with better food and a solid Throw Power. The <a href="__SITE__/mutations/">mutations guide</a> covers the hunting loop and keep-vs-sell rules.</div></details>
  <details class="faq" id="faq-offline"><summary>Does Throw Food for Chiikawas earn money offline?</summary><div class="faq-body">Yes — earning <strong>“even offline”</strong> is stated in the game’s own description. Placed Chiikawas keep generating cash while you are logged out. The game itself is an online Roblox experience; “offline” refers to your income, not the game.</div></details>
  <details class="faq" id="faq-scripts"><summary>Are scripts or auto-farms safe to use?</summary><div class="faq-body">No. Automation scripts violate the Roblox Terms of Use and can get your account banned — and “code generator” downloads are outright scams. Everything on this wiki is doable with normal play.</div></details>
  <details class="faq" id="faq-food"><summary>What is the best food to buy?</summary><div class="faq-body">Always the best food <em>for the area you can already land in</em>. Buying food for an area you cannot reach yet is the most common waste in this genre. Rules and the upgrade rhythm are in <a href="__SITE__/foods-and-areas/">Foods &amp; Areas</a>.</div></details>
</section>
'''

CODES = '''
<nav class="crumbs"><a href="__SITE__/">Home</a><span class="sep">›</span>Codes</nav>
<section class="hero"><p class="eyebrow">Codes tracker · Verified daily</p>
  <h1 class="page-title">Throw Food for Chiikawas Codes (November 2026)</h1>
  <p class="updated">Last checked: <b>November 28, 2026</b> · game version updated November 27, 2026</p>
</section>

<div class="callout amber"><b class="tag">Current status</b>
  <p><b>0 verified active codes.</b> As of November 28, 2026, no promo code for Throw Food for Chiikawas has been
  released or confirmed — the game has no redemption UI yet, and the developer group has posted no code announcement.</p>
  <p>No expired codes are confirmed either. This page re-checks the official sources every day; when the first wave
  drops, the table below is filled in the same day.</p>
</div>

<div class="tablewrap"><table>
  <tr><th>Code</th><th>Reward</th><th>Status</th><th>Added</th></tr>
  <tr><td colspan="4" style="text-align:center;color:var(--muted)">No codes yet — nothing verified, nothing invented. Bookmark this page and check back after the next update.</td></tr>
</table></div>

<section class="block">
  <h2>Why you can trust this page</h2>
  <p>Brand-new games attract fake “code” videos within days, so this page only lists codes we can confirm from the
  game itself. Our checklist for every code:</p>
  <ul class="checklist">
    <li>Verified against the official <a href="__GAME_URL__" rel="nofollow noopener" target="_blank">Roblox game page</a> (description, update notes)</li>
    <li>Verified against the developer group’s shout and announcements</li>
    <li>Confirmed redeemable in-game — never copied from lookalike games</li>
    <li>Never invented as a placeholder. If this table says 0, it means 0.</li>
  </ul>
</section>

<section class="block">
  <h2>Where codes will appear first</h2>
  <ol class="steps">
    <li><b>An in-game Codes button</b>The game launched without a redemption UI. Most games in this genre add one in an early patch — check the shop/side buttons after every update banner.</li>
    <li><b>The developer group page</b><a href="__GROUP_URL__" rel="nofollow noopener" target="_blank">Chiikawa Unofficial</a> posts milestones and events in its group shout. That is the single best place to catch a drop early.</li>
    <li><b>The game description</b>Update-day changes to the description (“🎉 10K CODE!”) are how many devs announce codes. We watch it daily so you don’t have to.</li>
  </ol>
</section>

<section class="block" id="how-to-redeem">
  <h2>How to redeem codes (when the button arrives)</h2>
  <p class="sub">The standard flow for this genre — it applies the day the Codes button appears.</p>
  <ol class="steps">
    <li><b>Open the game</b>Join Throw Food for Chiikawas on Roblox and wait for your plot to load.</li>
    <li><b>Find the Codes / Shop / Gift button</b>Look on the side of the screen or in the shop menu after an update.</li>
    <li><b>Tap it and paste the code</b>Codes are usually case-sensitive — copy-paste instead of typing.</li>
    <li><b>Claim the reward</b>Codes redeem once per account. “Invalid or already redeemed” means it expired or you used it before.</li>
  </ol>
</section>

<section class="block">
  <h2>What the first codes will probably look like</h2>
  <p class="sub">A genre convention, not a promise — pattern history from the developer’s throw-food series.</p>
  <div class="tablewrap"><table>
    <tr><th>Likely pattern</th><th>Typical reward</th></tr>
    <tr><td><b>RELEASE</b> / <b>LAUNCH</b></td><td>Launch cash or a starter food pack</td></tr>
    <tr><td><b>UPDATE1</b> / <b>UPDATE2</b> …</td><td>Cash tied to a patch celebration</td></tr>
    <tr><td><b>MILESTONE</b> / visit or like numbers</td><td>Cash bonus at 10K / 50K / 100K likes or visits</td></tr>
    <tr><td><b>DISCORD</b> / social handles</td><td>Community reward codes</td></tr>
    <tr><td><b>SORRY</b> / bug-fix codes</td><td>Apology cash after downtime or a broken patch</td></tr>
  </table></div>
  <p>When codes drop, spend the first batch on <a href="__SITE__/foods-and-areas/">food that matches your current reach</a> — cash-to-food is the highest-value redemption in this genre, especially early on.</p>
</section>

<section class="block">
  <h2>Fake codes and scams to avoid</h2>
  <div class="callout blue"><b class="tag">Safety</b>
    <p><b>“Code generator” sites and downloads are always scams.</b> Roblox codes are plain text — there is nothing to
    generate, and anything asking you to install software or “verify” your account is after your login or device.</p>
    <p><b>Beware copy-paste from lookalike games.</b> The developer’s other throw-food titles use different code pools —
    a working code for a sibling game will show “invalid” here.</p>
    <p><b>“Auto farm / auto redeem” scripts break Roblox ToS.</b> They risk a permanent account ban for a code you
    would have gotten for free in ten seconds.</p>
  </div>
</section>

<section class="block" id="faq">
  <h2>Codes FAQ</h2>
  <details class="faq"><summary>Why doesn’t Throw Food for Chiikawas have codes yet?</summary><div class="faq-body">The game is only weeks old and has no redemption UI yet. Most tycoon-sim devs ship the Codes button within the first few updates, then start dropping codes at milestones. Nothing announced so far — we check daily.</div></details>
  <details class="faq"><summary>When will the first code drop?</summary><div class="faq-body">Typical triggers: a visit/like milestone (the game crossed 1.6M visits within three weeks), a major content update, or server downtime compensation. Watch the group shout or this page.</div></details>
  <details class="faq"><summary>Do codes expire?</summary><div class="faq-body">Usually yes — genre codes often die within days or after a set number of redemptions. That’s why each entry above carries an “added” date and status, so you can tell fresh codes from dead ones at a glance.</div></details>
  <details class="faq"><summary>A YouTube video showed codes — why don’t they work?</summary><div class="faq-body">For new games, most “codes” videos reuse codes from the developer’s other games or outright fake strings for views. If it isn’t in the verified table above, treat it as unconfirmed — and never download anything to “get” a code.</div></details>
</section>
'''

ALL_CHIIKAWAS = '''
<nav class="crumbs"><a href="__SITE__/">Home</a><span class="sep">›</span>All Chiikawas</nav>
<section class="hero"><p class="eyebrow">Collection guide</p>
  <h1 class="page-title">All Chiikawas in Throw Food for Chiikawas</h1>
  <p class="updated">Last updated: <b>November 28, 2026</b></p>
</section>

<p>“All Chiikawas” is the first thing every player searches — so here is what is <em>actually</em> known about the
roster, and how collecting works, without inventing a fake table. The complete in-game index is tracked by the game
itself and changes with patches; this guide explains the collection system, the cast the game is built on, and the
strategy that fills your index fastest.</p>

<section class="block">
  <h2>How collecting works</h2>
  <ol class="steps">
    <li><b>Throw food into an area</b>Your landing spot decides which friends can appear. Deeper areas host rarer friends.</li>
    <li><b>Attracted friends come to your plot</b>Chiikawas that notice your food walk over. Better food attracts higher-quality friends from the same spot.</li>
    <li><b>Collect and place them on pads</b>Each placed friend earns cash per second. First copies of every friend are always worth placing.</li>
    <li><b>The index records your discovery</b>The in-game index (図鑑-style collection log) tracks which friends you have found — including their variant layers.</li>
    <li><b>Sell duplicates, keep firsts</b>Duplicate friends can be sold for cash; your first copy of anything new should stay on the plot.</li>
  </ol>
</section>

<section class="block">
  <h2>The cast the game is built on</h2>
  <p class="sub">The friends in the game are drawn from the Chiikawa universe — these are the core characters of that
  world, with their Japanese names (useful if you play on Japanese servers or read Japanese guides).</p>
  <div class="tablewrap"><table>
    <tr><th>Character</th><th>Japanese name</th><th>In one line</th></tr>
    <tr><td><b>Chiikawa</b></td><td>ちいかわ</td><td>Small, timid, tries hard anyway — the namesake everyone is here for.</td></tr>
    <tr><td><b>Hachiware</b></td><td>ハチワレ</td><td>Bright and social with a trademark head spot — often the reliable one.</td></tr>
    <tr><td><b>Usagi</b></td><td>うさぎ</td><td>Chaotic, loud, weirdly competent — the fan favorite.</td></tr>
    <tr><td><b>Momonga</b></td><td>モモンガ</td><td>A hardworking flying squirrel who studies and trains.</td></tr>
    <tr><td><b>Rakko</b></td><td>ラッコ</td><td>A strong sea otter who loves food — naturally at home in a throwing game.</td></tr>
    <tr><td><b>Kurimanju</b></td><td>くりまんじゅう</td><td>A round chestnut-bun character who treasures his shell.</td></tr>
  </table></div>
  <p>Which of these you meet, and in which colorways, depends on your areas, food and luck — the game’s own index is
  the source of truth. Costume and “fancy” variants observed in early gameplay (e.g. themed outfit versions of the
  cast) are part of the appeal; this page is updated as the community pins down the full discovered roster.</p>
</section>

<section class="block">
  <h2>The four variant layers of every friend</h2>
  <div class="tablewrap"><table>
    <tr><th>Layer</th><th>What it is</th><th>How it helps</th></tr>
    <tr><td><b>Base friend</b></td><td>The standard look you collect first</td><td>Pad income; index entry</td></tr>
    <tr><td><b>Fancy / rare colorway</b></td><td>Rarer versions of the same friend</td><td>Higher income per pad</td></tr>
    <tr><td><b>Mutation</b></td><td>Special visual twists (glow, recolor, patterns)</td><td>Collection prestige + stronger income — see <a href="__SITE__/mutations/">Mutations</a></td></tr>
    <tr><td><b>Colossal size</b></td><td>Oversized friends that dominate a pad</td><td>Big payout boost — deepest areas only</td></tr>
  </table></div>
</section>

<section class="block">
  <h2>Where rare friends come from</h2>
  <p>Three dials raise the quality of what shows up:</p>
  <ul class="checklist">
    <li><b>Distance</b> — farther areas host rarer friends. Train <a href="__SITE__/throw-power/">Throw Power</a> to reach the next area edge.</li>
    <li><b>Food quality</b> — better food attracts rarer friends from the same spot. Match food to the area you can hit (<a href="__SITE__/foods-and-areas/">Foods &amp; Areas</a>).</li>
    <li><b>Luck stacking</b> — deep area + best affordable food + consistent perfect throws is the standard recipe for rare and mutated finds.</li>
  </ul>
</section>

<section class="block">
  <h2>Collection strategy that actually works</h2>
  <ol class="steps">
    <li><b>Fill every pad, always</b>An empty pad is zero income. Even base friends pay for themselves.</li>
    <li><b>First copy stays, duplicates go</b>Keep the first of everything — including mutations. Sell duplicates only when you need a lump sum for an upgrade.</li>
    <li><b>Rotate income, lock rarities</b>Income units can swap as better earners arrive; locked rares and showpieces stay permanently.</li>
    <li><b>Log your finds</b>Note the area, food and power when something rare appears — after patches, those notes tell you what actually moved the odds.</li>
  </ol>
</section>

<section class="block" id="faq">
  <h2>All Chiikawas FAQ</h2>
  <details class="faq"><summary>How many Chiikawas are in the game?</summary><div class="faq-body">The game does not publish a roster count externally, and the index grows with patches. Rather than paste an invented number, this page documents the cast, the variant layers, and the fastest collection loop — and updates as the community completes the index.</div></details>
  <details class="faq"><summary>What is the rarest Chiikawa?</summary><div class="faq-body">Rare finds cluster in the deepest areas you can reach, especially mutated and colossal variants. “Rarest” shifts as new areas are added — depth of area × food quality × mutation layer is what makes a find scarce.</div></details>
  <details class="faq"><summary>Should I sell duplicate Chiikawas?</summary><div class="faq-body">Yes — duplicates are pure cash. Keep the first copy of every friend and every mutation, sell the rest when an upgrade needs a lump sum. Never auto-sell with scripts (ban risk), and double-check before selling a mutation.</div></details>
  <details class="faq"><summary>Do fancy and normal versions stack on pads?</summary><div class="faq-body">Pad slots are limited, so the play is: fill pads with your highest earners, keep locked rares for the collection, and swap in better earners as you unlock areas. The <a href="__SITE__/tier-list/">tier list</a> ranks where pad management sits in the priority order.</div></details>
</section>
'''

MUTATIONS = '''
<nav class="crumbs"><a href="__SITE__/">Home</a><span class="sep">›</span>Mutations &amp; Sizes</nav>
<section class="hero"><p class="eyebrow">Mutation hunting guide</p>
  <h1 class="page-title">Throw Food for Chiikawas Mutations &amp; Colossal Sizes</h1>
  <p class="updated">Last updated: <b>November 28, 2026</b></p>
</section>

<p>Mutations are the endgame chase in Throw Food for Chiikawas: rare, special variants of your friends with extra
visual flair and stronger income. The game’s own description promises <strong>“special mutations and colossal-sized
friends”</strong> — this guide covers what they are, how to hunt them efficiently, and how to avoid the scams that
surround any rarity system.</p>

<section class="block">
  <h2>What mutations are</h2>
  <p>A mutation is a rare variant layered on top of a friend — a different look with meaning attached (income,
  rarity, flex rights). Trait categories observed across this game family:</p>
  <div class="tablewrap"><table>
    <tr><th>Trait category</th><th>What it looks like</th></tr>
    <tr><td><b>Glow</b></td><td>Light effects around the friend — the classic “shine” tell</td></tr>
    <tr><td><b>Recolor</b></td><td>A palette the base friend never wears normally</td></tr>
    <tr><td><b>Pattern shift</b></td><td>New markings or texture twists on the base model</td></tr>
    <tr><td><b>Size outliers</b></td><td>Colossal / oversized friends — a size-class mutation of its own</td></tr>
  </table></div>
  <p>Exact names, labels and odds are set by the game UI and rebalanced with patches — treat the in-game label as
  authoritative, and treat any website that claims exact percentages for a weeks-old game with suspicion.</p>
</section>

<section class="block">
  <h2>Why mutations are worth chasing</h2>
  <ul class="checklist">
    <li><b>Income</b> — mutated friends earn more per pad than their base versions</li>
    <li><b>Index completion</b> — mutation entries are part of full collection pride</li>
    <li><b>Trading value in-kind</b> — a mutated dupe is the one duplicate worth hesitating over before selling</li>
  </ul>
</section>

<section class="block">
  <h2>The three prerequisite dials</h2>
  <p>Mutation odds are not a button — they are a stack of three things you already control:</p>
  <ol class="steps">
    <li><b>Reach (areas)</b>Deeper areas roll better rarity tables across the board — including mutations. If you cannot land in the deep zones, your odds floor is capped. Train <a href="__SITE__/throw-power/">Throw Power</a>.</li>
    <li><b>Food quality</b>The best food you can afford for your reachable area pulls higher-quality friends from the same spot. Match food to reach — never buy past your reach (<a href="__SITE__/foods-and-areas/">rules here</a>).</li>
    <li><b>Consistency</b>Perfect throws land deeper and more reliably than the same power with sloppy releases. Ten clean perfects beat fifty random ones.</li>
  </ol>
</section>

<section class="block">
  <h2>The mutation hunting loop</h2>
  <ol class="steps">
    <li><b>Pick your deepest consistently-reachable area</b>Not your theoretical best throw — the area you land in 8 throws out of 10.</li>
    <li><b>Equip the best affordable food for it</b>Food is your per-throw luck spend. Re-assess after every power spike.</li>
    <li><b>Throw in focused sessions</b>Volume plus clean timing. Watch for glow/recolor tells on arrivals.</li>
    <li><b>Log every rare find</b>Area, food, power, look. After the next patch, your log is the only odds data that actually applies to your account.</li>
    <li><b>Re-check after patches</b>Updates rebalance attract tables. The area that was dry yesterday can turn hot overnight.</li>
  </ol>
</section>

<section class="block">
  <h2>Colossal-sized friends</h2>
  <p>Colossal friends are the size-class prize: oversized companions that dominate a pad and typically boost its
  payout hard. The gate is the same stack, pushed further — <strong>late areas, premium food, deep Throw Power
  progression</strong>. Colossals are showpieces: they stay on the plot permanently, and a duplicated colossal is the
  single hardest sell to justify.</p>
</section>

<section class="block">
  <h2>Keep, sell, or hesitate?</h2>
  <div class="tablewrap"><table>
    <tr><th>Find</th><th>Default action</th></tr>
    <tr><td>First copy of any friend</td><td><b>Place it</b> — pads pay, index fills</td></tr>
    <tr><td>First copy of any mutation</td><td><b>Place and lock</b> — permanent plot resident</td></tr>
    <tr><td>Duplicate base friends</td><td><b>Sell freely</b> — pure upgrade cash</td></tr>
    <tr><td>Duplicate mutation</td><td><b>Hesitate</b> — sell only when a major upgrade needs the lump sum</td></tr>
    <tr><td>Colossal duplicate</td><td><b>Almost never sell</b> — showpieces hold collection value beyond cash</td></tr>
  </table></div>
</section>

<section class="block">
  <h2>Myths and scams around mutations</h2>
  <div class="callout blue"><b class="tag">Reality check</b>
    <p><b>Rerolling fresh accounts does not help.</b> Mutation odds are not account-seeded; grinding reach, food and
    volume on one account beats rerolling every time.</p>
    <p><b>“Guaranteed mutation” services are scams.</b> Anyone selling certainty in a random system is selling your
    account credentials or nothing at all.</p>
    <p><b>Auto-sell scripts will eventually eat a mutation.</b> Automation violates Roblox ToS (ban risk) and blind
    auto-sell is exactly how players lose the one variant they were hunting for.</p>
  </div>
</section>

<section class="block" id="faq">
  <h2>Mutations FAQ</h2>
  <details class="faq"><summary>What are the exact mutation odds?</summary><div class="faq-body">Not published by the developer, and any site quoting exact percentages this early is guessing. Odds are improved by deeper areas, better food and clean throws — the dials above are what you can actually control.</div></details>
  <details class="faq"><summary>Do mutations affect income?</summary><div class="faq-body">Yes — mutated variants earn more than their base versions, which is why “chase mutations before you can reach their area” ranks as an early-game trap on the <a href="__SITE__/tier-list/">tier list</a>.</div></details>
  <details class="faq"><summary>Can codes boost mutation luck?</summary><div class="faq-body">No codes exist yet (checked <b>November 28, 2026</b>). If a future code offers a luck boost, the <a href="__SITE__/codes/">codes page</a> will verify it the day it drops.</div></details>
  <details class="faq"><summary>What should I do the moment I find a mutation?</summary><div class="faq-body">Place it, lock it as permanent, log the area/food/power combo, and only consider selling if you later find a duplicate — and only for a major upgrade. See the keep/sell table above.</div></details>
</section>
'''

WORLD2 = '''
<nav class="crumbs"><a href="__SITE__/">Home</a><span class="sep">›</span>World 2</nav>
<section class="hero"><p class="eyebrow">Progression guide</p>
  <h1 class="page-title">Throw Food for Chiikawas World 2 — Unlock &amp; Requirements</h1>
  <p class="updated">Last updated: <b>November 28, 2026</b></p>
</section>

<p>“How do I get to World 2?” is the top mid-game question — because the answer is different from most tycoons:
<strong>there is no purchase gate, no quest, and no menu</strong>. In this game family, worlds and areas unlock by
physical throwing distance alone. This guide covers the unlock model, a readiness checklist, and what changes once
you cross over.</p>

<section class="block">
  <h2>How world unlocking works</h2>
  <p>The developer’s throw-food series uses one consistent model, and Throw Food for Chiikawas follows it:</p>
  <ul class="checklist">
    <li><b>Each world is a farther stretch of the runway.</b> Distance thresholds separate them — reach far enough and you are there.</li>
    <li><b>There is no separate unlock requirement.</b> No cash price, no key item, no level. Your food simply has to land far enough, consistently.</li>
    <li><b>Deeper landing = rarer friends.</b> Reaching the edge opens the area; landing deeper inside it unlocks the rarer end of its roster.</li>
    <li><b>Exact thresholds live in-game.</b> Signs and the world UI are authoritative — patches can shift numbers, so we do not paste stale stud values here.</li>
  </ul>
</section>

<section class="block">
  <h2>The 10-perfect-throw readiness test</h2>
  <p class="sub">The honest way to know if you are World 2 ready — before you waste cash on food you can’t use yet.</p>
  <ol class="steps">
    <li><b>Throw ten perfects at your current max</b>Full meter focus, no upgrades changed mid-test.</li>
    <li><b>Count how many land in the next area</b>1–2 out of 10 = lucky rolls, not readiness.</li>
    <li><b>7+ out of 10 = you live there now</b>That consistency is what “unlock” actually means — and when to buy that area’s food.</li>
    <li><b>Below 7? Train, don’t shop.</b>More <a href="__SITE__/throw-power/">pull-up reps</a> and cleaner meter timing beat any food upgrade until the distance is there.</li>
  </ol>
</section>

<section class="block">
  <h2>Pre-unlock checklist</h2>
  <ul class="checklist">
    <li><b>Throw Power trained to the cap your bar tier supports</b> — upgrade the bar if reps feel slow</li>
    <li><b>Perfect Throw timing warmed up</b> — ten clean releases before your push session</li>
    <li><b>Food matched to your current area</b> — equipped, not just owned</li>
    <li><b>Offline income set up</b> — pads filled before a long AFK training block</li>
    <li><b>Cash buffer kept</b> — arriving in a new world with $0 means you can’t buy its food tier when you get there</li>
  </ul>
</section>

<section class="block">
  <h2>What a new world adds</h2>
  <p class="sub">The series pattern for what crossing into a fresh area means — verify the specifics in the world itself.</p>
  <div class="tablewrap"><table>
    <tr><th>System</th><th>What changes in a new world</th></tr>
    <tr><td><b>Roster</b></td><td>New friends to collect, including fancier variants of the cast</td></tr>
    <tr><td><b>Rarity</b></td><td>Better luck ranges — rare finds that were luck rolls become farmable</td></tr>
    <tr><td><b>Income</b></td><td>Higher per-pad payouts; your old world’s earners become the baseline</td></tr>
    <tr><td><b>Mutation pool</b></td><td>New mutation rolls appear — deep worlds are where hunters live (<a href="__SITE__/mutations/">mutation guide</a>)</td></tr>
    <tr><td><b>Food tier</b></td><td>A matching food tier for the new area — the first thing to buy on arrival</td></tr>
  </table></div>
</section>

<section class="block">
  <h2>Your first 15 minutes in a new world</h2>
  <ol class="steps">
    <li><b>Buy the area’s food tier</b>The single best cash sink on arrival — it upgrades everything you attract from here on.</li>
    <li><b>Place every new friend immediately</b>New pads, new income. First copies stay, duplicates fund the next upgrade.</li>
    <li><b>Recalibrate your throw</b>The new runway stretch is longer — find your new consistent landing band.</li>
    <li><b>Log your finds</b>Notes made on day one of a world are the ones that survive the next patch.</li>
  </ol>
</section>

<section class="block">
  <h2>Misconceptions worth killing early</h2>
  <div class="callout blue"><b class="tag">Common mistakes</b>
    <p><b>“I can buy my way in.”</b> You cannot. Distance is the only key — every cash shortcut listed by other sites is a food upgrade, not an unlock.</p>
    <p><b>“A code will unlock World 2.”</b> No codes exist yet (checked <b>November 28, 2026</b>), and genre codes give cash — worlds stay distance-gated.</p>
    <p><b>“Auto unlock scripts make it faster.”</b> They make it bannable. Distance earned by hand is permanent; scripts risk the whole account.</p>
    <p><b>“Better food adds distance.”</b> Food adds <em>quality</em>. Only <a href="__SITE__/throw-power/">Throw Power</a> and perfect timing add distance.</p>
  </div>
</section>

<section class="block" id="faq">
  <h2>World 2 FAQ</h2>
  <details class="faq"><summary>What Throw Power do I need for World 2?</summary><div class="faq-body">The exact threshold is shown by the game’s own distance signs and can shift with patches — we don’t paste numbers that go stale. Run the 10-perfect-throw test above: if most throws reach the boundary, you are ready.</div></details>
  <details class="faq"><summary>Do I have to reach World 2 to keep progressing?</summary><div class="faq-body">No — pads in your current world still earn, offline income continues, and food upgrades in your reachable area are often better cash-per-minute than training. Push worlds when the 10-throw test passes; otherwise farm smarter.</div></details>
  <details class="faq"><summary>Is World 2 the max?</summary><div class="faq-body">New areas keep arriving with content patches (the game updated most recently on November 27, 2026). Treat the in-game world UI as the current map — and this wiki’s guides as the strategy layer on top.</div></details>
  <details class="faq"><summary>Why does my food land short even with high Throw Power?</summary><div class="faq-body">Nine times out of ten it is meter timing, not the stat. Re-run ten throws with full perfect focus before training more — the <a href="__SITE__/throw-power/">stall diagnosis table</a> covers all three failure patterns.</div></details>
</section>
'''

THROW_POWER = '''
<nav class="crumbs"><a href="__SITE__/">Home</a><span class="sep">›</span>Throw Power</nav>
<section class="hero"><p class="eyebrow">Training guide</p>
  <h1 class="page-title">Throw Food for Chiikawas Throw Power — Training &amp; Perfect Throw</h1>
  <p class="updated">Last updated: <b>November 28, 2026</b></p>
</section>

<p>Throw Power is the distance stat — the number that decides how far down the runway your food flies, and therefore
which areas you can reach. The game’s own description is blunt about the source: <strong>train on pull-up bars to
increase your Throw Power</strong>. This guide covers the training loop, the Perfect Throw meter that multiplies it,
and how to tell which one is actually holding you back.</p>

<section class="block">
  <h2>What Throw Power does</h2>
  <p>Higher Throw Power → food travels farther → more areas in play → rarer friends, better luck tables, bigger
  income. Distance is one of the game’s two progression axes (the other is <a href="__SITE__/foods-and-areas/">food
  quality</a>), and it is the one that gates everything else.</p>
</section>

<section class="block">
  <h2>The pull-up bar: your free XP machine</h2>
  <ol class="steps">
    <li><b>Find the training stand on your plot</b>Usually a marked pad or dashed ring. Step on it to start reps.</li>
    <li><b>Reps are free</b>Training costs no cash per rep — you pay when upgrading the bar itself. Broke and stuck? Pull-ups are always the answer.</li>
    <li><b>Tap every bonus prompt</b>×2 and extra-rep popups appear every few seconds. Each one missed is free XP thrown away — this is the whole skill of training.</li>
    <li><b>Upgrade the bar you actually use</b>Bars form a ladder — later tiers multiply gains. Buy the next bar tier only when reps start feeling slow on the one you use.</li>
    <li><b>Train in AFK-friendly blocks</b>Reps continue while you half-watch. Set up <a href="__SITE__/foods-and-areas/">offline income</a> first so no minute is wasted.</li>
  </ol>
</section>

<section class="block">
  <h2>Perfect Throw: the turbo on the engine</h2>
  <p>The release meter decides how much of your power actually converts into distance. A perfect-timed release turns
  a moderate stat into a long throw; a sloppy release wastes a high stat. The relationship is simple:</p>
  <div class="callout green"><b class="tag">Rule of thumb</b>
    <p><b>Moderate power + clean perfects &gt; high power + sloppy releases.</b> Power is the engine; Perfect Throw is
    the turbo.</p>
  </div>
  <h3>The 10-throw calibration drill</h3>
  <p>After every training block, throw ten times focused <em>only</em> on meter timing. Track the farthest band you
  hit. That band — not your stat panel — is your real reach, and it is what the
  <a href="__SITE__/world-2/">world readiness test</a> uses.</p>
</section>

<section class="block">
  <h2>How fast does power grow?</h2>
  <p>Exact per-level gains are set by the game and rebalanced with patches. As a genre reference point, similar
  throw-food games typically describe <strong>around +5 distance per level</strong>, with a sizable bonus from a
  perfect-meter release. Verify against your own level-up toast and track studs gained per session — your numbers
  beat any website’s table.</p>
</section>

<section class="block">
  <h2>The training rhythm that works</h2>
  <ol class="steps">
    <li><b>Measure</b> — ten perfect throws, note your consistent band</li>
    <li><b>Train if short</b> — reps + bar upgrades until the next gate is inside your band</li>
    <li><b>Stop once reached</b> — when you land in the next area consistently, more reps have worse value than food</li>
    <li><b>Pivot cash to food</b> — <a href="__SITE__/foods-and-areas/">buy for the area you can hit</a>, then repeat the cycle</li>
  </ol>
</section>

<section class="block">
  <h2>Stall diagnosis — which lever is broken?</h2>
  <div class="tablewrap"><table>
    <tr><th>Symptom</th><th>Real problem</th><th>Fix</th></tr>
    <tr><td>Food lands short on every throw</td><td>Power or timing, not food</td><td>More pull-up reps + meter drill</td></tr>
    <tr><td>Land far, but the friends are weak</td><td>Food quality, not distance</td><td>Buy the food tier for that area</td></tr>
    <tr><td>Power rising but cash is flat</td><td>Pads empty or top earners sold</td><td>Refill pads; check the <a href="__SITE__/tier-list/">priority order</a></td></tr>
    <tr><td>Reach the area but can’t stay</td><td>Luck rolls, not readiness</td><td>Train until 7+/10 consistent — <a href="__SITE__/world-2/">test here</a></td></tr>
  </table></div>
</section>

<section class="block" id="faq">
  <h2>Throw Power FAQ</h2>
  <details class="faq"><summary>Does food add Throw Power?</summary><div class="faq-body">No. Food adds quality (who shows up), distance comes only from Throw Power and perfect timing. Buying food to “throw farther” is the classic early-game waste.</div></details>
  <details class="faq"><summary>Do I need Robux to train faster?</summary><div class="faq-body">No — reps are free and bonus prompts are the real multiplier. Cash buys bar upgrades faster than Robux buys anything meaningful here.</div></details>
  <details class="faq"><summary>When should I stop training and buy food?</summary><div class="faq-body">The moment you can land in the next area consistently. Food for a reachable area usually prints more progress per minute than more reps — that is the core rhythm of this game.</div></details>
  <details class="faq"><summary>Are pull-up bonuses random?</summary><div class="faq-body">The popups appear on a short cadence; your job is simply never to miss one. Treat each missed ×2 as XP you chose to lose.</div></details>
</section>
'''

FOODS_AREAS = '''
<nav class="crumbs"><a href="__SITE__/">Home</a><span class="sep">›</span>Foods &amp; Areas</nav>
<section class="hero"><p class="eyebrow">Progression guide</p>
  <h1 class="page-title">Throw Food for Chiikawas Foods &amp; Areas — Unlock Order &amp; Best Food</h1>
  <p class="updated">Last updated: <b>November 28, 2026</b></p>
</section>

<p>Food and areas are the game’s two progression axes. <strong>Distance decides where you can throw; food decides
who shows up.</strong> The official loop says it straight: buy better food to attract rarer Chiikawas, and discover
new areas with rare, fancy friends. This guide is about spending cash on the right axis at the right time.</p>

<section class="block">
  <h2>What food actually does</h2>
  <ul class="checklist">
    <li><b>Attracts rarer friends</b> from the same landing spot — the quality axis</li>
    <li><b>Improves variant odds</b> in deeper areas — mutations favor good food</li>
    <li><b>Boosts offline income</b> — better-equipped pads earn more while you sleep</li>
    <li><b>Does NOT add distance</b> — only <a href="__SITE__/throw-power/">Throw Power</a> moves the landing spot</li>
  </ul>
</section>

<section class="block">
  <h2>The four food-buying rules</h2>
  <ol class="steps">
    <li><b>Buy for the area you can hit</b>Endgame snacks you cannot throw into are decoration. Reach first (<a href="__SITE__/throw-power/">train here</a>), then buy.</li>
    <li><b>One meaningful upgrade at a time</b>Spreading cash across every shop row stalls all of them. Food first, then the bar tier you actually use.</li>
    <li><b>Equip what you buy</b>Owned food does nothing in the backpack. The buy → equip step is where most “my food isn’t working” complaints end.</li>
    <li><b>Re-assess after every power spike</b>New reach re-values your food. The tier that was optimal yesterday may be the cheap option today.</li>
  </ol>
</section>

<section class="block">
  <h2>How area progression works</h2>
  <p>Areas are stretches of the runway gated by throw distance — land far enough, consistently, and the next area is
  yours (no purchase, no quest — see <a href="__SITE__/world-2/">World 2</a>). The series uses biome-style ladders,
  and this game’s own area names and thresholds are shown in its world UI — those are authoritative and shift with
  patches, so we track the <em>model</em> here rather than paste stale tables:</p>
  <ol class="steps">
    <li><b>Start area</b>Your first food tier and pads live here. Goal: leave it as fast as distance allows.</li>
    <li><b>First far areas</b>Better luck ranges, fancier friends, your first real cash curve. Match each area’s food tier before farming it hard.</li>
    <li><b>Mid worlds</b>Mutation hunting becomes real here — depth plus quality is the recipe (<a href="__SITE__/mutations/">mutation guide</a>).</li>
    <li><b>Deep areas</b>Colossal-sized friends and the top food tiers. Everything you learned about matching food to reach applies at maximum stakes.</li>
  </ol>
</section>

<section class="block">
  <h2>Matching food to reach — the working pattern</h2>
  <div class="tablewrap"><table>
    <tr><th>Your situation</th><th>Food move</th></tr>
    <tr><td>Just unlocked an area</td><td>Buy its food tier immediately — best cash sink on arrival</td></tr>
    <tr><td>Friends feel weak for the area</td><td>Food quality gap — one tier up on the same reach</td></tr>
    <tr><td>Power spiked this session</td><td>Re-test reach, then buy the new area’s tier before farming the old one</td></tr>
    <tr><td>Cash short before a gate</td><td>Stop buying food; train (<a href="__SITE__/throw-power/">free reps</a>) and sell duplicate friends</td></tr>
    <tr><td>Planning to log off</td><td>Equip the best food you own on top pads first — offline earnings scale with setup</td></tr>
  </table></div>
</section>

<section class="block">
  <h2>Offline income: the free money setting</h2>
  <p>Placed Chiikawas keep earning while you are logged off — the game advertises it in its own description. The
  pre-logoff checklist takes one minute:</p>
  <ul class="checklist">
    <li><b>Fill every pad</b> — an empty pad earns nothing overnight</li>
    <li><b>Top earners on top pads</b> — rotate your best income units in before quitting</li>
    <li><b>Best food equipped</b> — food boosts offline earnings too</li>
    <li><b>Log off after a placing session</b> — quitting right after new arrivals is the timing that pays</li>
  </ul>
</section>

<section class="block">
  <h2>Cash-flow plan by stage</h2>
  <div class="tablewrap"><table>
    <tr><th>Stage</th><th>Cash priority</th></tr>
    <tr><td><b>First session</b></td><td>Pad fill → starter food → first bar upgrade</td></tr>
    <tr><td><b>Early game</b></td><td>Food tier for each area you unlock, in order — nothing else</td></tr>
    <tr><td><b>Mid game</b></td><td>Food + bar upgrades in alternation; save lump sums for area arrivals</td></tr>
    <tr><td><b>Deep game</b></td><td>Top food tiers for mutation hunting; showpiece pads for colossals</td></tr>
  </table></div>
</section>

<section class="block" id="faq">
  <h2>Foods &amp; Areas FAQ</h2>
  <details class="faq"><summary>What is the best food in Throw Food for Chiikawas?</summary><div class="faq-body">The best food for <em>you</em> is the top tier you can throw into consistently. Names and prices live in the in-game shop and change with patches — the buying rules above are what stays true.</div></details>
  <details class="faq"><summary>Should I save cash for a far area’s food?</summary><div class="faq-body">No — food you cannot reach yet has zero value, and cash in hand funds the training that gets you there. Buy in order of reach.</div></details>
  <details class="faq"><summary>Do areas reset my progress?</summary><div class="faq-body">No — pads, cash and collection carry forward. A new world adds on top of your current setup; your old earners just become the baseline.</div></details>
  <details class="faq"><summary>Does food quality affect mutations?</summary><div class="faq-body">Yes — deep areas plus the best affordable food is the standard mutation recipe. See the <a href="__SITE__/mutations/">mutation hunting loop</a>.</div></details>
</section>
'''

TIER_LIST = '''
<nav class="crumbs"><a href="__SITE__/">Home</a><span class="sep">›</span>Tier List</nav>
<section class="hero"><p class="eyebrow">Priority rankings · Re-checked every patch</p>
  <h1 class="page-title">Throw Food for Chiikawas Tier List (November 2026)</h1>
  <p class="updated">Last updated: <b>November 28, 2026</b> · game version of November 27, 2026</p>
</section>

<p>Most “tier lists” for week-old games rank characters with invented numbers. This one is honest about the state of
the game: per-character values are still shifting patch to patch (most recently November 27, 2026), so we rank what
is verifiable and useful today — <strong>your upgrade priorities</strong> — and the character/mutation value table
lands here once the meta stabilizes.</p>

<section class="block">
  <h2>The ranking criteria</h2>
  <div class="tablewrap"><table>
    <tr><th>Criterion</th><th>Question it answers</th></tr>
    <tr><td><b>Income acceleration</b></td><td>How fast does this raise steady $/s — including offline?</td></tr>
    <tr><td><b>Reach unlocks</b></td><td>Does it help food land in higher-luck areas?</td></tr>
    <tr><td><b>Flexibility</b></td><td>Is it useful across early, mid and late sessions?</td></tr>
    <tr><td><b>Waste risk</b></td><td>Can it stall your distance or food quality if bought early?</td></tr>
  </table></div>
</section>

<section class="block">
  <h2>S tier — do these first, always</h2>
  <ul class="checklist">
    <li><b>Place every friend on a pad</b> — the highest $/s per cash spent in the entire game is a filled pad</li>
    <li><b>Train Throw Power when food falls short of an area</b> — distance gates everything (<a href="__SITE__/throw-power/">how</a>)</li>
    <li><b>Buy food matching your current reach</b> — quality on the area you can hit (<a href="__SITE__/foods-and-areas/">rules</a>)</li>
    <li><b>Learn Perfect Throw timing</b> — free distance on every throw for the rest of the game</li>
  </ul>
</section>

<section class="block">
  <h2>A tier — strong once the basics are set</h2>
  <ul class="checklist">
    <li><b>Upgrade the pull-up bar you actually use</b> — multiplies the free XP machine</li>
    <li><b>Push into new areas as soon as the 10-throw test passes</b> (<a href="__SITE__/world-2/">readiness</a>)</li>
    <li><b>Sell duplicate friends for lump sums</b> — funds area arrivals</li>
    <li><b>Watch for codes after patches</b> — none verified yet (<b>Nov 28, 2026</b>), but the first wave is a free boost (<a href="__SITE__/codes/">tracker</a>)</li>
  </ul>
</section>

<section class="block">
  <h2>B tier — useful, not urgent</h2>
  <ul class="checklist">
    <li><b>Cosmetic base flair</b> — fun, zero progression</li>
    <li><b>Hoarding every low-tier friend</b> — pads are limited; rotation beats hoarding (<a href="__SITE__/all-chiikawas/">collection guide</a>)</li>
    <li><b>Spreading cash across all shop rows</b> — a little everywhere stalls everywhere</li>
    <li><b>Automation scripts</b> — B-tier <em>at best</em>, and only “for alts”; on your main it is a ban risk, not a strategy</li>
  </ul>
</section>

<section class="block">
  <h2>C tier — avoid early</h2>
  <ul class="checklist">
    <li><b>Ignoring offline income setup</b> — the only upgrade that earns while you sleep</li>
    <li><b>Chasing mutations before you can reach their areas</b> — odds floor is capped by reach (<a href="__SITE__/mutations/">why</a>)</li>
    <li><b>Copying price tables from unrelated games</b> — different game, different numbers</li>
    <li><b>Buying Robux shortcuts before understanding the loop</b> — cash cannot buy distance</li>
  </ul>
</section>

<section class="block">
  <h2>Priority orders by stage</h2>
  <h3>First session</h3>
  <p><b>Throw for distance → place every arrival → train pull-ups when broke → buy food for the area you can hit →
  repeat.</b></p>
  <h3>Mid to late game</h3>
  <p><b>Power spike → re-test reach → buy the new area’s food tier → place newcomers → sell dupes → chase mutations
  at depth → offline setup before every logoff.</b></p>
</section>

<section class="block">
  <h2>How to re-rank after a patch</h2>
  <p>Patches (most recently November 27, 2026) shift economy, training and attract tables. The re-ranking rule that
  survives every patch: <strong>whichever option shortens the time to your next area climbs the list.</strong> If a
  patch made training cheaper, power climbs; if food prices dropped, quality climbs. Everything else follows.</p>
</section>

<section class="block" id="faq">
  <h2>Tier list FAQ</h2>
  <details class="faq"><summary>Why is there no character tier list yet?</summary><div class="faq-body">Because per-character income values are not published and rebalance with patches, a “character tier list” made this early would be fiction. The moment the meta settles and community data converges, the character and mutation value table goes up on this page — with sources.</div></details>
  <details class="faq"><summary>What is the best upgrade in the game?</summary><div class="faq-body">A filled pad. No cash purchase in the game converts to $/s faster than placing a friend on an empty pad — which is why it is S tier permanently.</div></details>
  <details class="faq"><summary>Are Robux purchases worth it?</summary><div class="faq-body">Cash cannot buy distance, and distance is the gate. Robux that converts to food-for-your-reach is fine; Robux spent before you understand the loop is C tier.</div></details>
  <details class="faq"><summary>Do codes change the tier list?</summary><div class="faq-body">Codes (none verified as of <b>November 28, 2026</b>) typically give cash — which lands on food and pads, both already S tier. They accelerate the same order rather than reshuffle it.</div></details>
</section>
'''

PRIVACY = '''
<nav class="crumbs"><a href="__SITE__/">Home</a><span class="sep">›</span>Privacy</nav>
<section class="hero"><h1 class="page-title">Privacy Policy</h1>
<p class="updated">Last updated: <b>November 29, 2026</b></p></section>

<section class="block">
<p>This site (<b>throwfoodforchiikawas.site</b>) is a static fan wiki about the Roblox game Throw Food for Chiikawas.
We keep data collection minimal by design.</p>
<h3>What we collect ourselves</h3>
<p><b>Nothing directly.</b> The site runs no accounts, no comment systems and no contact forms.</p>
<h3>Analytics (Google Analytics 4)</h3>
<p>On our production domains only, we load <b>Google Tag Manager</b> (container <code>GTM-TZ2WZL88</code>), which runs
<b>Google Analytics 4</b> to measure aggregate usage: pages viewed, referrers, approximate country, device/browser
type and session counts.</p>
<ul class="checklist">
  <li><b>Google sets cookies</b> (<code>_ga</code>, <code>_ga_*</code>) in your browser for this measurement</li>
  <li><b>We only see aggregate statistics</b> — never your identity, your account, or any Roblox data</li>
  <li>Google processes this data under its own <a href="https://policies.google.com/privacy" rel="nofollow noopener" target="_blank">Privacy Policy</a></li>
  <li><b>You can opt out</b> with Google's <a href="https://support.google.com/analytics/answer/181881" rel="nofollow noopener" target="_blank">Analytics opt-out browser add-on</a> or your browser's cookie settings</li>
</ul>
<h3>Where analytics never loads</h3>
<p>The analytics loader checks the site address at runtime and <b>never injects the script or sends any request</b>
when you visit from <code>localhost</code> / <code>127.0.0.1</code> / <code>::1</code>, private-network addresses,
<code>*.local</code> hostnames, <code>file:</code> pages, or non-production preview URLs (such as
<code>*.pages.dev</code>).</p>
<h3>Advertising (native banner ads)</h3>
<p>On our production domains only, each page shows a <b>native banner ad</b> at the top of the page, served by a
third-party advertising network (script loaded from <code>bauval.org</code>, container
<code>container-7bacd27…</code>). When it loads, the network may use cookies or similar identifiers to select,
display and measure ads.</p>
<ul class="checklist">
  <li><b>Same guard as analytics:</b> the ad script is injected and requested <b>only on production hosts</b> —
  never on <code>localhost</code>, private addresses, <code>file:</code> pages or preview URLs</li>
  <li><b>Ads are third-party content</b> — clicking one takes you to an external site whose own practices apply;
  we do not control or endorse advertised offers</li>
  <li><b>You can block them</b> with an ad blocker or your browser's cookie settings; the page hides the empty
  slot and works fine without ads</li>
</ul>
<h3>Other third-party requests</h3>
<ul class="checklist">
  <li><b>Roblox statistics</b> — pages with a “playing now” counter fetch a public player count directly from a
  public Roblox API mirror when the page loads. This request happens in your browser and sends no personal data
  from us.</li>
  <li><b>Cloudflare</b> — the site is served through Cloudflare, whose standard network logging applies.</li>
</ul>
<h3>External links</h3>
<p>Links to Roblox (the game, the developer group) leave this site and follow Roblox’s own privacy practices.</p>
<h3>Children</h3>
<p>The site is informational and collects no accounts or identifiers of its own. Analytics cookies and third-party
advertising are described above. The site is intended for readers 13+, consistent with Roblox’s own age guidance.</p>
<h3>Contact</h3>
<p>Questions about this policy: use the contact channel listed on the site’s repository or the operator’s profile.</p>
</section>
'''

TERMS = '''
<nav class="crumbs"><a href="__SITE__/">Home</a><span class="sep">›</span>Terms</nav>
<section class="hero"><h1 class="page-title">Terms of Use</h1>
<p class="updated">Last updated: <b>November 28, 2026</b></p></section>

<section class="block">
<p>By using <b>throwfoodforchiikawas.site</b> you agree to the following.</p>
<h3>Nature of this site</h3>
<p>This is an <strong>unofficial fan-made wiki</strong>. It is not affiliated with, endorsed by, or sponsored by
Roblox Corporation, the Chiikawa rights holders, or the game’s developer group (“Chiikawa Unofficial”). Chiikawa and
related characters are the property of their respective owners.</p>
<h3>Accuracy</h3>
<p>Game guides reflect the game version current at the “last updated” date shown on each page. Games change; verify
in-game where it matters. We do not invent codes, odds or prices — where data is unverified, the pages say so.</p>
<h3>No guarantee</h3>
<p>The site is provided “as is”, without warranties of any kind. We are not liable for decisions made based on its
content, including in-game spending.</p>
<h3>Acceptable use</h3>
<p>Do not scrape, republish or mirror site content without attribution and a link. Automation that violates Roblox’s
Terms of Use is never endorsed here.</p>
<h3>Changes</h3>
<p>These terms may be updated; the date above reflects the current version.</p>
</section>
'''

PAGE_404 = '''
<section class="hero" style="text-align:center;padding:70px 0">
  <p style="font-size:80px;margin:0">🍡</p>
  <h1 class="page-title">This page rolled out of the runway</h1>
  <p class="lede" style="margin:0 auto 24px">The URL you threw didn’t land in any area. Head back to the wiki and
  re-throw.</p>
  <div class="cta-row" style="justify-content:center">
    <a class="btn big" href="__SITE__/">🏠 Back to the wiki</a>
    <a class="btn ghost big" href="__SITE__/codes/">🎟️ Check codes</a>
  </div>
</section>
'''

# (key, path, title, description)
EN_PAGES_META = [
    ("home", "/", "Throw Food for Chiikawas Wiki | Codes, Guides & Mutations (2026)",
     "Unofficial Throw Food for Chiikawas wiki: verified codes status, Throw Power training, foods & area order, all Chiikawas, mutations and World 2 — accurate, not padded."),
    ("codes", "/codes/", "Throw Food for Chiikawas Codes – Verified List (November 2026)",
     "Are there Throw Food for Chiikawas codes? Verified status as of Nov 28, 2026, where codes appear first, redeem steps and fake-code warnings."),
    ("all-chiikawas", "/all-chiikawas/", "All Chiikawas – Full Collection Guide | Throw Food for Chiikawas",
     "How collecting works in Throw Food for Chiikawas: the cast, fancy variants, mutation layers and the fastest collection strategy — no invented roster."),
    ("mutations", "/mutations/", "Throw Food for Chiikawas Mutations & Colossal Sizes Guide",
     "What mutations are in Throw Food for Chiikawas, the three prerequisite dials, the hunting loop, colossal sizes and keep-vs-sell rules."),
    ("world-2", "/world-2/", "Throw Food for Chiikawas World 2 – How to Unlock & Requirements",
     "How World 2 unlocks in Throw Food for Chiikawas: distance-only gating, the 10-perfect-throw test, prep checklist and what changes in a new world."),
    ("throw-power", "/throw-power/", "Throw Food for Chiikawas Throw Power – Training & Perfect Throw",
     "How to increase Throw Power in Throw Food for Chiikawas: pull-up bar training, bonus prompts, Perfect Throw timing and stall diagnosis."),
    ("foods-and-areas", "/foods-and-areas/", "Throw Food for Chiikawas Foods & Areas – Unlock Order & Best Food",
     "Foods and areas in Throw Food for Chiikawas: the two progression axes, four food-buying rules, area progression and offline income setup."),
    ("tier-list", "/tier-list/", "Throw Food for Chiikawas Tier List – Best Priorities (Nov 2026)",
     "Throw Food for Chiikawas tier list: S/A/B/C upgrade priorities by stage, ranking criteria, and how to re-rank after patches. Updated Nov 2026."),
    ("privacy", "/privacy/", "Privacy Policy | Throw Food for Chiikawas Wiki",
     "Privacy policy for throwfoodforchiikawas.site — no accounts; aggregate analytics and third-party ads load on production hosts only."),
    ("terms", "/terms/", "Terms of Use | Throw Food for Chiikawas Wiki",
     "Terms of use for throwfoodforchiikawas.site — unofficial fan wiki disclaimer and site rules."),
]
