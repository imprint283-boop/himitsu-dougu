[図鑑の研究「すき間なく、たくさんしまう」を読む](<https://himitsu-dougu-zukan.pages.dev/#r-sukima-wo-herasu>)

# すき間なく、たくさんしまう

## この研究に関わる問い

### [よく使う物を手前にすると全員が得をする？](<#toi-hako-wo-hakobu-frequent-items-first>)

#### あなたなら何を試せるか

- **資料を読んで試す**　注文の列をよく使う物とめったに使わない物に分け、平均だけでは見落としそうな注文を挙げてみてください。
- **コードや装置を動かして試す**　同じ注文列で品物を手前に移す前後を試し、二つの頻度の組ごとに待ち時間の中央値と最大を比べてみてください。

[GitHub の課題に書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/60>)

### [しまう場所を減らしても待ち時間は延びない？](<#toi-hako-wo-hakobu-storage-wait>)

#### あなたなら何を試せるか

- **資料を読んで試す**　保管の図と搬送の仕様を読み、箱の交換時間と注文から受け取るまでの待ち時間を分けた表を作ってみてください。
- **コードや装置を動かして試す**　同じ箱と20件の注文で、面積を25%以上減らした配置と元の配置の待ち時間の中央値と最大を比べてみてください。

[GitHub の課題に書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/58>)

### [どこまで口を小さくできる？](<#toi-oritatande-chiisaku-box-opening>)

#### あなたなら何を試せるか

- **資料を読んで試す**　紙箱の寸法図から、向きを変えると必要な口の幅と高さがどう変わりそうか書き出してみてください。
- **コードや装置を動かして試す**　紙箱5種類を決めた向きで四角い口に通し、箱をつぶさずに通る幅と高さの組を箱ごとに記録してみてください。

[GitHub の課題に書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/61>)

- [この研究の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues?q=is%3Aissue+label%3A%22%E6%8A%80%E8%A1%93%3A%E3%81%99%E3%81%8D%E9%96%93%E3%81%AA%E3%81%8F%E3%80%81%E3%81%9F%E3%81%8F%E3%81%95%E3%82%93%E3%81%97%E3%81%BE%E3%81%86%22>)
- [新しい案を書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/new?title=%E3%80%90%E3%81%99%E3%81%8D%E9%96%93%E3%81%AA%E3%81%8F%E3%80%81%E3%81%9F%E3%81%8F%E3%81%95%E3%82%93%E3%81%97%E3%81%BE%E3%81%86%E3%80%91&body=%E5%9B%B3%E9%91%91%E3%81%AE%E9%A0%81%EF%BC%9A%E7%A0%94%E7%A9%B6%E3%80%8E%E3%81%99%E3%81%8D%E9%96%93%E3%81%AA%E3%81%8F%E3%80%81%E3%81%9F%E3%81%8F%E3%81%95%E3%82%93%E3%81%97%E3%81%BE%E3%81%86%E3%80%8F%0A%0A>)
- [GitHub の研究の部屋を見る](<https://github.com/imprint283-boop/himitsu-dougu/tree/main/kenkyu/sukima-wo-herasu/>)

## 何を解く研究か

箱の向きと並べ方を選んで、同じ場所により多く入れる

荷物そのものを小さくする方法と、しまう場所のすき間を減らす方法を比べます。柔らかい荷物は、空気を抜いてかさを減らせます。硬い箱は、大きさを変えずに、置く場所と向きを選びます。

調べた日　2026年12月7日

## 今どこまで来た？

箱を詰める機械を動かし、使える場所を箱でどれだけ埋めたかを調べた研究があります。Packing Configuration Tree の著者公開版では、実機で6,891箱を扱いました。大型箱の空間利用率（積める場所のうち箱が占めた割合）は57.4%でした。

## 問いの測り方と条件

<a name="toi-hako-wo-hakobu-frequent-items-first"></a>

### よく使う物を手前にすると全員が得をする？

平均の待ち時間が短くなっても、めったに使わない物は、前より長く待つことがあります。

- 越えたと言える線　よく使う物とめったに使わない物を分けた注文の列を作ります。両方の待ち時間の中央値と一番長かった時間を、物を移す前後で比べます。
- 向いている人　最適化が好きな人

- [四次元ポケットの研究室](<../../dougu/yojigen-pocket/README.md#toi-hako-wo-hakobu-frequent-items-first>)
- 関連する研究　[倉庫の箱を、手元まで運ぶ](<../../kenkyu/hako-wo-hakobu/README.md>)

<a name="toi-hako-wo-hakobu-storage-wait"></a>

### しまう場所を減らしても待ち時間は延びない？

使う場所は小さくしながら、欲しい物は出しやすくする必要があります。

- 越えたと言える線　同じ箱と20件の注文で試します。箱が取る面積を25%以上減らし、待ち時間の中央値が元と同じか短ければ、出来たと言えます。最も長く待った時間も残します。
- 向いている人　棚の使い方を考える人

- [四次元ポケットの研究室](<../../dougu/yojigen-pocket/README.md#toi-hako-wo-hakobu-storage-wait>)
- 関連する研究　[倉庫の箱を、手元まで運ぶ](<../../kenkyu/hako-wo-hakobu/README.md>)

<a name="toi-oritatande-chiisaku-box-opening"></a>

### どこまで口を小さくできる？

荷物が入るかどうかは、容積に加えて、荷物の向きと受け取り口の形でも決まります。

- 越えたと言える線　形の違う紙箱5種類について、どの向きで通してよいかを決めます。箱をつぶさずに通せる四角い口の幅と高さを、組にして記録します。
- 向いている人　工作が好きな人

- [四次元ポケットの研究室](<../../dougu/yojigen-pocket/README.md#toi-oritatande-chiisaku-box-opening>)
- 関連する研究　[折りたたんで小さくする](<../../kenkyu/oritatande-chiisaku/README.md>)

## いちばん進んだ仕組み

### OR-Tools の箱詰め問題

2026年 · Google

荷物を詰める箱の数を、できるだけ減らす方法があります。この公開例では、品物の重さと箱の容量を条件に、箱の数が最小になる詰め方を求めます。公開資料は2026年に更新されました。硬い荷物を立体の箱に詰めるときは、縦・横・高さや、どの向きに回せるかも条件になります。

- [定式化と実装例](<https://developers.google.com/optimization/pack/bin_packing>)

### 空気を逃がし、ベルトを締める

2023年 · Sea to Summit

柔らかい荷物は、空気を抜きながら袋を締めるとかさを減らせます。Sea to Summit の2023年型 Evac は、ロールトップ（袋の口を巻いて閉じる部分）を使います。口を閉じた状態で5〜35 Lの5サイズがあります。5 L品は98 gです。4本のストラップ（締めるための帯）で荷物を圧縮します。底の生地は空気を両方向に通します。袋に入る量を示す表示容量と、荷物の圧縮率（縮める前と後のかさの割合）は別の数字です。

- [製品仕様と公式ストア](<https://seatosummit.com/products/the-evac-compression-dry-bag>)
- [2023年型の寸法比較](<https://support.seatosummit.com/hc/en-us/articles/19361716536724-2022-eVent-Compression-Dry-Sacks-compared-to-2023-Evac-Compression-Dry-Bags-sizes-and-volumes>)
- [生地が空気を通す仕組み](<https://support.seatosummit.com/hc/en-us/articles/20826958217364-How-does-an-Evac-Dry-Bag-Compression-Dry-Bag-work-Does-the-Evac-fabric-prevent-air-being-drawn-back-in>)

### 届いた箱をすき間へ積む

2025年 · 武漢大学・深圳大学など

次にどんな箱が届くか分からなくても、今ある空きに箱を置く方法があります。武漢大学・深圳大学などは、Packing Configuration Tree を2025年にオンラインで公表しました。箱を置ける場所を木構造（枝分かれで関係を表す形）で表します。著者公開本文では、実機で6,891箱を扱いました。平均9.8秒/箱で、平均19箱/パレット（荷物を載せる台）でした。大型箱の空間利用率は57.4%でした。

- [著者公開本文・実機試験](<https://arxiv.org/html/2504.04421>)
- [自分の寸法で試す別実装 PackingSolver](<https://github.com/fontanf/packingsolver>)

### 空気を抜いて、ふとんを薄くする袋

2026年 · レック

2026年12月に開いた製品説明では、かさは約3分の1です。掃除機でふとんの空気を吸い出す製品です。空気を抜いてかさを減らす方法は、ふとんのような柔らかい荷物に使えます。

- [レックの製品説明](<https://www.lec-online.com/c/11interior/4903320398900>)

## データと物差し

### 使えるデータ

- **PackingSolver**　手元の箱の寸法を指定し、どう詰められるかを調べるソフトです。ここで使うのは別実装（別のコードで動く仕組み）です。Packing Configuration Tree の実機試験の結果とは区別して使えます。
  - [公開コード](<https://github.com/fontanf/packingsolver>)

### どう測るか

- **荷物が空間を埋めた割合**　箱が使える場所をどれだけ埋めたかを測ります。箱の体積（占める空間の大きさ）の合計を、積めると決めた領域の体積と比べます。パレットの空間利用率と部屋の中の棚の密度では、分母（割合を出すときの全体）が異なります。
  - [実機試験・評価の節](<https://arxiv.org/html/2504.04421>)
- **手元に残るかさと重さ**　図鑑では、手元に置く箱の外寸（箱の外側を測った寸法）と、手元に持つ量を別々に測ります。離れた場所に預けた物の重さも記録します。

## まだ解けていない壁

- 使う場所が減っても、よく使う物をすぐ出せるとは限りません。取り出しが速くなるかは、待ち時間を別に測って確かめます。

## この研究が効く道具と機能

- [四次元ポケット](<../../dougu/yojigen-pocket/README.md>)／口より大きな物を通す　布の間の空気を抜き、ふとんを薄くします。口を通る太さまでかさが減れば、せまい口から出し入れできます。
