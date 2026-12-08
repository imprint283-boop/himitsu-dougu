[図鑑の研究「材料が古くなる様子を、早く調べる」を読む](<https://himitsu-dougu-zukan.pages.dev/#r-zairyo-no-rekka>)

# 材料が古くなる様子を、早く調べる

## この研究に関わる問い

### [試験で先に傷む試料は、外でも先に傷む？](<#toi-zairyo-no-rekka-weathering-order>)

#### あなたなら何を試せるか

- **資料を読んで試す**　人工試験と屋外試験の資料を読み、色の変化と割れを同じ尺度で順位づけできるか確認してみてください。
- **コードや装置を動かして試す**　同じ3種類を人工試験と屋外に置き、場所と日付を添えて色変化と割れの順位を比べてみてください。

[GitHub の課題に書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/49>)

- [この研究の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues?q=is%3Aissue+label%3A%22%E6%8A%80%E8%A1%93%3A%E6%9D%90%E6%96%99%E3%81%8C%E5%8F%A4%E3%81%8F%E3%81%AA%E3%82%8B%E6%A7%98%E5%AD%90%E3%82%92%E3%80%81%E6%97%A9%E3%81%8F%E8%AA%BF%E3%81%B9%E3%82%8B%22>)
- [新しい案を書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/new?title=%E3%80%90%E6%9D%90%E6%96%99%E3%81%8C%E5%8F%A4%E3%81%8F%E3%81%AA%E3%82%8B%E6%A7%98%E5%AD%90%E3%82%92%E3%80%81%E6%97%A9%E3%81%8F%E8%AA%BF%E3%81%B9%E3%82%8B%E3%80%91&body=%E5%9B%B3%E9%91%91%E3%81%AE%E9%A0%81%EF%BC%9A%E7%A0%94%E7%A9%B6%E3%80%8E%E6%9D%90%E6%96%99%E3%81%8C%E5%8F%A4%E3%81%8F%E3%81%AA%E3%82%8B%E6%A7%98%E5%AD%90%E3%82%92%E3%80%81%E6%97%A9%E3%81%8F%E8%AA%BF%E3%81%B9%E3%82%8B%E3%80%8F%0A%0A>)
- [GitHub の研究の部屋を見る](<https://github.com/imprint283-boop/himitsu-dougu/tree/main/kenkyu/zairyo-no-rekka/>)

## 何を解く研究か

光や湿り気の強さを決めて、傷み方を比べる

材料を外で長く使うと、どう傷むかを早く調べる方法です。光や水、湿り気、温度を決めて、材料にどんな傷みが出るかを見ます。色が変わるまでの時間と、表面が割れるまでの時間は、別々に記録できます。

調べた日　2026年12月7日

## 今どこまで来た？

材料に光を当てる時間と、表面がぬれる時間を決めて試せます。Q-Lab は ASTM G154（紫外線や湿り気で材料を傷ませる試験の規格）を解説しています。代表的な周期では、4時間か8時間の紫外線と、4時間の結露（水蒸気が冷えて表面に水滴が付くこと）を組み合わせます。

## 問いの測り方と条件

<a name="toi-zairyo-no-rekka-weathering-order"></a>

### 試験で先に傷む試料は、外でも先に傷む？

傷む速さだけでは、実際に使う場所でどう傷むかは分かりません。同じ傷み方になるかを確かめます。

- 越えたと言える線　3種類の試料を人工試験と屋外設置の両方で比べます。色の変化と表面の割れについて、それぞれ変化の順位を出します。実施場所と日付も残します。
- 向いている人　材料の耐久試験をする人

- [タイムふろしきの研究室](<../../dougu/time-furoshiki/README.md#toi-zairyo-no-rekka-weathering-order>)

## いちばん進んだ仕組み

### 紫外線と結露をくり返す

1970年 · Q-Lab

外で材料が傷む条件の一部を、光と水滴を交互に使って再現します。Q-Lab は1970年に QUV（紫外線と湿り気を使う試験機）を導入しました。同社の現在の ASTM G154 の解説では、代表的な周期に4時間か8時間の光と、4時間の結露を組み合わせます。乾いたままの見た目だけでは比べられません。

- [メーカーの沿革](<https://www.q-lab.com/company/about-q-lab/history>)
- [試験の周期](<https://www.q-lab.com/weathering/weathering-test-standards/ASTM-G154>)
- [現行の試験機](<https://www.q-lab.com/weathering/equipment-accessories/quv>)

### キセノン光で広い波長を当てる

2023年 · Atlas

幅広い種類の光を当て、水をかけて材料を試す装置もあります。Atlas は2023年の資料で、Ci4400 のランプの改良を紹介しました。この装置は、6,500 Wの水冷キセノンアーク光源（水で冷やす、キセノンガスの放電ランプ）を備えています。試料（試験に使う材料）に水をかける機能もあります。ランプの電力と試料の表面が受けた光の量は、別々に記録します。

- [試験機の仕様とランプ](<https://www.atlas-mts.com/products/xenon-weathering-instruments/ci4400-weather-ometer>)

### SPHERE の紫外線による加速試験

2024年 · NIST

強い光をむらなく当てて、塗膜（塗料が乾いてできた膜）などを傷ませる装置もあります。直径2 mの球を使い、試料に290〜400 nm（ナノメートル）の紫外線を均一に当てます。こうして、材料の劣化（時間がたって傷み、性質が変わること）を調べます。

- [NIST の装置資料](<https://www.nist.gov/laboratories/tools-instruments/sphere>)

## データと物差し

### 使えるデータ

この頁で紹介できるデータは、まだありません。

### どう測るか

- **試料が受けた条件**　材料の傷み方を比べられるように、試料が受けた条件を残します。光の種類と照射時間、結露や散水の条件、試料の温度を記録します。屋外で何年たったかとは別に扱います。
  - [Q-Lab の試験サイクル](<https://www.q-lab.com/weathering/weathering-test-standards/ASTM-G154>)
  - [Atlas の制御項目](<https://www.atlas-mts.com/products/xenon-weathering-instruments/ci4400-weather-ometer>)

## まだ解けていない壁

- 試験機の中で先に傷んだ材料が、どの屋外の場所でも先に傷むかは分かりません。

## この研究が効く道具と機能

- [タイムふろしき](<../../dougu/time-furoshiki/README.md>)／古くなる変化を早く起こせる　タイムふろしきのように物が古くなる変化を早く起こせるかを調べます。光や水を当て、試料の色や表面がどう劣化するかを短い時間で比べます。
