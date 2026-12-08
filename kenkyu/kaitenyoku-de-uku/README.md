[図鑑の研究「回る羽で、空に浮く」を読む](<https://himitsu-dougu-zukan.pages.dev/#r-kaitenyoku-de-uku>)

# 回る羽で、空に浮く

## この研究に関わる問い

### [地上に届く風や音を比べられるか](<#toi-kaitenyoku-de-uku-ground-wind-and-noise>)

#### あなたなら何を試せるか

- **資料を読んで試す**　公開の実験資料から機体の条件と測定距離がそろう2件を探し、風と音で比べられない項目に理由を書いてみてください。
- **コードや装置を動かして試す**　既存資料の機体条件・距離・風速・音の値を表計算に並べ、同じ測り方で比較できる行だけを抽出してみてください。

[GitHub の課題に書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/44>)

### [羽を小さくすると動力はどれだけ増えるか](<#toi-kaitenyoku-de-uku-ideal-power-by-area>)

#### あなたなら何を試せるか

- **資料を読んで試す**　回転翼の理想動力の式を読み、機体質量・空気密度・羽が掃く面積の単位を確認してみてください。
- **コードや装置を動かして試す**　表計算で質量と空気密度を固定し、羽が掃く面積を3条件以上変えて理想動力と使った仮定を出してみてください。

[GitHub の課題に書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/39>)

### [直径20 cmの羽で、体を支える力を出し続けられる？](<#toi-kaitenyoku-de-uku-small-rotor-sustained-lift>)

#### あなたなら何を試せるか

- **資料を読んで試す**　回転翼の試験報告から、羽の直径・力・持続時間・軸へ渡した動力の4欄を埋めてみてください。
- **コードや装置を動かして試す**　公開の羽の試験データを表計算に入れ、直径20 cmで300 Nを60秒出す目標を25 kWと照らし、発熱の記録がどこで不足するか示してみてください。

[GitHub の課題に書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/76>)

- [この研究の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues?q=is%3Aissue+label%3A%22%E6%8A%80%E8%A1%93%3A%E5%9B%9E%E3%82%8B%E7%BE%BD%E3%81%A7%E3%80%81%E7%A9%BA%E3%81%AB%E6%B5%AE%E3%81%8F%22>)
- [新しい案を書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/new?title=%E3%80%90%E5%9B%9E%E3%82%8B%E7%BE%BD%E3%81%A7%E3%80%81%E7%A9%BA%E3%81%AB%E6%B5%AE%E3%81%8F%E3%80%91&body=%E5%9B%B3%E9%91%91%E3%81%AE%E9%A0%81%EF%BC%9A%E7%A0%94%E7%A9%B6%E3%80%8E%E5%9B%9E%E3%82%8B%E7%BE%BD%E3%81%A7%E3%80%81%E7%A9%BA%E3%81%AB%E6%B5%AE%E3%81%8F%E3%80%8F%0A%0A>)
- [GitHub の研究の部屋を見る](<https://github.com/imprint283-boop/himitsu-dougu/tree/main/kenkyu/kaitenyoku-de-uku/>)

## 何を解く研究か

羽を回して空気を下へ送り、その力で機体を持ち上げる

どうすれば、走り出さずに空へ浮けるでしょうか。回転翼（回りながら空気を動かす羽）が空気を下へ送り、その力で機体を上に支えます。浮く条件は、羽が掃く面積（回る羽が通る範囲の面積）と、空気の密度（同じ体積に含まれる空気の質量）で変わります。同じ重さの機体でも、面積や密度によって、浮くのに要る仕事（空気を動かすために使うエネルギー）が変わります。

調べた日　2026年12月7日

## 今どこまで来た？

人の力で浮いた機体と、火星で飛んだ軽い機体があります。人力で浮いた Atlas の最大寸法は46.4 mでした。火星で初飛行した Ingenuity の質量は約1.8 kgです。初飛行では約3 mまで上がりました。

## 問いの測り方と条件

<a name="toi-kaitenyoku-de-uku-ground-wind-and-noise"></a>

### 地上に届く風や音を比べられるか

乗り心地が良くても、地上に届く風や音を調べなければ、周りに人がいる場所で使えるかは分かりません。

- 越えたと言える線　機体の条件と、観測したときの距離がそろった既存資料を2件集めます。比べられるデータと、比べられない理由を表にまとめます。
- 向いている人　資料を調べる人

- [タケコプターの研究室](<../../dougu/takecopter/README.md#toi-kaitenyoku-de-uku-ground-wind-and-noise>)

<a name="toi-kaitenyoku-de-uku-ideal-power-by-area"></a>

### 羽を小さくすると動力はどれだけ増えるか

小さく見える絵だけでは、必要な電池の重さを見積もれません。

- 越えたと言える線　質量と空気密度をそろえ、面積を変えた3条件以上で理想動力を示します。計算に使った仮定を示し、別の人が同じ式で値を出せるようにします。
- 向いている人　表計算ができる人

- [タケコプターの研究室](<../../dougu/takecopter/README.md#toi-kaitenyoku-de-uku-ideal-power-by-area>)

<a name="toi-kaitenyoku-de-uku-small-rotor-sustained-lift"></a>

### 直径20 cmの羽で、体を支える力を出し続けられる？

羽の形と風の通り道を変え、理想の計算にどこまで近づけるかを詰めます。

- 越えたと言える線　人を乗せず、固定した装置で上向きに300 Nを60秒出します。図鑑の試作目標は、羽に渡す動力を25 kW以下にすることです。先に囲いの中で、羽の強さと発熱も確かめます。
- 向いている人　空気の流れ、羽やモーターを設計する人

- [タケコプターの研究室](<../../dougu/takecopter/README.md#toi-kaitenyoku-de-uku-small-rotor-sustained-lift>)

## いちばん進んだ仕組み

### 人力ヘリコプター Atlas

2013年 · AeroVelo

人がペダルをこぐ力で空に浮いた機体があります。AeroVelo は2013年に、ペダルの力で4つの回転翼を回して飛びました。機体の最大寸法は46.4 mです。競技飛行は64.11秒続きました。最高で3.3 mまで上がりました。少ない動力で浮くために、広い面積を使った例です。

- [設計と寸法](<https://www.aerovelo.com/atlas-technical-info/>)
- [飛行記録](<https://www.aerovelo.com/mission-log/2015/8/9/aerovelo-officially-awarded-ahs-sikorsky-prize>)

### イオン風の飛行機

2018年 · MIT

回る羽を使わず、空気を押して前へ進んだ機体もあります。MIT は2018年に、イオン（電気を帯びた原子や分子）が空気にぶつかって進む力を作りました。翼幅5 mの無人機で、体育館を約60 m飛ぶ試験を10回行いました。機体は前へ進む固定翼機（回らない翼を持つ飛行機）です。この実験で人を持ち上げた実績はありません。

- [MIT の発表](<https://news.mit.edu/2018/first-ionic-wind-plane-no-moving-parts-1121>)

### Ingenuity の反対向きに回る回転翼

2021年 · NASA JPL・AeroVironment ほか

空気の薄い火星でも、軽い機体なら回る羽で浮けます。NASA JPL（米国のジェット推進研究所）や AeroVironment などによる、2021年の飛行です。機体の質量は約1.8 kgです。回転翼の幅は、端から端まで約1.2 mです。火星での初飛行は39.1秒で、約3 mまで上昇しました。この飛行で人は乗せていません。

- [初飛行の報告](<https://www.nasa.gov/news-release/nasas-ingenuity-mars-helicopter-succeeds-in-historic-first-flight/>)
- [機体仕様](<https://science.nasa.gov/mission/mars-2020-perseverance/ingenuity-mars-helicopter/>)

### 次の火星用回転翼

2026年 · NASA JPL・AeroVironment

空気の薄い所で重い荷物を運ぶために、羽を速く回す地上試験が行われました。NASA JPL と AeroVironment は、2026年に137回の地上試験を報告しました。羽の先端の速さをマッハ1.08（音速を少し超える速さ）まで上げても、羽は壊れませんでした。結果は、より重い荷物を運ぶ機体の設計に使います。機体全体を火星で飛ばした実績は、この試験に含まれません。SkyFall は回転翼機3機を送り、地面の下の氷などを調べる計画です。

- [回転翼の試験](<https://www.nasa.gov/solar-system/planets/mars/nasa-pushes-next-gen-mars-helicopter-rotor-blades-past-mach-1/>)
- [SkyFall の計画](<https://science.nasa.gov/mission/skyfall/>)

### 電気で飛ぶ一人乗りの機体（Jetson ONE）

2025年 · ジェットソン

メーカーは2025年に初回納入と低い高さでの飛行を報告しました。仕様は機体幅1.60 m、電池込み115 kgです。飛行時間は約20分と案内しています。電気で回転翼を回して機体を浮かせる例です。人は羽や電池を載せた機体の座席に乗ります。

- [納入と初飛行の発表](<https://jetson.com/news/jetson-palmer-luckey>)
- [メーカーの寸法・質量・飛行時間](<https://jetson.com/jetson-one>)

## データと物差し

### 使えるデータ

この頁で紹介できるデータは、まだありません。

### どう測るか

- **空中で止まるのに要る動力**　空中の同じ場所にとどまるために、どれだけ動力が要るかを計算します。計算では、理想ローター（回る羽を単純化したモデル）を使います。誘導動力（空気を下へ動かして推力を作るのに要る動力）は T√(T/(2ρA)) です。T は推力（機体を押す力）、ρ は空気密度、A はローターが掃く面積です。水平で静止し、質量が同じなら、面積を4分の1にすると理想動力（損失を見込まないときに必要な動力）は2倍になります。実機では、空気抵抗や部品での損失もあります。
  - [運動量理論の導出](<https://repository.gatech.edu/bitstreams/af8943d8-df42-4c91-8968-2e010b20cb04/download#page=23>)

## まだ解けていない壁

- タケコプターのような頭にのる羽では、同じ重さを支えるために空気をより速く下へ送り、大きな動力が要ります。その大きさの羽で人が浮いた例は、まだ確認できていません。

## この研究が効く道具と機能

- [タケコプター](<../../dougu/takecopter/README.md>)／体を持ち上げる力を出す　頭にのる羽で人を浮かすとき、風の速さと羽を回す動力を見積もります。電池も一緒に浮かすと、必要な動力はさらに増えます。
