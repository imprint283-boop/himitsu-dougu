図鑑の頁：研究『回る羽で、空に浮く』

# 回る羽で、空に浮く

羽を回して空気を下へ送り、その力で機体を持ち上げる

調べた日　2026年12月7日

## 何を解く研究か

どうすれば、走り出さずに空へ浮けるでしょうか。回転翼（回りながら空気を動かす羽）が空気を下へ送り、その力で機体を上に支えます。浮く条件は、羽が掃く面積（回る羽が通る範囲の面積）と、空気の密度（同じ体積に含まれる空気の質量）で変わります。同じ重さの機体でも、面積や密度によって、浮くのに要る仕事（空気を動かすために使うエネルギー）が変わります。

## 今どこまで来た？

人の力で浮いた機体と、火星で飛んだ軽い機体があります。人力で浮いた Atlas の最大寸法は46.4 mでした。火星で初飛行した Ingenuity の質量は約1.8 kgです。初飛行では約3 mまで上がりました。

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

## データと物差し

### 使えるデータ

この頁で紹介できるデータは、まだありません。

### どう測るか

- **空中で止まるのに要る動力**　空中の同じ場所にとどまるために、どれだけ動力が要るかを計算します。計算では、理想ローター（回る羽を単純化したモデル）を使います。誘導動力（空気を下へ動かして推力を作るのに要る動力）は T√(T/(2ρA)) です。T は推力（機体を押す力）、ρ は空気密度、A はローターが掃く面積です。水平で静止し、質量が同じなら、面積を4分の1にすると理想動力（損失を見込まないときに必要な動力）は2倍になります。実機では、空気抵抗や部品での損失もあります。
  - [運動量理論の導出](<https://repository.gatech.edu/bitstreams/af8943d8-df42-4c91-8968-2e010b20cb04/download#page=23>)

## まだ解けていない壁

- 頭に着けられる大きさの羽で、人の重さを支えられるかは、まだ分かりません。

## この研究が効く道具と機能

- [タケコプター](<../../dougu/takecopter/README.md>)／走り出さずに、まっすぐ上がれる　回転翼で機体を持ち上げます。走り出す前に空へ浮けるのは、どんな条件がそろったときかを調べます。
- [タケコプター](<../../dougu/takecopter/README.md>)／小さな物を頭につけて飛べる　大きな人力機が飛んだ記録を手がかりにします。その例と比べ、狭い面積の羽で人を支えるには何が足りないかを調べます。

## この研究に関わる問い

### [羽を小さくすると動力はどれだけ増えるか](<../../dougu/takecopter/README.md#toi-2>)

タケコプター

- 出来たと言える条件　質量と空気密度をそろえ、面積を変えた3条件以上で理想動力を示します。計算に使った仮定を示し、別の人が同じ式で値を出せるようにします。
- 向いている人　表計算ができる人
- [GitHub の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues/39>)

### [首に集中しないで体を支えられるか](<../../dougu/takecopter/README.md#toi-6>)

タケコプター

- 出来たと言える条件　人体を使った試験は行いません。座席で支える図と頭で支える図に、荷重経路（体にかかる力が伝わる道筋）を示します。静止しているとき、曲がるとき、着地するときを分けます。測っていない力も明記します。
- 向いている人　構造や人間工学を調べる人
- [GitHub の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues/43>)

### [地上に届く風や音を比べられるか](<../../dougu/takecopter/README.md#toi-7>)

タケコプター

- 出来たと言える条件　機体の条件と、観測したときの距離がそろった既存資料を2件集めます。比べられるデータと、比べられない理由を表にまとめます。
- 向いている人　資料を調べる人
- [GitHub の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues/44>)

## GitHub で案と試した記録を見る

- [この研究の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues?q=is%3Aissue+label%3A%22%E6%8A%80%E8%A1%93%3A%E5%9B%9E%E3%82%8B%E7%BE%BD%E3%81%A7%E3%80%81%E7%A9%BA%E3%81%AB%E6%B5%AE%E3%81%8F%22>)
- [新しい案を書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/new?title=%E3%80%90%E5%9B%9E%E3%82%8B%E7%BE%BD%E3%81%A7%E3%80%81%E7%A9%BA%E3%81%AB%E6%B5%AE%E3%81%8F%E3%80%91&labels=%E6%8A%80%E8%A1%93%3A%E5%9B%9E%E3%82%8B%E7%BE%BD%E3%81%A7%E3%80%81%E7%A9%BA%E3%81%AB%E6%B5%AE%E3%81%8F&body=%E5%9B%B3%E9%91%91%E3%81%AE%E9%A0%81%EF%BC%9A%E7%A0%94%E7%A9%B6%E3%80%8E%E5%9B%9E%E3%82%8B%E7%BE%BD%E3%81%A7%E3%80%81%E7%A9%BA%E3%81%AB%E6%B5%AE%E3%81%8F%E3%80%8F%0A%0A>)
- [試した記録を見る](<https://github.com/imprint283-boop/himitsu-dougu/tree/main/kenkyu/kaitenyoku-de-uku/>)

GitHub の作業場は、いまは非公開です。
