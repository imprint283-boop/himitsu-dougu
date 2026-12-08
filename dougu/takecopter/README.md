図鑑の頁：『タケコプター』の研究室

# タケコプターを作るには？

羽が生む力を体に伝えて飛びます。空中での動きと、こわれた後の降り方には、それぞれ仕組みが要ります。

調べた日　2026年12月8日

[GitHub の作業場を見る](<https://github.com/imprint283-boop/himitsu-dougu>)

## 以前の問いを読む

<a name="toi-1"></a>

- [以前の問い1（GitHub #38）](<https://github.com/imprint283-boop/himitsu-dougu/issues/38>)

<a name="toi-2"></a>

- [以前の問い2（GitHub #39）](<https://github.com/imprint283-boop/himitsu-dougu/issues/39>)

<a name="toi-3"></a>

- [以前の問い3（GitHub #40）](<https://github.com/imprint283-boop/himitsu-dougu/issues/40>)

<a name="toi-4"></a>

- [以前の問い4（GitHub #41）](<https://github.com/imprint283-boop/himitsu-dougu/issues/41>)

<a name="toi-5"></a>

- [以前の問い5（GitHub #42）](<https://github.com/imprint283-boop/himitsu-dougu/issues/42>)

<a name="toi-6"></a>

- [以前の問い6（GitHub #43）](<https://github.com/imprint283-boop/himitsu-dougu/issues/43>)

<a name="toi-7"></a>

- [以前の問い7（GitHub #44）](<https://github.com/imprint283-boop/himitsu-dougu/issues/44>)

ファンが作る非公式の図鑑。部品の分け方は、この図鑑の考えです。

## 1 体を持ち上げる力を出す

**まだ・一番の壁**

### 何をする部品か

回る羽が空気を下へ押し、人と装置を持ち上げます。羽の力が全体の重さを上回ると、地面から離れます。

### 今いちばん進んだ研究・製品

- **人がこいで浮かせた大きな実験機（Atlas）**（2013年・エアロベロ、米国ヘリコプター協会・実測）

  協会は2013年6月13日の室内飛行を調べました。最も長い所が46.4 mの機体で、1分をこえて飛び、高さは3 mをこえました。

  4つの羽と地面に近い所の空気を使い、人の脚の力で浮きました。頭にのる羽と比べ、空気を押す面が大きく違います。

  [協会の判定を伝える開発チームの発表](<https://www.aerovelo.com/mission-log/2015/8/9/aerovelo-officially-awarded-ahs-sikorsky-prize>)、[開発チームによる寸法と設計の説明](<https://www.aerovelo.com/atlas-technical-info/>)、[開発チームが示した機体の最大寸法](<https://www.aerovelo.com/press-releases>)

- **電気で飛ぶ一人乗りの機体（Jetson ONE）**（2025年・ジェットソン・製品仕様）

  メーカーは2025年に初回納入と低い高さでの飛行を報告しました。仕様は機体幅1.60 m、電池込み115 kgです。飛行時間は約20分と案内しています。

  電気で人を浮かせることはできます。羽と電池を載せた機体があり、人は座席に乗ります。

  [納入と初飛行の発表](<https://jetson.com/news/jetson-palmer-luckey>)、[メーカーの寸法・質量・飛行時間](<https://jetson.com/jetson-one>)

- **体に付けた小さなジェットで飛ぶ（Gravity Jet Suit）**（2020年・グラビティ・インダストリーズ、英国グレート・ノース航空救急サービス・実測）

  2020年9月8日の救助訓練で、操縦者は両腕と背中に小さなジェットを付けて飛びました。航空救急団体の記録では、谷底から救助を想定した場所まで90秒で飛びました。

  頭の羽とは仕組みが違い、燃料を燃やしたジェットで体を持ち上げるので、音と熱も出ます。

  [航空救急団体の飛行記録](<https://www.greatnorthairambulance.co.uk/jet-suit-paramedic/>)、[製造元の教材・燃料と音と熱](<https://assets.ctfassets.net/pc40tpn1u6ef/file-160153/789440c9aebec78d4c1330a99c4774d1/7_Energy_Transfer.pdf>)

### とても大きな力が要る壁

- **羽の大きさを半分にすると**　同じ重さを浮かせる理想の計算では、羽の直径を半分にすると、動力は2倍になります。小さな面で同じ重さを支えるには、空気を速く送るからです。
  - [Johnsonら、NASA/TM–2020–220485、2020年、Hover節・式2と5](<https://rotorcraft.arc.nasa.gov/Publications/files/NASA-TM-2020-220485-final.pdf#page=8>)
  - [Veismann・Dougherty・Gharib「Effects of rotor separation on the axial descent performance of dual-rotor configurations」2023年、式2.1と直後の説明](<https://doi.org/10.1017/flo.2022.31>)
- **直径20 cmで体重30 kgの場合**　図鑑は羽が円全体で一様に空気を押すとして計算しました。必要な上向きの力は約294 Nです。動力は理想でも約18.2 kWです。羽が回る面の風は約62 m/sです。ずっと下流の理想値は約124 m/sです。体に当たる風速は、この計算では求めていません。
  - [Johnsonら、NASA/TM–2020–220485、2020年、Hover節・式2と5](<https://rotorcraft.arc.nasa.gov/Publications/files/NASA-TM-2020-220485-final.pdf#page=8>)
  - [Veismann・Dougherty・Gharib「Effects of rotor separation on the axial descent performance of dual-rotor configurations」2023年、式2.1と直後の説明](<https://doi.org/10.1017/flo.2022.31>)
- **計算の条件**　静止した空気で、地面から十分に離れて浮く場合です。電池と装置の重さ、電気や羽で失う分は外しました。式では、面積A＝π×0.10² m²、空気密度ρ＝1.225 kg/m³です。羽の力T＝30×9.80665 Nです。羽の面の風速v＝√(T/(2ρA))、動力P＝T×vです。
  - [Johnsonら、NASA/TM–2020–220485、2020年、Hover節・式2と5](<https://rotorcraft.arc.nasa.gov/Publications/files/NASA-TM-2020-220485-final.pdf#page=8>)
  - [Veismann・Dougherty・Gharib「Effects of rotor separation on the axial descent performance of dual-rotor configurations」2023年、式2.1と直後の説明](<https://doi.org/10.1017/flo.2022.31>)
- **電池を積むと、浮くための動力も増える**　部品2で見積もった電池7.8 kgも浮かすと、25.7 kWほどの動力が要ります。これは電池の重さだけを足した理想値です。その電池で必要な電力を出し続けられるかは、部品2の課題です。
  - [Johnsonら、NASA/TM–2020–220485、2020年、Hover節・式2と5](<https://rotorcraft.arc.nasa.gov/Publications/files/NASA-TM-2020-220485-final.pdf#page=8>)
  - [Enepaq、Molicel P45B電池の仕様書、2025年9月5日 Revision G、表2・図7・利用条件](<https://enepaq.com/wp-content/uploads/2025/02/Datasheet_with_P45B_rev_G2025-09-05.pdf>)

### 技術者の問い

<a name="toi-kaitenyoku-de-uku-small-rotor-sustained-lift"></a>

#### 問い1　直径20 cmの羽で、体を支える力を出し続けられる？

羽の形と風の通り道を変え、理想の計算にどこまで近づけるかを詰めます。

- 越えたと言える線　人を乗せず、固定した装置で上向きに300 Nを60秒出します。図鑑の試作目標は、羽に渡す動力を25 kW以下にすることです。先に囲いの中で、羽の強さと発熱も確かめます。
- 向いている人　空気の流れ、羽やモーターを設計する人
- 関連する研究　[回る羽で、空に浮く](<../../kenkyu/kaitenyoku-de-uku/README.md>)
- 結果を残す場所　[GitHub の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues/76>)

<a name="toi-kaitenyoku-de-uku-ideal-power-by-area"></a>

#### 問い2　羽を小さくすると動力はどれだけ増えるか

小さく見える絵だけでは、必要な電池の重さを見積もれません。

- 越えたと言える線　質量と空気密度をそろえ、面積を変えた3条件以上で理想動力を示します。計算に使った仮定を示し、別の人が同じ式で値を出せるようにします。
- 向いている人　表計算ができる人
- 関連する研究　[回る羽で、空に浮く](<../../kenkyu/kaitenyoku-de-uku/README.md>)
- 結果を残す場所　[GitHub の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues/39>)

<a name="toi-kaitenyoku-de-uku-ground-wind-and-noise"></a>

#### 問い3　地上に届く風や音を比べられるか

乗り心地が良くても、地上に届く風や音を調べなければ、周りに人がいる場所で使えるかは分かりません。

- 越えたと言える線　機体の条件と、観測したときの距離がそろった既存資料を2件集めます。比べられるデータと、比べられない理由を表にまとめます。
- 向いている人　資料を調べる人
- 関連する研究　[回る羽で、空に浮く](<../../kenkyu/kaitenyoku-de-uku/README.md>)
- 結果を残す場所　[GitHub の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues/44>)

この部品の研究の頁　[回る羽で、空に浮く](<../../kenkyu/kaitenyoku-de-uku/README.md>)

## 2 飛ぶための力をためて持つ

**とちゅう**

### 何をする部品か

羽を回すモーターへ、大きな電力を送り続けます。飛ぶ時間と、降りるために残す電気を確保します。

### 今いちばん進んだ研究・製品

- **電気を一度に多く出す電池のまとまり**（2025年・エネパック・製品仕様）

  2025年の仕様で、10本をまとめた型は777 gです。22 ℃での容量の仕様は162 Wh、質量で割ると約208 Wh/kgです。

  電池にためられる量の比較に使います。メーカーは航空用の認証を受けていないとしています。

  [仕様書の表2と図7](<https://enepaq.com/wp-content/uploads/2025/02/Datasheet_with_P45B_rev_G2025-09-05.pdf>)

- **軽さに対して多くためる試作電池**（2023年・アンプリウス、Mobile Power Solutions・実測）

  メーカーによると、外部の試験機関が25 ℃で測りました。2023年の発表では、電池1本で504 Wh/kgをこえました。

  同じ重さでためる量を増やせます。頭の羽を回す電力が出せるかは、この容量の数字からは分かりません。

  [開発元の発表と測定機関](<https://amprius.com/the-all-new-amprius-500-wh-kg-battery-platform-is-here/>)

### 技術の壁

- **ためられる量と、一度に出せる量**　18.2 kWを1分使うと、約303 Whが要ります。208 Wh/kgで割ると約1.5 kgです。その重さを加えるだけで、羽に要る理想の動力は約19.5 kWに上がります。
  - [Johnsonら、NASA/TM–2020–220485、2020年、Hover節・式2と5](<https://rotorcraft.arc.nasa.gov/Publications/files/NASA-TM-2020-220485-final.pdf#page=8>)
  - [Enepaq、Molicel P45B電池の仕様書、2025年9月5日 Revision G、表2・図7・利用条件](<https://enepaq.com/wp-content/uploads/2025/02/Datasheet_with_P45B_rev_G2025-09-05.pdf>)
- **強い電力を出し続ける壁**　10本型の電圧上限4.2 Vと最大電流450 Aを掛けても、1組1.89 kWです。18.2 kWには、損失を入れなくても10組、約7.8 kgが要ります。その重さも浮かすと、羽に要る理想の動力は約25.7 kWです。450 Aは80 ℃で止める条件の上限です。連続して出せる電力は、別に調べます。
  - [Johnsonら、NASA/TM–2020–220485、2020年、Hover節・式2と5](<https://rotorcraft.arc.nasa.gov/Publications/files/NASA-TM-2020-220485-final.pdf#page=8>)
  - [Enepaq、Molicel P45B電池の仕様書、2025年9月5日 Revision G、表2・図7・利用条件](<https://enepaq.com/wp-content/uploads/2025/02/Datasheet_with_P45B_rev_G2025-09-05.pdf>)

### 技術者の問い

<a name="toi-hiko-no-denryoku-landing-power-reserve"></a>

#### 問い4　着地の電気も残し、羽へ大きな電力を送れる？

軽くしても大きな電力を出せるように、電池の選び方と熱の逃がし方を組み合わせます。

- 越えたと言える線　電池、箱、冷やす部品を含む重さを量ります。その重さを部品1の計算に足し、要る電力を定めます。地上でその電力を60秒出し、着地用の10秒分を残します。温度と電圧は、選んだ電池の仕様の範囲に保ちます。
- 向いている人　電池と放熱、大きな電力を扱う人
- 関連する研究　[飛び続けるための電池](<../../kenkyu/hiko-no-denryoku/README.md>)
- 結果を残す場所　[GitHub の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues/71>)

<a name="toi-hiko-no-denryoku-round-trip-reserve"></a>

#### 問い5　往復と着地の分までエネルギーを残せるか

公表されている最大滞空時間を見ても、帰りと着地の分を残して片道を何分飛べるかは分かりません。

- 越えたと言える線　無風や向かい風など、3条件で比べます。往路・復路・着地で使う量を分け、出発時の残量と残しておく余裕を示します。残量が足りない条件では、出発が中止されることを確かめます。
- 向いている人　電気や飛び方を調べる人
- 関連する研究　[飛び続けるための電池](<../../kenkyu/hiko-no-denryoku/README.md>)
- 結果を残す場所　[GitHub の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues/41>)

この部品の研究の頁　[飛び続けるための電池](<../../kenkyu/hiko-no-denryoku/README.md>)

## 3 空中で止まり、向きを変える

**とちゅう**

### 何をする部品か

体が傾いたり、流されたりしたら、羽の力と向きを直します。その場で止まり、行きたい方に向き直すためです。

### 今いちばん進んだ研究・製品

- **傾きと位置を別々に直す小型機（Crazyflie）**（2025年・ビットクレイズ・製品仕様）

  標準の制御では、傾きと向きの計算は毎秒500回です。位置と速さは毎秒100回です。公開した制御の説明書とコードで確認できます。

  位置を保ち、向きを直す計算は実装されています。小さな機体を動かす設計で、人の体の揺れは扱いません。

  [傾きと位置の制御の説明書](<https://www.bitcraze.io/documentation/repository/crazyflie-firmware/master/functional-areas/sensor-to-control/controllers/>)、[ビットクレイズの公開コード 2025.02](<https://github.com/bitcraze/crazyflie-firmware/blob/2025.02/src/modules/src/controller/controller_pid.c>)

- **つり荷の揺れを機体から読む無人機**（2023年・デ・アンジェリスとジュリエッティ（ボローニャ大学）・実測）

  2023年の論文では、屋外で荷物をつるした小型機を飛ばしました。毎秒100回計算し、荷物の揺れを見積もって角度計と比べました。

  下で揺れる物を含めた計算に使えます。実機試験では揺れを測る所までで、人が動く場合の制御は別に要ります。

  [論文の屋外実験・図17〜21](<https://www.mdpi.com/2504-446X/7/11/654>)

### 技術の壁

- **頭の幅で、力とねじれを分けて扱う**　羽を回す反動で、体も逆に回ろうとします。羽の力を横に向ければ、体の傾きも変わります。頭の幅に収まる仕組みで、体が揺れても位置と向きを別々に直せる余裕が要ります。
  - [Bitcraze「Controllers in the Crazyflie」傾きと位置の制御周期](<https://www.bitcraze.io/documentation/repository/crazyflie-firmware/master/functional-areas/sensor-to-control/controllers/>)
  - [de Angelis・Giulietti、つり荷の揺れを見積もる研究、2023年、§4.1・§4.2](<https://www.mdpi.com/2504-446X/7/11/654>)

### 技術者の問い

<a name="toi-hiko-no-shisei-to-chakuchi-recover-and-turn"></a>

#### 問い6　体の揺れをおさえ、同じ場所で向きを変えられる？

頭の装置と体の動きを見ながら、羽の力の向きと、体を回す力を別々に調節する仕組みを作ります。

- 越えたと言える線　図鑑の試作目標です。頭の装置と30 kgの人形を計算で再現し、体を横に10度傾けて手を離した状態から始めます。体の位置を目印の50 cm以内に戻します。その範囲を保ったまま90度向き直り、その向きで10秒とどまります。計算には羽が出せる力の上限も入れます。
- 向いている人　機体の動きと、飛び方を直すソフトを作る人
- 関連する研究　[空中で向きと位置を保つ](<../../kenkyu/hiko-no-shisei-to-chakuchi/README.md>)
- 結果を残す場所　[GitHub の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues/72>)

<a name="toi-hiko-no-shisei-to-chakuchi-offset-weight"></a>

#### 問い7　どこに重さを置くと傾きやすいか

機体を押す推力が生まれる位置と、体や荷物の重さがかかる位置を、模型で見比べます。

- 越えたと言える線　紙の左右で同じ位置に重さを置いた場合と、片方を外へずらした場合を比べます。左右それぞれで3回試し、目印と傾いた向きを表に残します。
- 向いている人　だれでも。厚紙と消しゴムで試せます。
- 関連する研究　[空中で向きと位置を保つ](<../../kenkyu/hiko-no-shisei-to-chakuchi/README.md>)
- 結果を残す場所　[GitHub の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues/38>)

<a name="toi-hiko-no-shisei-to-chakuchi-shifted-centre"></a>

#### 問い8　重心がずれたとき、姿勢を保てるか

重心が設計値どおりのときにしか飛べない機体では、荷物を変えると使えません。

- 越えたと言える線　仮想機体で、重心の左右の位置を3段階変えます。最も大きい傾きと、元の姿勢に戻るまでの復帰時間を、同じ条件で各5回記録します。元の姿勢に戻せない設定も書きます。
- 向いている人　シミュレーターを使える人
- 関連する研究　[空中で向きと位置を保つ](<../../kenkyu/hiko-no-shisei-to-chakuchi/README.md>)
- 結果を残す場所　[GitHub の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues/40>)

この部品の研究の頁　[空中で向きと位置を保つ](<../../kenkyu/hiko-no-shisei-to-chakuchi/README.md>)

## 4 体と装置をつなぐ

**まだ**

### 何をする部品か

羽からの引く力を、頭まわりから体へ渡します。首に力が集まらない通り道を作ります。

### 今いちばん進んだ研究・製品

- **電気で飛ぶ一人乗り機の座席と骨組み**（2025年・ジェットソン・製品仕様）

  2025年に初回納入した機体です。アルミの骨組みに座席があり、メーカー仕様で操縦者は95 kgまでです。

  座席ごと持ち上げて、腰を下から支えます。頭に付ける大きさには収まりません。

  [機体の骨組みと搭乗者の条件](<https://jetson.com/jetson-one>)、[納入先での飛行の発表](<https://jetson.com/news/jetson-palmer-luckey>)

- **救助用ベルトで引き上げるヘリ（H145）**（2024年・エアバス・製品仕様）

  エアバスの2024年の仕様では、救助用の巻き上げ機が272 kgまで支えます。2022年の救助では、子どもを2人ずつベルトで支えました。

  座席がなくても、ベルトで体に力を伝えられます。上のヘリが浮き、つり上げる器械がベルトを引きます。

  [エアバスの巻き上げ機の仕様・12〜13頁](<https://mediaassets.airbus.com/pm_38_676_676192-wsl86lcas7.pdf#page=7>)、[エアバスの救助記録・30〜31頁](<https://mediaassets.airbus.com/pm_38_654_654530-hg5pdlmiit.pdf#page=16>)

### 技術の壁

- **首を通る力と、支えのずれ**　体重30 kgを浮かせる力は約294 Nです。頭だけを支えると、頭から下の重さは首にかかります。体が傾いたときも支えをずらさず、横に引く力やねじれを肩や腰へ逃がす必要があります。
  - [Johnsonら、NASA/TM–2020–220485、2020年、Hover節・式2と5](<https://rotorcraft.arc.nasa.gov/Publications/files/NASA-TM-2020-220485-final.pdf#page=8>)
  - [Airbus『ROTOR』129号、2023年3月、30〜31頁。2022年のH145による救助](<https://mediaassets.airbus.com/pm_38_654_654530-hg5pdlmiit.pdf#page=16>)
  - [Airbus『ROTOR』135号、2024年10月、12〜13頁。H145の救助用巻き上げ機の仕様](<https://mediaassets.airbus.com/pm_38_676_676192-wsl86lcas7.pdf#page=7>)

### 技術者の問い

<a name="toi-karada-ni-chikara-wo-watasu-neck-load-transfer"></a>

#### 問い9　頭の装置から胴へ力を渡し、首への力を減らせる？

上の装置が引く力とねじれを、肩や腰で受ける形を考えます。

- 越えたと言える線　図鑑の試作目標です。体を支える道具を人形に着け、上から300 Nで引きます。まっすぐ引くときは、首を引く力を全体の1割以下にします。人形を横に揺らしたときは、着用具が外れず、首の曲げやねじれも減る形にします。
- 向いている人　着用具、乗り物の骨組み、人の体への力を調べる人
- 関連する研究　[飛ぶときに体を支える](<../../kenkyu/karada-ni-chikara-wo-watasu/README.md>)
- 結果を残す場所　[GitHub の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues/78>)

<a name="toi-karada-ni-chikara-wo-watasu-load-path-diagrams"></a>

#### 問い10　首に集中しないで体を支えられるか

機械が浮くかと、人の体を傷めずに支えられるかは、別々に確かめます。

- 越えたと言える線　人体を使った試験は行いません。座席で支える図と頭で支える図に、荷重経路（体にかかる力が伝わる道筋）を示します。静止しているとき、曲がるとき、着地するときを分けます。測っていない力も明記します。
- 向いている人　構造や人間工学を調べる人
- 関連する研究　[飛ぶときに体を支える](<../../kenkyu/karada-ni-chikara-wo-watasu/README.md>)
- 結果を残す場所　[GitHub の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues/43>)

この部品の研究の頁　[飛ぶときに体を支える](<../../kenkyu/karada-ni-chikara-wo-watasu/README.md>)

## 5 何かがこわれても、安全に降りる

**とちゅう**

### 何をする部品か

故障を見つけ、残っている力や別の仕組みで地面まで降ろします。低い所では短い時間で落ちる速さを弱めます。

### 今いちばん進んだ研究・製品

- **羽を失った機体で浮く研究**（2015年・ミュラーとダンドレア・実測）

  屋内の無人機で、羽1つが働かない状態を調べました。機体は回りながら浮き、高さは目標から約0.8 mずれました。向かい合う羽2つを失った状態も、実物で調べました。

  残った羽で浮ける例です。回転を止め、着地点まで降りる所はこの結果からは分かりません。

  [論文の屋内実験・図8と9](<https://hiperlab.berkeley.edu/wp-content/uploads/2018/05/2015_RelaxedHoverSolutionsForMulticoptersApplicationToAlgorithmicRedundancyAndNovelVehicles.pdf#page=16>)

- **電気で飛ぶ一人乗り機の故障への備え**（2025年・ジェットソン・製品仕様）

  メーカー仕様では、8基のうちモーター1基を失っても飛べます。機体用の落下傘も備えます。初回納入の発表は2025年です。

  一部の故障を残った羽で補う設計です。すべての羽が止まった低い場所での着地は、この資料では示されていません。

  [メーカーの装備と安全機能の説明](<https://jetson.com/jetson-one>)、[2025年の納入の発表](<https://jetson.com/news/jetson-palmer-luckey>)

### 技術の壁

- **低い所で飛ぶ力が全部止まる場合**　シーラスの2013年の訓練資料は、エンジン停止後に傘を使う目安を一部の機種で地上400 ft（約122 m）より上としています。頭の装置では、傘が開く高さが足りないときにも減速する方法が要ります。
  - [Cirrus「CAPS Syllabus Pilot Edition」2013年3月、エンジン停止時の機種別の高さの目安](<https://cirrusaircraft.com/wp-content/uploads/2014/12/CAPS_Syllabus_Pilot_Edition.pdf#page=8>)

### 技術者の問い

<a name="toi-kosho-kara-chakuchi-low-altitude-power-loss"></a>

#### 問い11　飛ぶ力を失ったとき、低い所でも落ちる速さをおさえられる？

残った羽で降りる仕組みと、羽がすべて止まっても働く仕組みを作ります。

- 越えたと言える線　図鑑の試作目標です。人を乗せない模型を使い、地上2 mで止まった状態から始めます。モーター1基が止まる場合と、飛ぶための動力をすべて失う場合を分けます。どちらも目印から1 m以内に着き、下向きの速さを毎秒1 m以下にします。人が安全に降りられるかは、別に確かめます。
- 向いている人　飛行制御、独立した電源、着地装置を作る人
- 関連する研究　[飛ぶ力を失っても降りる](<../../kenkyu/kosho-kara-chakuchi/README.md>)
- 結果を残す場所　[GitHub の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues/85>)

<a name="toi-hiko-no-shisei-to-chakuchi-missing-ground-marks"></a>

#### 問い12　地面の目印が消えたらどう止めるか

位置の表示が出ていても、推定が外れていることがあります。

- 越えたと言える線　仮想機体で、目印が多い地面と少ない地面を比べます。異常の検知（異常に気づくこと）までの時間と着地速度を、地面ごとに10件ずつ示します。検知できなかった例も残します。
- 向いている人　画像処理や制御を調べる人
- 関連する研究　[飛ぶ力を失っても降りる](<../../kenkyu/kosho-kara-chakuchi/README.md>)
- 結果を残す場所　[GitHub の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues/42>)

この部品の研究の頁　[飛ぶ力を失っても降りる](<../../kenkyu/kosho-kara-chakuchi/README.md>)

## 試した結果の残し方

問いが公開されたら、その問いの GitHub に結果を書けます。
出来たこと、使った道具や条件、見せられる実例を残してください。

掲載前の試作や、研究の説明のまちがいもメールで送れます。
[試作やまちがいを送る窓口](<mailto:toraos283@gmail.com>)

問いが進んだら、図鑑の頁に結果を反映します。
載せてよいと言った人の名前を添えます。

[結果の残し方を読む](<https://github.com/imprint283-boop/himitsu-dougu/blob/main/KEKKA.md>)
