[図鑑の研究「立体の模型を作る」を読む](<https://himitsu-dougu-zukan.pages.dev/#r-rittai-no-mokei>)

# 立体の模型を作る

## この研究に関わる問い

### [写真から元の箱の寸法を取り戻せる？](<#toi-keshiki-wo-rittai-ni-box-dimensions>)

#### あなたなら何を試せるか

- **資料を読んで試す**　箱の写真と寸法表を見て、縮尺合わせに使う辺と、答え合わせに残す辺を分けてみてください。
- **コードや装置を動かして試す**　写真から箱を復元し、寸法合わせに使わなかった5か所で実物との差を測り、2 mmの線と欠けた面を記録してみてください。

[GitHub の課題に書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/33>)

### [小さなまま、元と同じ動きをする？](<#toi-rittai-no-mokei-miniature-motion>)

#### あなたなら何を試せるか

- **資料を読んで試す**　可動部が一つの模型を選び、元の模型と縮めた模型の動きの端をどこで読むか図にしてみてください。
- **コードや装置を動かして試す**　非電動の模型で元の大きさと小さい大きさの可動範囲と100回の作動結果を並べてみてください。

[GitHub の課題に書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/37>)

### [穴と溝はどちらが先に消える？](<#toi-rittai-no-mokei-minimum-opening>)

#### あなたなら何を試せるか

- **資料を読んで試す**　造形機の仕様表を読み、画素やノズルの幅と、実際に残った穴の幅を別々に記録できる表を作ってみてください。
- **コードや装置を動かして試す**　同じ造形機で二つの縮尺を各3個作り、穴・開いた溝・線で実際に残った最小幅を比べてみてください。

[GitHub の課題に書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/34>)

### [家具の目印は、何分の一まで残る？](<#toi-rittai-no-mokei-scale-landmarks>)

#### あなたなら何を試せるか

- **資料を読んで試す**　縮めた家の絵を三つ見比べ、どれが同じ家具かを選ぶのに使えそうな目印を挙げてみてください。
- **コードや装置を動かして試す**　同じ家具を紙に三つの縮尺で描き、相手が見分けた目印の数と絵のマス数を比べてみてください。

[GitHub の課題に書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/32>)

- [この研究の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues?q=is%3Aissue+label%3A%22%E6%8A%80%E8%A1%93%3A%E7%AB%8B%E4%BD%93%E3%81%AE%E6%A8%A1%E5%9E%8B%E3%82%92%E4%BD%9C%E3%82%8B%22>)
- [新しい案を書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/new?title=%E3%80%90%E7%AB%8B%E4%BD%93%E3%81%AE%E6%A8%A1%E5%9E%8B%E3%82%92%E4%BD%9C%E3%82%8B%E3%80%91&body=%E5%9B%B3%E9%91%91%E3%81%AE%E9%A0%81%EF%BC%9A%E7%A0%94%E7%A9%B6%E3%80%8E%E7%AB%8B%E4%BD%93%E3%81%AE%E6%A8%A1%E5%9E%8B%E3%82%92%E4%BD%9C%E3%82%8B%E3%80%8F%0A%0A>)
- [GitHub の研究の部屋を見る](<https://github.com/imprint283-boop/himitsu-dougu/tree/main/kenkyu/rittai-no-mokei/>)

## 何を解く研究か

大きさを決めて、別の材料で同じ形を作る

物の形を残したまま、小さな模型を作る方法です。立体のデータでは、縦、横、高さの縮尺（元の大きさに対する比率）をそろえます。実物の模型は、材料を積み上げたり、樹脂（プラスチックなどの材料）を光で固めたりして作ります。

調べた日　2026年12月7日

## 今どこまで来た？

形を作る機械は、どれくらい大きく、どれくらい細かく作れるでしょうか。A1 mini の公称造形範囲（メーカーが示す、形を作れる範囲）は180×180×180 mmです。細かい模様を描けるかを見る目安は、光を当てるひとマスの幅です。Form 4 は、面内の公称画素（光を当てる面で、メーカーが示すひとマスの幅）が50 µm（0.05 mm）です。

## 問いの測り方と条件

<a name="toi-keshiki-wo-rittai-ni-box-dimensions"></a>

### 写真から元の箱の寸法を取り戻せる？

写真を増やしても、元の物と寸法が合った模型になるとは限りません。

- 越えたと言える線　寸法を合わせるのに使わなかった辺を、5か所測ります。測った辺すべてで、元の箱との差が2 mm以内なら条件を満たします。欠けた面の数も記録します。
- 向いている人　画像処理を試す人

- 関連する研究　[写真から、立体の景色を作る](<../../kenkyu/keshiki-wo-rittai-ni/README.md>)

<a name="toi-rittai-no-mokei-miniature-motion"></a>

### 小さなまま、元と同じ動きをする？

見た目を保てる縮尺と、機能を保てる縮尺を分けて確かめます。

- 越えたと言える線　動く部品が1つある非電動の模型を使います。縮めた後、可動範囲（部品が動ける範囲）と100回の作動結果を、元の物の記録と並べて残します。
- 向いている人　機械設計をする人

- [スモールライトの研究室](<../../dougu/small-light/README.md#toi-rittai-no-mokei-miniature-motion>)
- 関連する研究　[大きさが変わると、体の働きはどう変わるか](<../../kenkyu/ookisa-to-karada/README.md>)、[折りたたんで小さくする](<../../kenkyu/oritatande-chiisaku/README.md>)、[材料ごと、小さく縮める](<../../kenkyu/zairyo-wo-chijimeru/README.md>)

<a name="toi-rittai-no-mokei-minimum-opening"></a>

### 穴と溝はどちらが先に消える？

穴が開いているように見えても、棒が通る幅は別に確かめます。造形機の画素やノズル（材料の出口）の寸法だけでは、通る穴の最小幅は決まりません。

- 越えたと言える線　同じ機械を使い、2つの縮尺で模型を各3個作ります。穴、開いた溝、細い線のそれぞれについて、残った最小の幅を表にします。
- 向いている人　造形を試す人

- [スモールライトの研究室](<../../dougu/small-light/README.md#toi-rittai-no-mokei-minimum-opening>)
- 関連する研究　[材料ごと、小さく縮める](<../../kenkyu/zairyo-wo-chijimeru/README.md>)

<a name="toi-rittai-no-mokei-scale-landmarks"></a>

### 家具の目印は、何分の一まで残る？

絵なら、物を小さくしたときにどこが使いにくくなるかを、機械なしで問いにできます。

- 越えたと言える線　紙に描いた絵で、3つの縮尺を試します。相手が見分けた目印の数と、絵のマス数を記録します。
- 向いている人　だれでも


## いちばん進んだ仕組み

### 造形機の性能を測る共通の試験片

2014年 · NIST

同じ形を作っても、材料や作り方が違うと寸法に差が出ます。同じ設計の試験片（精度を測るために作る小さな見本）を、複数の材料や方式で造形します。機械の動きがずれて生まれた誤差と、材料や加工条件による寸法の差を見分けるための設計です。

- [論文・測定結果](<https://nvlpubs.nist.gov/nistpubs/jres/119/jres.119.017.pdf#page=1>)

### 樹脂を積む機械

2023年 · Bambu Lab

模型が機械に収まるかは、作れる範囲を見れば分かります。Bambu Lab は2023年に A1 mini を発表しました。造形範囲は180×180×180 mmです。たとえば、10 cmの物を半分にした模型は、この範囲に収まります。細い壁や穴をどこまで再現できるかは、別に測ります。

- [メーカー発表](<https://forum.bambulab.com/t/introducing-bambu-lab-a1-mini-a-colorful-gateway-to-3d-printing/28328>)
- [公式ストアの仕様](<https://jp.store.bambulab.com/products/a1-mini>)
- [PrusaSlicer の縮尺操作](<https://help.prusa3d.com/article/move-rotate-scale-tools_1914?product=prusaslicer>)

### 光で樹脂を固める機械

2024年 · Formlabs

模型に細かい模様を描けるかは、光を当てるひとマスの幅が目安になります。仕上がりの精度は、出来上がった物を別に測って確かめます。Formlabs は2024年に Form 4 を発表しました。メーカーの説明では、面内の画素は50 µmです。棒などが通る穴の直径や輪郭の誤差は、試験片で確かめます。

- [メーカー発表と仕様](<https://formlabs.com/company/press/formlabs-launches-form-4-its-fastest-most-versatile-3d-printer/>)

## データと物差し

### 使えるデータ

この頁で紹介できるデータは、まだありません。

### どう測るか

- **縮尺のずれ**　図鑑では、出来上がった模型がねらいどおりの大きさかを確かめます。元の物の寸法に縮尺を掛け、模型の目標の寸法を出します。目標の寸法と、模型を測った値との差を、3方向それぞれ mm で記録します。
- **残った細部**　図鑑では、どんな細部が小さく作っても残るかを確かめます。線、穴、すき間に分けて、残った最小寸法を記録します。穴が見えたかと、棒が通ったかは、分けて記録します。

## まだ解けていない壁

- 画素が細かくても、模型でどこまで細かい部分が残るかは別に測ります。造形後も開いている穴の最小径（いちばん小さな穴の直径）や、輪郭の誤差は、画素の細かさだけからは分かりません。

## この研究が効く道具と機能
