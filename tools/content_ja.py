# -*- coding: utf-8 -*-
"""Japanese page bodies for throwfoodforchiikawas.site (original writing).

Placeholders replaced by build.py: __SITE__ __GAME_URL__ __GROUP_URL__ __LIVE__
"""

SNAPSHOT_NOTE = (
    '<p class="stat-note"><span id="live-note">2026年11月28日時点の数値です。対応ブラウザでは'
    '「現在のプレイヤー数」は Roblox API からリアルタイム取得します</span></p>'
)

STATSBAR = '''
<div class="stats">
  <div class="stat"><b id="live-playing" data-locale="ja-JP">9,178</b><span>現在のプレイヤー数</span></div>
  <div class="stat"><b>166万+</b><span>累計プレイ数</span></div>
  <div class="stat"><b>1.78万+</b><span>お気に入り</span></div>
  <div class="stat"><b>約98%</b><span>高評価率</span></div>
  <div class="stat"><b>5人</b><span>サーバー最大人数</span></div>
  <div class="stat"><b>11月27日</b><span>最終アップデート</span></div>
</div>
__LIVE__
'''

HOME = '''
<section class="hero">
  <p class="eyebrow">非公式ファン攻略Wiki · 2026年11月28日確認</p>
  <h1>ちいかわに食べ物を投げる 攻略Wiki</h1>
  <p class="lede">Robloxの人気ゲーム<strong>「ちいかわに食べ物を投げる」（Throw Food for Chiikawas）</strong>の
  日本語攻略まとめ。コード（引き換えコード）の最新状況、投げ方・パワーの上げ方、食べ物とエリアの解放順序、
  図鑑・ティアリストまで、データを作らず「確認できた事実だけ」で書いています。</p>
  <div class="cta-row">
    <a class="btn big" href="__GAME_URL__" rel="nofollow noopener" target="_blank">▶️ Robloxで遊ぶ</a>
    <a class="btn ghost big" href="__SITE__/ja/codes/">🎟️ コード一覧（本日確認）</a>
    <a class="btn ghost big" href="#kaisho">⚡ 初心者の進め方</a>
  </div>
  __STATSBAR__
</section>

<section class="block" id="about">
  <h2>ちいかわに食べ物を投げるとは？</h2>
  <p class="sub">2026年11月に急拡大中の、ちいかわ風の「食べ物投げ」コレクションシミュレーター。</p>
  <p>「ちいかわに食べ物を投げる」はRobloxの無料<strong>シミュレーション／タイクーン</strong>ゲームです。
  かわいい食べ物をできるだけ遠くへ投げ、着地点に集まったちいかわたちを仲間にして拠点に設置すると、
  <strong>オフライン中でも</strong>お代わりなくお金が増えていきます。エリアを深く進むほどレアで華やかな
  仲間が登場し、最終的には特別なミューテーション（突然変異）や巨大サイズの仲間が狙えるようになります。</p>
  <div class="tablewrap"><table>
    <tr><th>基本情報</th><th>詳細</th></tr>
    <tr><td><b>開発元</b></td><td><a href="__GROUP_URL__" rel="nofollow noopener" target="_blank">Chiikawa Unofficial</a>（Robloxグループ・メンバー14万人超）</td></tr>
    <tr><td><b>プラットフォーム</b></td><td>Roblox — PC / スマホ / タブレット / コンソール</td></tr>
    <tr><td><b>ジャンル</b></td><td>シミュレーション / タイクーン</td></tr>
    <tr><td><b>公開日</b></td><td>2026年11月8日 · 最終アップデート 2026年11月27日</td></tr>
    <tr><td><b>料金</b></td><td>基本無料（一部Roblox課金あり）</td></tr>
    <tr><td><b>サーバー人数</b></td><td>最大5人</td></tr>
    <tr><td><b>英語名</b></td><td>Throw Food for Chiikawas</td></tr>
    <tr><td><b>公式ラインナップか</b></td><td>いいえ — ファン制作の非公式ゲームです</td></tr>
  </table></div>
  <p class="langnote">※「ちいかわに食べ物を投げる」の表記ゆれ（「ちいかに食べ物を投げる」「チイカワに食べ物を投げる」など）で検索して来られた方も、このページがそのゲームの攻略Wikiです。TikTokでは平仮名の「ちいかに食べ物を投げる」表記でも拡散されています。</p>
</section>

<section class="block">
  <h2>基本ループ：7ステップ</h2>
  <p class="sub">このゲームの進行はすべてこの循環に入ります。詰まったら、どれかのステップが弱っていないか確認してください。</p>
  <ol class="steps">
    <li><b>食べ物をできるだけ遠くへ投げる</b>飛距離はThrow Power（投げる力）＋パーフェクト投げのタイミングで決まります。着地点がエリアの入り口です。</li>
    <li><b>ちいかわを引き寄せる</b>着地点の近くに現れた仲間が拠点へ歩いてきます。レアな仲間ほど、深いエリア＋良い食べ物が必要です。</li>
    <li><b>拠点のパッドに設置する</b>設置した仲間は1秒ごとにお金を生みます。空きパッドは収入ゼロ — まず全パッド埋めが最優先です。</li>
    <li><b>オフラインでも稼ぎ続ける</b>主要メンバーはログアウト後もお金を生産します。設置し終わってからログアウトするのが基本マナーです。</li>
    <li><b>プルアップバーでThrow Powerを鍛える</b>反復は無料。×2ボーナスの逃しは無料XPの損失です。パワーが上がると遠いエリアに届くようになります。</li>
    <li><b>届く範囲に合った食べ物を買う</b>食べ物は「誰が来るか」、距離は「どこへ投げられるか」を決めます。届ける先に合った食べ物だけ買いましょう。</li>
    <li><b>新しいエリア・ミューテーションを狙う</b>エリアが進むほどレア度・収入・変異確率が上がり、ループが強くなっていきます。</li>
  </ol>
</section>

<section class="block">
  <h2>攻略カテゴリ</h2>
  <p class="sub">検索されがちな疑問ごとに、1ページ1テーマでまとめています。</p>
  <div class="hubs">
    <a class="hub" href="__SITE__/ja/codes/"><span class="ico pink">🎟️</span><span><b>コード一覧</b><span>最新のコード状況と引き換え手順、偽コードの見分け方。配布当日に更新。</span></span></a>
    <a class="hub" href="__SITE__/ja/throw-power/"><span class="ico pink">💪</span><span><b>投げ方・パワーの上げ方</b><span>プルアップバー鍛錬、パーフェクト投げのコツ、伸びない時の診断表。</span></span></a>
    <a class="hub" href="__SITE__/ja/foods-and-areas/"><span class="ico blue">🍡</span><span><b>食べ物とエリア</b><span>2本の成長軸、食べ物の賢い買い方、エリア解放の仕組みとオフライン収入。</span></span></a>
    <a class="hub" href="__SITE__/ja/tier-list/"><span class="ico yellow">🏆</span><span><b>ティアリスト</b><span>序盤・中盤・終盤の優先度ランキング。パッチごとに見直し。</span></span></a>
    <a class="hub" href="__SITE__/codes/"><span class="ico blue">🌐</span><span><b>English Wiki</b><span>コード・図鑑・ミューテーション・World 2まで網羅した英語版。</span></span></a>
    <a class="hub" href="__GAME_URL__" rel="nofollow noopener" target="_blank"><span class="ico green">▶️</span><span><b>Robloxで遊ぶ</b><span>Chiikawa Unofficial公式ゲームページ。基本無料。</span></span></a>
  </div>
</section>

<section class="block" id="kaisho">
  <h2>初心者の進め方：初回セッション</h2>
  <ol class="steps">
    <li><b>まず距離。見た目より飛距離</b>最初の仕事は次のエリアの入り口に届くこと。メーターを集中して、パーフェクト投げを意識しましょう。</li>
    <li><b>来た仲間は全員設置</b>パッドを空けないこと。序盤の収入は「設置数」で決まります。</li>
    <li><b>お金がないときはバーで鍛錬</b>反復は無料なので、待ち時間はすべてThrow Powerに変換できます。</li>
    <li><b>届く範囲の食べ物を一つずつ強化</b>棚の一番良いものではなく、「今届くエリア」に合う一番良いものを。</li>
    <li><b>次のエリアを解放する</b>鍛錬→パーフェクト投げで安定して届く→そのエリアの食べ物を買う、の順番です。</li>
    <li><b>設置が終わってからログアウト</b>オフライン収入は立派な戦力です。切り上げ方も戦略のうち。</li>
  </ol>
</section>

<section class="block" id="faq">
  <h2>よくある質問</h2>
  <details class="faq"><summary>「ちいかわに食べ物を投げる」は公式のちいかわゲームですか？</summary><div class="faq-body">いいえ。Robloxグループ「Chiikawa Unofficial」によるファン制作のゲームです。ちいかわの作者・出版社、Roblox社とは無関係で、当Wikiも開発元とは独立した非公式サイトです。</div></details>
  <details class="faq"><summary>現在、コード（引き換えコード）はありますか？</summary><div class="faq-body"><b>2026年11月28日時点で確認できたコードは0件</b>です。ゲーム内に引き換えUIがまだなく、開発グループの告知もありません。初配布があれば<a href="__SITE__/ja/codes/">コード一覧ページ</a>に即日掲載します。</div></details>
  <details class="faq"><summary>食べ物を遠くへ飛ばすには？</summary><div class="faq-body">2つの要因：プルアップバーで上げる<strong>Throw Power</strong>と、リリースメーターの<strong>パーフェクト投げ</strong>です。雑なリリースの高パワーより、きれいなパーフェクト連発のほうが飛びます。詳細は<a href="__SITE__/ja/throw-power/">投げ方ガイド</a>へ。</div></details>
  <details class="faq"><summary>エリア（World 2）はどうやって解放する？</summary><div class="faq-body">解放条件は<strong>投げた飛距離だけ</strong>です。購入もクエストもメニュー操作も不要で、安定して着地すれば先へ進めます。<a href="__SITE__/ja/throw-power/">準備チェックリスト</a>付きの解説は投げ方ガイドにあります。</div></details>
  <details class="faq"><summary>オフラインでもお金は増えますか？</summary><div class="faq-body">はい。公式説明にも「even offline（オフラインでも）」と明記されています。設置済みの仲間がログアウト中も収入を生みます。ゲーム自体はオンラインのRoblox作品です。</div></details>
  <details class="faq"><summary>自動化スクリプトは使っても大丈夫？</summary><div class="faq-body">推奨しません。Roblox利用規約に違反しアカウント停止のリスクがありますし、「コード生成ツール」は詐欺です。当Wikiの攻略はすべて通常プレイで再現できます。</div></details>
  <details class="faq"><summary>どの食べ物を買うべき？</summary><div class="faq-body">常に「<strong>今届いているエリア</strong>」に合う一番良い食べ物です。届かないエリア用の食べ物はこのジャンル最大の無駄遣いです。<a href="__SITE__/ja/foods-and-areas/">食べ物とエリア</a>にルールをまとめました。</div></details>
</section>
'''

CODES = '''
<nav class="crumbs"><a href="__SITE__/ja/">ホーム</a><span class="sep">›</span>コード一覧</nav>
<section class="hero"><p class="eyebrow">コード情報 · 毎日確認</p>
  <h1 class="page-title">ちいかわに食べ物を投げる コード一覧【2026年11月】</h1>
  <p class="updated">最終確認：<b>2026年11月28日</b> · ゲームの最終更新 2026年11月27日</p>
</section>

<div class="callout amber"><b class="tag">現在の状況</b>
  <p><b>確認できた有効コード：0件。</b>2026年11月28日時点で、ちいかわに食べ物を投げるのプロモコードは
  公開・確認どちらもされていません。ゲーム内にまだ引き換えUIが実装されておらず、開発グループからのコード告知もありません。</p>
  <p>期限切れコードの確定情報もまだありません。このページは公式情報源を毎日チェックし、初配布の日は当日中に表を更新します。</p>
</div>

<div class="tablewrap"><table>
  <tr><th>コード</th><th>報酬</th><th>状態</th><th>追加日</th></tr>
  <tr><td colspan="4" style="text-align:center;color:var(--muted)">まだ配布なし — 未確認のコードは載せません。このページをブックマークして更新を待ってください。</td></tr>
</table></div>

<section class="block">
  <h2>なぜこのページを信頼できるのか</h2>
  <p>新作ゲームには数日以内に偽コード動画が溢れます。このページは<strong>ゲーム自体で確認できたコードだけ</strong>を掲載します。</p>
  <ul class="checklist">
    <li>公式<a href="__GAME_URL__" rel="nofollow noopener" target="_blank">Robloxゲームページ</a>（説明文・更新情報）と照合</li>
    <li>開発グループのshout（告知）と照合</li>
    <li>ゲーム内で実際に引き換え可能なものだけ掲載 — 類似ゲームからのコピペ禁止</li>
    <li>プレースホルダーの捏造はしない。0件と書いてある日は本当に0件です</li>
  </ul>
</section>

<section class="block">
  <h2>コードが最初に出る場所</h2>
  <ol class="steps">
    <li><b>ゲーム内の「Codes」ボタン</b>本作は公開時に引き換えUIがありませんでした。このジャンルでは序盤パッチで追加されるのが定番 — アップデート通知のたびにショップ横を確認しましょう。</li>
    <li><b>開発グループのページ</b><a href="__GROUP_URL__" rel="nofollow noopener" target="_blank">Chiikawa Unofficial</a>はグループshoutで節目やイベントを告知します。配布を最速で察知できる場所です。</li>
    <li><b>ゲーム説明文</b>更新日に説明文へ「🎉 10K CODE!」のように追記する開発者も多く、当Wikiが毎日監視しています。</li>
  </ol>
</section>

<section class="block">
  <h2>コードの引き換え方法（UI実装後の手順）</h2>
  <p class="sub">このジャンルの標準フローです。「Codes」ボタンが追加された日からそのまま使えます。</p>
  <ol class="steps">
    <li><b>ゲームに参加する</b>Robloxでちいかわに食べ物を投げるを起動し、拠点を読み込みます。</li>
    <li><b>Codes／Shop／Giftボタンを探す</b>画面サイドまたはショップメニュー内。アップデート直後に追加されることが多いです。</li>
    <li><b>ボタンを開いてコードを貼り付け</b>大文字小文字が区別されるため、手打ちよりコピペが安全です。</li>
    <li><b>報酬を受け取る</b>コードは1アカウント1回。「invalid / already redeemed」と出たら期限切れか使用済みです。</li>
  </ol>
</section>

<section class="block">
  <h2>初配布で来そうなコードの型</h2>
  <p class="sub">約束ではなくジャンル慣例 — 同系「食べ物投げ」シリーズでよく見られるパターンです。</p>
  <div class="tablewrap"><table>
    <tr><th>予想パターン</th><th>想定報酬</th></tr>
    <tr><td><b>RELEASE</b> / <b>LAUNCH</b></td><td>リリース記念の現金またはスターター食材</td></tr>
    <tr><td><b>UPDATE1</b> / <b>UPDATE2</b>…</td><td>パッチ記念の現金</td></tr>
    <tr><td><b>MILESTONE</b> / 訪問数・高評価数</td><td>10K／50K／100K突破ボーナス</td></tr>
    <tr><td><b>DISCORD</b> / SNSハンドル</td><td>コミュニティ配布コード</td></tr>
    <tr><td><b>SORRY</b> / 不具合対応</td><td>障害・パッチ不具合のお詫び現金</td></tr>
  </table></div>
  <p>配布が始まったら、最初の分は<a href="__SITE__/ja/foods-and-areas/">今届くエリアに合う食べ物</a>に充てるのがこのジャンルの鉄板です。何に優先して使うかは<a href="__SITE__/ja/tier-list/">優先度ティアリスト</a>、飛距離そのものを伸ばしたいなら<a href="__SITE__/ja/throw-power/">投げ方ガイド</a>を参照してください。</p>
</section>

<section class="block">
  <h2>偽コード・詐欺に注意</h2>
  <div class="callout blue"><b class="tag">安全情報</b>
    <p><b>「コードジェネレーター」系サイト・ソフトは100%詐欺です。</b>Robloxのコードはただの文字列。生成する仕組みは存在せず、インストールや「認証」を求めてくるものはログイン情報や端末を狙っています。</p>
    <p><b>類似ゲームのコードは無効です。</b>開発元の他の食べ物投げ作品ではコードプールが別管理のため、兄弟作品で有効なコードは本作で「invalid」になります。</p>
    <p><b>「自動引き換え」スクリプトは規約違反です。</b>10秒で手に入るコードのためにアカウント全体を賭けることになります。</p>
  </div>
</section>

<section class="block" id="faq">
  <h2>コードに関するFAQ</h2>
  <details class="faq"><summary>なぜまだコードがないのですか？</summary><div class="faq-body">公開からまだ数週間で、引き換えUI自体が未実装のためです。タイクーン系では最初の数アップデート内にCodesボタンが追加され、その後節目で配布が始まるのが定番です。毎日確認しています。</div></details>
  <details class="faq"><summary>初配布はいつ頃？</summary><div class="faq-body">定番のきっかけは：訪問数・高評価の節目（本作は3週間で160万訪問突破）、大型コンテンツ更新、サーバー障害のお詫び。グループshoutかこのページをチェックしてください。</div></details>
  <details class="faq"><summary>コードには期限がありますか？</summary><div class="faq-body">通常はあります。ジャンルのコードは数日〜配布枠上限で無効化されることが多く、だからこそ上の表は「追加日」と「状態」を付けて管理します。</div></details>
  <details class="faq"><summary>YouTubeで見たコードが使えないのは？</summary><div class="faq-body">新作のコード動画の多くは、兄弟ゲームのコード流用や再生数狙いの捏造です。上の表に載っていないものは未確認として扱い、「コードを得るためのダウンロード」は絶対にしないでください。</div></details>
</section>
'''

THROW_POWER = '''
<nav class="crumbs"><a href="__SITE__/ja/">ホーム</a><span class="sep">›</span>投げ方・パワーの上げ方</nav>
<section class="hero"><p class="eyebrow">鍛錬ガイド</p>
  <h1 class="page-title">ちいかわに食べ物を投げる 投げ方・パワーの上げ方</h1>
  <p class="updated">最終更新：<b>2026年11月28日</b></p>
</section>

<p>Throw Power（投げる力）は飛距離を決めるステータスで、=どのエリアに届くか を決める数字です。公式の説明も
明快で「<strong>プルアップバーで鍛えてThrow Powerを上げる</strong>」。このガイドでは鍛錬ループ、飛距離を
掛け算するパーフェクト投げ、そして「どっちが足りないのか」の見分け方まで解説します。</p>

<section class="block">
  <h2>Throw Powerの役割</h2>
  <p>Throw Powerが上がる → 食べ物が遠くへ飛ぶ → エリアが広がる → レア仲間・良い引き・大きな収入。
  飛距離はこのゲームの成長軸2本のうちの1本（もう1本は<a href="__SITE__/ja/foods-and-areas/">食べ物の質</a>）で、
  すべての門を守っているのはこちらです。</p>
</section>

<section class="block">
  <h2>プルアップバー：無料XPマシンの使い方</h2>
  <ol class="steps">
    <li><b>拠点のトレーニング台を探す</b>パッドまたは破線のリングで表示されています。乗ると反復が始まります。</li>
    <li><b>反復は無料</b>1回ごとのお金はかかりません。課金が必要なのはバー本体のアップグレードだけ。資金不足ならまず鍛錬です。</li>
    <li><b>ボーナスを取りこぼさない</b>数秒ごとに×2・追加反復のポップアップが出ます。逃した分は無料XPの損失 — 鍛錬の技術はここに集約されます。</li>
    <li><b>使っているバーだけアップグレード</b>バーは段階式で、上位台ほど伸びが掛け算されます。今使っている台で反復が遅く感じたら次の台へ。</li>
    <li><b>放置鍛錬を組み込む</b>半見しながらでも反復は続きます。先に<a href="__SITE__/ja/foods-and-areas/">オフライン収入</a>を整えてから鍛錬ブロックへ。</li>
  </ol>
</section>

<section class="block">
  <h2>パーフェクト投げ：エンジンのターボ</h2>
  <p>リリースメーターは、パワーの何%が飛距離に変換されるかを決めます。きれいなタイミングなら中程度の
  ステータスでも長距離が出せ、雑なリリースは高いステータスを無駄にします。原則はシンプル：</p>
  <div class="callout green"><b class="tag">基本原則</b>
    <p><b>中パワー＋きれいなパーフェクト ＞ 高パワー＋雑なリリース。</b>パワーがエンジン、パーフェクト投げがターボです。</p>
  </div>
  <h3>10投キャリブレーション</h3>
  <p>鍛錬ブロックの後は、メーターのタイミング<strong>だけ</strong>に集中して10投。最速到達帯を記録してください。
  ステータス画面ではなく、この帯こそが実際の射程です。<a href="__SITE__/ja/throw-power/#readiness">世界解放の適性テスト</a>もこの数字を使います。</p>
</section>

<section class="block">
  <h2>パワーはどれくらいの速度で伸びる？</h2>
  <p>1レベルあたりの正確な伸びはゲーム内設定で、パッチごとに調整されます。ジャンルの参考値としては、
  同系の食べ物投げゲームで<strong>レベル1につき距離+5前後</strong>、メーターのパーフェクトリリースで
  まとまったボーナス、と語られることが多いです。レベルアップのトーストと1セッションの伸びを実測して、
  あなたの数字を基準にしてください — どんなサイトの表より正確です。</p>
</section>

<section class="block">
  <h2>機能する鍛錬のリズム</h2>
  <ol class="steps">
    <li><b>測る</b> — パーフェクト10投で安定到達帯を記録</li>
    <li><b>足りなければ鍛える</b> — 反復＋バー強化で次の門を帯の中へ</li>
    <li><b>届いたら止める</b> — 次エリアへ安定着地できるなら、追加反復より食べ物のほうが得</li>
    <li><b>資金を食べ物へ振る</b> — <a href="__SITE__/ja/foods-and-areas/">届く先に合う食べ物</a>を買って、また循環</li>
  </ol>
</section>

<section class="block">
  <h2>伸びない時の診断表</h2>
  <div class="tablewrap"><table>
    <tr><th>症状</th><th>本当の原因</th><th>対処</th></tr>
    <tr><td>毎回手前に着地する</td><td>パワーかタイミングの問題（食べ物ではない）</td><td>反復追加＋メータードリル</td></tr>
    <tr><td>遠くまで届くのに仲間が弱い</td><td>食べ物の質の問題（距離ではない）</td><td>そのエリアの食べ物を1段階上げる</td></tr>
    <tr><td>パワーは伸びるのに収入が増えない</td><td>パッド空き、または稼ぎ頭の売却</td><td>パッドを埋め直す；<a href="__SITE__/ja/tier-list/">優先度</a>を見直す</td></tr>
    <tr><td>エリアには届くが安定しない</td><td>引き任せ（運）であって適性ではない</td><td>10投中7+まで鍛錬してから進む</td></tr>
  </table></div>
</section>

<section class="block" id="faq">
  <h2>投げ方に関するFAQ</h2>
  <details class="faq"><summary>食べ物で飛距離は伸びますか？</summary><div class="faq-body">いいえ。食べ物は質（誰が来るか）で、飛距離はThrow Powerとパーフェクト投げだけです。「遠くへ飛ばすための食べ物」は序盤の定番ミスです。</div></details>
  <details class="faq"><summary>Roblox課金で早く鍛えられますか？</summary><div class="faq-body">不要です。反復は無料で、ボーナスポップアップの取りこぼしゼロが実は最大の加速要因です。現金でバーを上げるほうが実利的です。無料の資金ブーストが欲しいときは<a href="__SITE__/ja/codes/">コード一覧</a>も毎日チェックしてください（初配布があれば即日更新）。</div></details>
  <details class="faq"><summary>いつ鍛錬を止めて買い物に移るべき？</summary><div class="faq-body">次のエリアへ安定して届けるようになった瞬間です。届く先の食べ物のほうが、1分あたりの進捗で反復より優秀になります。</div></details>
  <details class="faq"><summary>ボーナスはランダムですか？</summary><div class="faq-body">ポップアップは短い間隔で現れます。あなたの仕事は「取りこぼさない」ことだけ。逃した×2は自分で捨てたXPです。</div></details>
</section>
'''

FOODS_AREAS = '''
<nav class="crumbs"><a href="__SITE__/ja/">ホーム</a><span class="sep">›</span>食べ物とエリア</nav>
<section class="hero"><p class="eyebrow">進行ガイド</p>
  <h1 class="page-title">ちいかわに食べ物を投げる 食べ物とエリア解説</h1>
  <p class="updated">最終更新：<b>2026年11月28日</b></p>
</section>

<p>食べ物とエリアはこのゲームの成長軸2本です。<strong>距離は「どこへ投げられるか」、食べ物は「誰が来るか」を
決める。</strong>公式説明も「より良い食べ物を買ってレアなちいかわを引き寄せる」「新エリアにはレアで華やかな
仲間」と明言しています。このガイドは、資金をどちらの軸に・いつ・いくら注ぐかという判断を解説します。</p>

<section class="block">
  <h2>食べ物が実際にすること</h2>
  <ul class="checklist">
    <li><b>同じ着地点からレアな仲間を引き寄せる</b> — 質の軸です</li>
    <li><b>深いエリアでの変異（ミューテーション）確率を上げる</b></li>
    <li><b>オフライン収入を増やす</b> — 装備した食べ物は寝ている間も効きます</li>
    <li><b>飛距離は伸ばしません</b> — 着地点を動かすのは<a href="__SITE__/ja/throw-power/">Throw Power</a>だけ</li>
  </ul>
</section>

<section class="block">
  <h2>食べ物を買う4つのルール</h2>
  <ol class="steps">
    <li><b>届くエリア用に買う</b>届かない先の食材は置物です。まず射程（<a href="__SITE__/ja/throw-power/">鍛錬はこちら</a>）、その後で買い物。何を優先するかは<a href="__SITE__/ja/tier-list/">ティアリスト</a>で確認を。</li>
    <li><b>1回に1つ、意味のあるアップグレード</b>資金を全棚に薄く広げると全部が停滞します。食べ物→使っているバー、の順で集中投資。</li>
    <li><b>買ったら装備する</b>バックパックに入れたままでは何も起きません。「買ったのに効かない」相談の大半はこの装備忘れです。</li>
    <li><b>パワースパイクのたびに見直す</b>射程が変わると食べ物の適正も変わります。昨日の最適が今日の低コスト帯になっていることも。</li>
  </ol>
</section>

<section class="block">
  <h2>エリア解放の仕組み</h2>
  <p>エリアは runway（滑走路）上の区間で、解放条件は<strong>投げた飛距離だけ</strong>です。購入もクエストも
  ありません（<a href="__SITE__/ja/throw-power/#readiness">適性テスト</a>を参照）。シリーズはバイオーム式の
  梯子構造を採用しており、本作のエリア名・距離閾値はゲーム内の世界UIが正式な情報源です — パッチで動くため、
  当Wikiは古い数値を貼らず「仕組み」を解説します：</p>
  <ol class="steps">
    <li><b>スタートエリア</b>最初の食べ物とパッドのある場所。目標は距離が許す限り最速で出ること。</li>
    <li><b>最初の遠エリア</b>引きが良くなり、華やかな仲間、本格的な収入曲線が始まる。開拓前にそのエリアの食べ物を合わせる。</li>
    <li><b>中盤のワールド</b>ここからミューテーション狩りが本格化。深度＋質がレシピです（<a href="__SITE__/ja/foods-and-areas/#mut">変異ガイド（英語版）</a>）。</li>
    <li><b>深部エリア</b>巨大サイズの仲間と最上位の食べ物帯。食べ物と射程の一致を最大スケールで行う段階です。</li>
  </ol>
</section>

<section class="block">
  <h2>食べ物と射程の合わせ方：実践パターン</h2>
  <div class="tablewrap"><table>
    <tr><th>状況</th><th>食べ物の動き</th></tr>
    <tr><td>エリアを解放した直後</td><td>その帯の食べ物をすぐ買う — 到着時最良の資金の使い道</td></tr>
    <tr><td>仲間がエリア相応に見えない</td><td>質の不足 — 同じ射程で1段階上の食べ物へ</td></tr>
    <tr><td>今日パワーが伸びた</td><td>射程を再テスト→新エリアの食べ物を先に買ってから周回</td></tr>
    <tr><td>門の前で資金不足</td><td>買い物停止。鍛錬（無料反復）と重複仲間の売却で資金を作る（配布時は<a href="__SITE__/ja/codes/">コード</a>も活用）</td></tr>
    <tr><td>ログアウト前</td><td>上位置のパッドに最良の食べ物を装備 — オフライン収入はセットアップ次第</td></tr>
  </table></div>
</section>

<section class="block">
  <h2>オフライン収入：タダで入る設定</h2>
  <p>設置した仲間はログアウト中もお金を生みます — 公式説明に明記された仕様です。ログオフ前の1分チェック：</p>
  <ul class="checklist">
    <li><b>全パッド埋め</b> — 空きパッドは一晩ゼロのまま</li>
    <li><b>稼ぎ頭を上位置へ</b> — 切り上げ前に最高収入メンバーを回し入れ</li>
    <li><b>最良の食べ物を装備</b> — オフライン収入も食べ物で伸びます</li>
    <li><b>設置セッション直後にログオフ</b> — 新着仲間の直後が最も払うタイミング</li>
  </ul>
</section>

<section class="block">
  <h2>段階別の資金計画</h2>
  <div class="tablewrap"><table>
    <tr><th>段階</th><th>資金の優先先</th></tr>
    <tr><td><b>初回セッション</b></td><td>パッド埋め → スターター食べ物 → 最初のバー強化</td></tr>
    <tr><td><b>序盤</b></td><td>解放したエリアの食べ物を順番に — それ以外は後回し</td></tr>
    <tr><td><b>中盤</b></td><td>食べ物とバー強化を交互に。エリア到着用のまとまった資金を貯める</td></tr>
    <tr><td><b>終盤</b></td><td>変異狩り用の最上位食べ物。巨大仲間用のショーケースパッド</td></tr>
  </table></div>
</section>

<section class="block" id="faq">
  <h2>食べ物・エリアのFAQ</h2>
  <details class="faq"><summary>一番良い食べ物はどれ？</summary><div class="faq-body">あなたにとっての最善は「<strong>安定して着地できる範囲</strong>」で買える最上位帯です。品名と価格はゲーム内ショップが正式情報源で、パッチで変わります。上の4ルールは変わりません。</div></details>
  <details class="faq"><summary>遠いエリアの食べ物のために貯金すべき？</summary><div class="faq-body">いいえ。届けない食べ物の価値はゼロで、手持ち資金は「届くようにする鍛錬」に回るほうが強いです。射程の順に買ってください。</div></details>
  <details class="faq"><summary>エリアを進むと進行状況はリセットされますか？</summary><div class="faq-body">されません。パッド・資金・図鑑はすべて持ち越しです。新しい世界は現行セットの上に足されます。</div></details>
  <details class="faq"><summary>食べ物の質はミューテーションに影響しますか？</summary><div class="faq-body">はい。深いエリア＋届く範囲の最良食べ物が、変異狙いの標準レシピです（詳細は<a href="__SITE__/ja/foods-and-areas/#mut">変異ガイド</a>）。</div></details>
</section>
'''

TIER_LIST = '''
<nav class="crumbs"><a href="__SITE__/ja/">ホーム</a><span class="sep">›</span>ティアリスト</nav>
<section class="hero"><p class="eyebrow">優先度ランキング · パッチごとに見直し</p>
  <h1 class="page-title">ちいかわに食べ物を投げる ティアリスト【2026年11月】</h1>
  <p class="updated">最終更新：<b>2026年11月28日</b> · 2026年11月27日版のゲームに対応</p>
</section>

<p>公開数週間のゲームに多いのは、捏造した数値でキャラをランク付けする「ティアリスト」です。このページは
正直に現状を書きます：キャラごとの収入値は未公開で、パッチ（直近は2026年11月27日）ごとに動いています。
そのため今確実に役立つもの — <strong>アップグレードの優先度</strong> — をティア付けし、環境が落ち着いた
時点でキャラ・変異の価値表をこのページに載せます。</p>

<section class="block">
  <h2>評価基準</h2>
  <div class="tablewrap"><table>
    <tr><th>基準</th><th>答える質問</th></tr>
    <tr><td><b>収入加速</b></td><td>安定した$/s（オフライン含む）をどれだけ速く上げるか</td></tr>
    <tr><td><b>射程解放</b></td><td>食べ物を引きの良いエリアへ届ける助けになるか</td></tr>
    <tr><td><b>汎用性</b></td><td>序盤・中盤・終盤の全期間で機能するか</td></tr>
    <tr><td><b>無駄リスク</b></td><td>早買いすると距離や食べ物の質が停滞するか</td></tr>
  </table></div>
</section>

<section class="block">
  <h2>Sティア — 常に最優先</h2>
  <ul class="checklist">
    <li><b>来た仲間を全員パッドへ設置</b> — このゲーム全体で最も資金効率が高いのは空きパッドを埋めること</li>
    <li><b>食べ物が次エリアに届かないときはThrow Powerを鍛錬</b> — すべての門は距離（<a href="__SITE__/ja/throw-power/">手順</a>）</li>
    <li><b>今の射程に合う食べ物を買う</b> — 届く先の質を上げる（<a href="__SITE__/ja/foods-and-areas/">ルール</a>）</li>
    <li><b>パーフェクト投げのタイミングを習得</b> — 以後の全投擲に無料で距離が乗ります</li>
  </ul>
</section>

<section class="block">
  <h2>Aティア — 基礎が固まったら強い</h2>
  <ul class="checklist">
    <li><b>使っているプルアップバーの強化</b> — 無料XPマシンが掛け算になる</li>
    <li><b>10投テストが通ったら即エリア開拓</b>（<a href="__SITE__/ja/throw-power/">適性チェック</a>）</li>
    <li><b>重複仲間をまとめ売りして到着資金を作る</b></li>
    <li><b>パッチ後のコード情報を追う</b> — 2026年11月28日時点で未配布。初配布は無料ブースト（<a href="__SITE__/ja/codes/">コード一覧</a>）</li>
  </ul>
</section>

<section class="block">
  <h2>Bティア — 悪くないが急がない</h2>
  <ul class="checklist">
    <li><b>見た目・装飾系</b> — 楽しいが進行には無関係</li>
    <li><b>低ティア仲間の全種保管</b> — パッドは有限。保管より入れ替え（<a href="__SITE__/ja/foods-and-areas/">図鑑の考え方（英語版）</a>）</li>
    <li><b>資金を全ショップ行に薄く広げる</b> — 全部中途半端になる</li>
    <li><b>自動化スクリプト</b> — 良くてBティアどころか、サブアカウント前提。メインでは規約違反リスクそのもの</li>
  </ul>
</section>

<section class="block">
  <h2>Cティア — 序盤にやると詰む</h2>
  <ul class="checklist">
    <li><b>オフライン収入の放置</b> — 唯一「寝ている間」に働くアップグレードです</li>
    <li><b>届かないエリアの変異を狙う</b> — 射程が確率の下限を固定します（<a href="__SITE__/ja/foods-and-areas/#mut">理由</a>）</li>
    <li><b>無関係なゲームの価格表を流用</b> — ゲームが違えば数字も違う</li>
    <li><b>ループを理解する前のRoblox課金</b> — 現金で距離は買えません</li>
  </ul>
</section>

<section class="block">
  <h2>段階別の優先順</h2>
  <h3>初回セッション</h3>
  <p><b>距離を投げる → 到着全員を設置 → 資金不足なら鍛錬 → 届く範囲の食べ物 → 繰り返し。</b></p>
  <h3>中盤〜終盤</h3>
  <p><b>パワースパイク → 射程再テスト → 新エリアの食べ物 → 新着設置 → 重複売却 → 深度で変異狙い →
  ログオフ前にオフライン設定。</b></p>
</section>

<section class="block">
  <h2>パッチ後のティア振り直し方</h2>
  <p>パッチ（直近2026年11月27日）は経済・鍛錬・引き寄せテーブルを調整します。どのパッチでも通用する
  振り直しルールは一つ：<strong>「次のエリアに着くまでの時間」を最も縮める選択肢が、リストを登る。</strong>
  鍛錬が安くなったらパワーが登り、食べ物が下がったら質が登る。他はすべてこの基準に従います。</p>
</section>

<section class="block" id="faq">
  <h2>ティアリストFAQ</h2>
  <details class="faq"><summary>キャラのティアリストはまだですか？</summary><div class="faq-body">キャラ別の収入値が未公開で、パッチごとに変わるためです。この段階で作るとフィクションになります。環境が落ち着き、コミュニティのデータが揃った時点で、出典付きのキャラ・変異価値表をこのページに掲載します。</div></details>
  <details class="faq"><summary>このゲームの最強アップグレードは？</summary><div class="faq-body">埋まったパッドです。空きパッドに仲間を置く行為ほど$/sに変換される買い物はゲーム内にありません — だから恒久的なSティアです。</div></details>
  <details class="faq"><summary>Roblox課金は意味がありますか？</summary><div class="faq-body">現金では距離を買えず、距離がすべての門です。「今の射程の食べ物」に変わる課金は実用的ですが、ループ理解前の課金はCティアです。</div></details>
  <details class="faq"><summary>コードはティアリストを変えますか？</summary><div class="faq-body">変えません（2026年11月28日時点で未配布）。コードは主に現金で、食べ物とパッド — 既にSティアの2つ — に化けます。順序を加速させるだけで並び替えは起こりません。</div></details>
</section>
'''

PRIVACY = '''
<nav class="crumbs"><a href="__SITE__/ja/">ホーム</a><span class="sep">›</span>プライバシー</nav>
<section class="hero"><h1 class="page-title">プライバシーポリシー</h1>
<p class="updated">最終更新：<b>2026年11月29日</b></p></section>

<section class="block">
<p>本サイト（<b>throwfoodforchiikawas.site</b>）は、Robloxゲーム「ちいかわに食べ物を投げる」の静的な
ファン攻略Wikiです。データ収集は設計段階から最小限にしています。</p>
<h3>当サイト自体が収集する情報</h3>
<p><b>直接的な収集は何も行いません。</b>アカウント、コメント機能、お問い合わせフォームはありません。</p>
<h3>アナリティクス（Google Analytics 4）</h3>
<p>本番ドメインでの閲覧時のみ、<b>Google Tag Manager</b>（コンテナ <code>GTM-TZ2WZL88</code>）を通じて
<b>Google Analytics 4</b> を読み込み、集計的な利用状況（閲覧ページ、参照元、おおよその地域、デバイス/ブラウザ種別、
セッション数）を測定しています。</p>
<ul class="checklist">
  <li>計測のために <b>Google が Cookie</b>（<code>_ga</code>、<code>_ga_*</code>）を設定します</li>
  <li><b>当サイトが見るのは集計統計のみ</b>です — 個人を特定する情報、アカウント、Robloxのデータは一切取得しません</li>
  <li>データはGoogleの<a href="https://policies.google.com/privacy?hl=ja" rel="nofollow noopener" target="_blank">プライバシーポリシー</a>に基づき処理されます</li>
  <li><b>計測を拒否する方法</b>：Googleの<a href="https://support.google.com/analytics/answer/181881?hl=ja" rel="nofollow noopener" target="_blank">アナリティクス オプトアウト アドオン</a>またはブラウザのCookie設定をご利用ください</li>
</ul>
<h3>アナリティクスが読み込まれない環境</h3>
<p>計測スクリプトは実行時にサイトのアドレスを判定し、<code>localhost</code>／<code>127.0.0.1</code>／<code>::1</code>、
プライベートIP、<code>*.local</code>、<code>file:</code> ページ、本番以外のプレビューURL
（<code>*.pages.dev</code> など）では<b>スクリプトの注入も外部リクエストも一切行いません</b>。</p>
<h3>広告（ネイティブバナー）</h3>
<p>各ページの上部に第三者広告ネットワークの<b>ネイティブバナー広告</b>を表示しています
（スクリプトは <code>bauval.org</code> から読み込み、コンテナ <code>container-7bacd27…</code>）。
読み込まれる際、広告ネットワークがCookie等の識別子を利用して広告の選定・表示・計測を行う場合があります。</p>
<ul class="checklist">
  <li><b>アナリティクスと異なり、広告スクリプトはホストによるガードを行いません：</b>ローカルやプレビュー環境を含む
  すべての閲覧で読み込まれます</li>
  <li><b>広告は第三者コンテンツです</b> — クリックすると当サイト外へ移動し、先方のプライバシーポリシーが適用されます。
  表示される広告内容について当サイトは管理・推奨していません</li>
  <li><b>広告ブロッカーやブラウザのCookie設定</b>でブロックできます。空いた広告枠は自動的に非表示になり、
  広告がなくてもサイトは正常に閲覧できます</li>
</ul>
<h3>その他のサードパーティへのリクエスト</h3>
<ul class="checklist">
  <li><b>Roblox統計</b> — 「現在のプレイヤー数」カウンターは、ページ読み込み時に公開Roblox API
  ミラーへブラウザから直接リクエストします。当サイトからは個人情報を一切送信しません。</li>
  <li><b>Cloudflare</b> — 配信はCloudflare経由で、その標準的なネットワークログの取り扱いが適用されます。</li>
</ul>
<h3>外部リンク</h3>
<p>Roblox（ゲームページ・開発グループ）へのリンク先では、Roblox自身のプライバシーポリシーが適用されます。</p>
<h3>お子様について</h3>
<p>当サイトは情報提供のみを目的とし、アカウントや識別子を独自に収集しません。アナリティクスCookieと
サードパーティ広告については上記の通りです。本サイトはRobloxの年齢基準に合わせて13歳以上を対象としています。</p>
<h3>お問い合わせ</h3>
<p>本ポリシーに関するご質問は、サイト運営者の連絡窓口まで。</p>
</section>
'''

TERMS = '''
<nav class="crumbs"><a href="__SITE__/ja/">ホーム</a><span class="sep">›</span>利用規約</nav>
<section class="hero"><h1 class="page-title">利用規約</h1>
<p class="updated">最終更新：<b>2026年11月28日</b></p></section>

<section class="block">
<p>本サイト（<b>throwfoodforchiikawas.site</b>）のご利用にあたり、以下に同意したものとみなされます。</p>
<h3>サイトの性質</h3>
<p>本サイトは<strong>非公式のファン制作攻略Wiki</strong>です。Roblox社、ちいかわの権利者、開発グループ
（Chiikawa Unofficial）とは提携・承認・スポンサー関係にありません。ちいかわおよび関連キャラクターの
権利は各権利者に帰属します。</p>
<h3>情報の正確性</h3>
<p>攻略情報は各ページ記載の「最終更新」時点のゲームバージョンに基づきます。ゲームは変化するため、
重要な判断はゲーム内でご確認ください。コード・確率・価格を捏造せず、未確認のデータは未確認と明記します。</p>
<h3>無保証</h3>
<p>本サイトは「現状有姿」で提供され、いかなる保証もありません。記載内容に基づく判断（ゲーム内課金を
含む）について、当サイトは責任を負いません。</p>
<h3>ご利用上の注意</h3>
<p>出典表示とリンクなしでの無断転載・ミラーリングはご遠慮ください。Roblox利用規約に違反する自動化は、
当サイトが推奨することは一切ありません。</p>
<h3>改定</h3>
<p>本規約は更新されることがあります。上部の日付が現行版を示します。</p>
</section>
'''

# (key, path, title, description)
JA_PAGES_META = [
    ("home", "/ja/", "ちいかわに食べ物を投げる 攻略Wiki｜コード・投げ方・ティアリスト【Roblox】",
     "ロブロックス「ちいかわに食べ物を投げる（Throw Food for Chiikawas）」の非公式攻略Wiki。コードの最新状況、投げ方・パワーの上げ方、食べ物とエリア解放、ティアリストを日本語で解説。"),
    ("codes", "/ja/codes/", "ちいかわに食べ物を投げる コード一覧と引き換え方法【2026年11月】",
     "ちいかわに食べ物を投げるのコード最新状況（2026年11月28日確認）。配布場所の見極め、引き換え手順、偽コード・詐欺の見分け方を解説。"),
    ("throw-power", "/ja/throw-power/", "ちいかわに食べ物を投げる 投げ方・パワーの上げ方【パーフェクト投げ】",
     "ちいかわに食べ物を投げるの投げ方攻略。プルアップバーでThrow Powerを鍛える手順、パーフェクト投げのコツ、伸びない時の診断表まで。"),
    ("foods-and-areas", "/ja/foods-and-areas/", "ちいかわに食べ物を投げる 食べ物とエリア解説｜解放順序・買い方",
     "ちいかわに食べ物を投げるの食べ物とエリア攻略。2本の成長軸、食べ物を買う4ルール、エリア解放の仕組み、オフライン収入の設定方法。"),
    ("tier-list", "/ja/tier-list/", "ちいかわに食べ物を投げる ティアリスト｜優先度攻略【2026年11月】",
     "ちいかわに食べ物を投げるのティアリスト。S/A/B/Cのアップグレード優先度、評価基準、パッチ後の振り直し方法。2026年11月版。"),
    ("privacy", "/ja/privacy/", "プライバシーポリシー｜ちいかわに食べ物を投げる 攻略Wiki",
     "throwfoodforchiikawas.siteのプライバシーポリシー — アカウントなし。アナリティクスと第三者広告は本番ホストでのみ読み込みます。"),
    ("terms", "/ja/terms/", "利用規約｜ちいかわに食べ物を投げる 攻略Wiki",
     "throwfoodforchiikawas.siteの利用規約 — 非公式ファンWikiの免責とサイトの方針。"),
]
