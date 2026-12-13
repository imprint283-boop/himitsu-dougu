図鑑の頁：『どこでもドア』の研究室

# どこでもドアの研究室

ドアを作る仕事を4つに分けます。一番の壁は、遠くへ通れる道を開いて保つことです。

調べた日　2026年12月8日

[GitHub の作業場を見る](<https://github.com/imprint283-boop/himitsu-dougu>)

## 以前の問いを読む

<a name="toi-1"></a>

- [以前の問い1（GitHub #14）](<https://github.com/imprint283-boop/himitsu-dougu/issues/14>)

<a name="toi-2"></a>

- [以前の問い2（GitHub #15）](<https://github.com/imprint283-boop/himitsu-dougu/issues/15>)

<a name="toi-3"></a>

- [以前の問い3（GitHub #16）](<https://github.com/imprint283-boop/himitsu-dougu/issues/16>)

<a name="toi-4"></a>

- [以前の問い4（GitHub #17）](<https://github.com/imprint283-boop/himitsu-dougu/issues/17>)

<a name="toi-5"></a>

- [以前の問い5（GitHub #18）](<https://github.com/imprint283-boop/himitsu-dougu/issues/18>)

<a name="toi-6"></a>

- [以前の問い6（GitHub #19）](<https://github.com/imprint283-boop/himitsu-dougu/issues/19>)

ファンが作る非公式の図鑑。部品の分け方は、この図鑑の考えです。

## 1 行き先を決める

**出来た**

### 何をする部品か

地名や住所から、どこにドアを開くかを決めます。ここで選んだ場所を、撮影や通り道を作る部品へ渡します。

### 今いちばん進んだ研究・製品

- **衛星の電波で地図上の位置を求める（GPS）**（2026年・米国連邦航空局・実測）

  米国連邦航空局が1〜3月に観測局で調べました。地面に沿った位置のずれは、測定の95%で2.95 m以内でした。

  屋外の位置を決められますが、建物の階やドアの名前は地図に別に登録します。

  [米国連邦航空局の報告書、図5-2](<https://www.nstb.tc.faa.gov/reports/SPS_PAN_Report_133_v1.0.pdf#page=36>)

- **音とカメラで建物の中の位置を求める**（2026年・Xue・Zhuge・Wang・実測）

  室内に音とカメラを使う機器を置きました。事務室を歩くスマホの位置のずれは平均11.5 cmでした。

  機器を置いた室内では位置を求められますが、ドアの名前と結ぶには建物の案内図が要ります。

  [論文、表7](<https://www.mdpi.com/1424-8220/26/2/717>)

### 技術の壁

- 地図にある場所は、住所や名前で選べます。屋内では衛星の電波が届きにくくなります。ドアまで選ぶには、階と入口の位置を地図に足します。
  - [Google マップ ヘルプ「Google マップで場所を検索する」](<https://support.google.com/maps/answer/3092445?hl=ja>)
  - [米国政府 GPS Accuracy、屋内での受信と地図の誤り](<https://archive.gps.gov/systems/gps/performance/accuracy/>)
  - [Xue・Zhuge・Wang（2026）、音とカメラを使った屋内での位置の測定、表7](<https://www.mdpi.com/1424-8220/26/2/717>)

### 技術者の問い

<a name="toi-basho-wo-erabu-same-name-library"></a>

#### 問い1　名前が同じ場所を選び分けられるか

検索で場所が見つかっても、行きたい入口を選べなければ役に立ちません。

- 越えたと言える線　同じ図書館名だけの札と、町の名前や入口の絵もある札を用意します。札の種類ごとに、別々の5組が選んだ結果を残します。どちらの場合も、目的の町は先に伝えます。選び間違いと、何を手がかりに選んだかを残します。
- 向いている人　だれでも。紙の絵で試せます。
- 関連する研究　[地図で行き先の位置を決める](<../../kenkyu/basho-wo-erabu/README.md>)
- 結果を残す場所　[GitHub の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues/14>)

この部品の研究の頁　[地図で行き先の位置を決める](<../../kenkyu/basho-wo-erabu/README.md>)、[場所を見分ける](<../../kenkyu/basho-wo-miwakeru/README.md>)

同じ研究がつながる道具：[四次元ポケット](<../../dougu/yojigen-pocket/README.md>)（ほしい物を選んで出す）、[とりよせバッグ](<../../dougu/toriyose-baggu/README.md>)（その一つが、今どこにあるかを知る）

## 2 向こうの様子を見る

**とちゅう**

### 何をする部品か

選んだ場所の今の様子を、ドアの枠に映します。横に動くと、手前の物のかげにあった景色も見えてきます。

### 今いちばん進んだ研究・製品

- **遠くの人を立体で映す会議の画面（Google Beam）**（2025年・Google・製品仕様）

  Googleは、顔の位置に合わせて毎秒60枚で映すと発表しました。前の試作は、グーグルの立体通話研究（Project Starline）です。

  人と対面する窓に近づきましたが、会議の席から部屋全体をのぞく装置ではありません。

  [Googleの発表](<https://blog.google/innovation-and-ai/technology/ai/io-2025-keynote/>)、[試作の論文、画面と見る位置](<https://storage.googleapis.com/gweb-research2023-media/pubtools/6448.pdf>)

- **写真から立体の景色を作る研究（3D Gaussian Splatting）**（2023年・Kerblら・実測）

  チームは事前に撮った写真から立体の景色を作りました。画面の縦に点が1,080個ある映像を、毎秒30枚以上で描きました。

  別の角度からの見え方を作れますが、撮影後に動いた人や物までは映せません。

  [論文本文・1080pでの描画](<https://arxiv.org/html/2308.04079#S1>)、[動画・コード・撮影データ](<https://repo-sam.inria.fr/fungraph/3d-gaussian-splatting/>)

### 技術の壁

- ドア大の画面に、足元から奥までの今の景色を映したい。立体通話の試作は座った人を映す設計でした。同じパソコンで送受信しても、表示まで平均約106ミリ秒でした。約0.1秒です。
  - [Lawrence ら（2021）、Project Starline の立体映像と見る位置](<https://storage.googleapis.com/gweb-research2023-media/pubtools/6448.pdf>)
- 撮影から表示までの時間と、横に動ける範囲を両方詰めます。撮るカメラが届かない物のかげは、映像だけでは埋まりません。
  - [Lawrence ら（2021）、Project Starline の立体映像と見る位置](<https://storage.googleapis.com/gweb-research2023-media/pubtools/6448.pdf>)
  - [Kerblら（2023）、事前に撮影した写真から別の角度の景色を描く](<https://repo-sam.inria.fr/fungraph/3d-gaussian-splatting/>)

### 技術者の問い

<a name="toi-keshiki-wo-rittai-ni-live-window-parallax"></a>

#### 問い2　横に動くと物のかげが見える、生中継の窓を作れる？

撮影と画面をつなぐと、出口の足元までのぞける窓に近づきます。

- 越えたと言える線　別室のカメラ数台とドア大の画面を使います。見る人が左右に計60 cm動けるようにします。手前の箱のかげから、動く目印が見えれば成功です。撮影から表示までの遅れは0.1秒以内を目標にします。
- 向いている人　カメラ、立体映像、画面を作る人
- 関連する研究　[写真から、立体の景色を作る](<../../kenkyu/keshiki-wo-rittai-ni/README.md>)
- 結果を残す場所　[GitHub の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues/79>)

<a name="toi-keshiki-wo-rittai-ni-held-out-views"></a>

#### 問い3　のぞいた向きと奥の見え方が合うか

奥行きがあるように見えるかと、元の景色を正しく再現できるかを、別々に確かめます。

- 越えたと言える線　同じ場面で、固定画像と立体表示を試します。立体を作るときに撮っていない10視点で、正解画像と見比べます。手前の物の裏が正しく出た数を、固定画像と立体表示それぞれで残します。
- 向いている人　画像処理を試せる人
- 関連する研究　[写真から、立体の景色を作る](<../../kenkyu/keshiki-wo-rittai-ni/README.md>)
- 結果を残す場所　[GitHub の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues/15>)

<a name="toi-keshiki-wo-rittai-ni-first-view-delay"></a>

#### 問い4　初めて開く人を待たせないか

待ち時間の平均値だけを見ても、ときどき長く待つことには気づきにくいです。

- 越えたと言える線　同じ3場面を使い、初回と再表示でそれぞれ20回測ります。場面が分かる絵が出るまでの、中央値と95パーセンタイルを出します。
- 向いている人　プログラムを書ける人
- 関連する研究　[写真から、立体の景色を作る](<../../kenkyu/keshiki-wo-rittai-ni/README.md>)
- 結果を残す場所　[GitHub の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues/16>)

<a name="toi-hanareta-hito-to-hanasu-live-status"></a>

#### 問い5　録画をライブと間違えないか

今、足元が空いているかを判断するときに、古い映像を使わずにすむようにします。

- 越えたと言える線　撮影済み、ライブ、通信切断の3状態を各5例見せます。すべての状態を正しく見分けられる表示案と、それを確かめた試験記録がそろえば、出来たと言えます。
- 向いている人　表示を作る人と見て試す人
- 関連する研究　[離れた人と話す](<../../kenkyu/hanareta-hito-to-hanasu/README.md>)
- 結果を残す場所　[GitHub の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues/17>)

<a name="toi-deguchi-no-haba-wo-hakaru-entrance-screen"></a>

#### 問い6　入口を使えるか、見るだけで分かるか

建物の中央に着いても、自分が通れる入口を選べるとは限りません。

- 越えたと言える線　段差と入口の幅の実測値（実際に測った値）がある5件を使います。画面を見てその入口を使えるか判断し、結果を実測と比べます。画面からは判断する手がかりが得られなかった例も書きます。
- 向いている人　調べる人と、施設の許可を得て測れる人
- 関連する研究　[写真から、立体の景色を作る](<../../kenkyu/keshiki-wo-rittai-ni/README.md>)
- 結果を残す場所　[GitHub の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues/18>)

この部品の研究の頁　[写真から、立体の景色を作る](<../../kenkyu/keshiki-wo-rittai-ni/README.md>)、[離れた人と話す](<../../kenkyu/hanareta-hito-to-hanasu/README.md>)、[場所を見分ける](<../../kenkyu/basho-wo-miwakeru/README.md>)、[出口の通れる幅を測る](<../../kenkyu/deguchi-no-haba-wo-hakaru/README.md>)

同じ研究がつながる道具：[四次元ポケット](<../../dougu/yojigen-pocket/README.md>)（ほしい物を選んで出す）、[とりよせバッグ](<../../dougu/toriyose-baggu/README.md>)（その一つが、今どこにあるかを知る）

## 3 ここと向こうをつなぐ

**まだ・一番の壁**

### 何をする部品か

選んだ場所へ、一歩で届く通り道を作ります。人や荷物が通り終わるまで、道を開いたまま保ちます。

### 今いちばん進んだ研究・製品

- **通れる空間の近道（ワームホール）を開いて保つ理論**（1988年・Morris・Thorne・理論計算）

  一番狭い所の半径が10 mの例を考えました。そこを道に沿って引く強さは、約5×10⁴⁰ Paです。Paは1 m²あたりの力を表す単位です。

  何が道を支えるかの条件は出せましたが、その引っ張りを支える物は見つかっていません。

  [論文、式(15)–(16)](<https://pages.jh.edu/rrynasi1/spacetime/eprints/Morris%2BThorne1988WormholesInSpacetime%2BTheirUseForInterstellarTravel.pdf#page=5>)

- **ごく近い金属どうしが引き合う実験（カシミール効果）**（1997年・Lamoreaux・実測）

  金属の平面と丸い面のすき間を0.6〜6 μmにして、引く力を測りました。1 μmは1 mmの千分の一です。

  真空より低いエネルギーを考える手がかりです。実験で測ったのは金属を引く力です。

  [力を測った論文](<https://web.mit.edu/~kardar/www/research/seminars/Pressure/papers/PRL-Lamoreaux.pdf>)

- **通り道を計算機の中でまねる実験**（2022年・Jafferisら・計算機での実験）

  量子計算で使う情報の単位（量子ビット）を9個使いました。近道を通るときに似た信号を調べました。模型に特有の特徴だという異論が出ました。実験した側は反論しました。

  理論の特徴を調べる道具にはなりますが、計算機の外に穴は開いていません。

  [実験論文と回路](<https://lss.fnal.gov/archive/2022/pub/fermilab-pub-22-887-qis.pdf>)、[2023年の異論](<https://arxiv.org/abs/2302.07897>)、[研究チームの返答](<https://arxiv.org/abs/2303.15423>)

### 物理の決まりの壁

- この理論では、道を開いたまま保つのに特別な物が要ります。最も狭い所では、道に沿って引く強さが鍵です。その強さが、体積あたりのエネルギーを上回る必要があります。ふつうの物質ではこの条件を満たせません。
  - [Morris・Thorne（1988）、通り道を開いて保つ物質の条件、式(15)–(16)と本文](<https://pages.jh.edu/rrynasi1/spacetime/eprints/Morris%2BThorne1988WormholesInSpacetime%2BTheirUseForInterstellarTravel.pdf>)
- 負のエネルギーは、ここでは基準の真空より低いエネルギーを指します。特定の模型では、その強さと保てる時間に上限があります。金属の間の力をそのまま、通り道を支える量と比べることはできません。
  - [Lamoreaux（1997）、金属の平面と丸い面の間の力の測定](<https://web.mit.edu/~kardar/www/research/seminars/Pressure/papers/PRL-Lamoreaux.pdf>)
  - [Ford・Roman（1996）、負のエネルギーの大きさと持続時間の制約](<https://arxiv.org/abs/gr-qc/9510071>)

### 技術者の問い

<a name="toi-jiku-no-chikamichi-one-metre-opening"></a>

#### 問い7　人が通れる幅の近道を、何で開いたまま保てる？

道が閉じる前に、人が両向きに通れる設計を考えられます。

- 越えたと言える線　最も狭い幅が1 m以上の模型を一つ選びます。開き続けるのに要る力とエネルギーの分布を求めます。候補の場で出せる値を、同じ単位と時間幅で比べます。幅を保てる時間と、条件が重なるかを式で示せれば前進です。
- 向いている人　重力の理論、真空のエネルギーを研究する人
- 関連する研究　[遠くへの近道を調べる](<../../kenkyu/jiku-no-chikamichi/README.md>)
- 結果を残す場所　[GitHub の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues/75>)

この部品の研究の頁　[遠くへの近道を調べる](<../../kenkyu/jiku-no-chikamichi/README.md>)

同じ研究がつながる道具：[人生やりなおし機](<../../dougu/jinsei-yarinaoshi-ki/README.md>)（読み取った記憶と力を、選んだ年齢の本人へ届ける）、[タイムマシン](<../../dougu/time-machine/README.md>)（出発より前の時に着く）、[とりよせバッグ](<../../dougu/toriyose-baggu/README.md>)（袋の口を、その物のすぐそばへつなぐ）

## 4 人や物が通る

**まだ**

### 何をする部品か

行き先で人や荷物を受け取れるようにします。Aは向こうで組み直す案、Bは同じ体や荷物が道を通る案です。

### 今いちばん進んだ研究・製品

- **光の粒の性質を衛星へ渡す実験（量子テレポーテーション）**（2017年・Renら・実測）

  地上から最大1,400 km離れた衛星へ、光の粒の状態を渡しました。6種類の入力で、元の状態との一致度は平均0.80でした。

  Aの情報を渡す仕事に近い一方、光の粒そのものや荷物を組み立てた実験ではありません。

  [実験論文、図1と図2](<https://arxiv.org/pdf/1707.00934>)

- **原子を光でつまみ、一つずつ並べる実験**（2026年・Lim・Mamann・Pichardら・実測）

  チームは約−269 ℃で、最大1,024個の原子を並べました。決めた位置に原子が一つずつ入ったという意味です。

  Aの組み立て側の手がかりですが、結びついた原子から材料を組み直した実験ではありません。

  [実験論文、図5](<https://thierry-lahaye.org/wp-content/uploads/2026/08/2026-lim-defect-free-1024-prxq-7-033032.pdf>)

- **原子をいっせいに動かして並べる実験**（2026年・Hoareら・実測）

  ルビジウム原子100個の並べ替えは20ミリ秒未満でした。1秒の50分の1より短い時間です。論文は査読前です。

  Aの組み立て時間を詰める手がかりですが、離れた装置で読み取る時間は含みません。

  [論文の公開原稿、実験結果](<https://arxiv.org/html/2610.21609v1#S3>)

### 物理の決まりの壁

- **A　読み取って、向こうで組み立てる**　体重70 kgの体には約7×10²⁷個の原子があると見積もれます。原子の位置に加え、つながりや動きも要ります。未知の状態を何でも写せる装置は作れません。これが、写せない決まり（no-cloning theorem）です。量子テレポーテーションでは、元の粒にその状態は残りません。通常の通信も要るので、光より速くは伝わりません。
  - [Ren ら（2017）、地上から衛星へ量子状態を転送、本文と図2](<https://arxiv.org/pdf/1707.00934>)
  - [Rex・Wolfson『Essential College Physics』第2版、例題1.9、人体の原子数の見積もり](<https://cognella-titles-sneakpreviews.s3-us-west-2.amazonaws.com/82646-1A-URT/82646-1A_SP.pdf#page=22>)
  - [Bennettら（1993）、未知の状態を移す手順と元の状態が失われる理由](<https://isy.gitlab-pages.liu.se/icg/phd-courses/quantum_foundations/assignments/Bennett1993.pdf>)
  - [Wootters・Zurek、未知の量子状態を完全にコピーできない理由](<https://physicstoday.aip.org/quick-study/the-no-cloning-theorem>)
- **B　つないだ道を、体ごと通る**　部品3で開いたまま保てる道ができてから考えます。体の頭と足を別々に引く力が強すぎると、通れません。人や荷物が通る間に、道が崩れないかも課題です。
  - [Morris・Thorne（1988）、通り道を開いて保つ物質の条件、式(15)–(16)と本文](<https://pages.jh.edu/rrynasi1/spacetime/eprints/Morris%2BThorne1988WormholesInSpacetime%2BTheirUseForInterstellarTravel.pdf>)

### 技術者の問い

<a name="toi-genshi-wo-naraberu-atomic-pattern-transfer"></a>

#### 問い8　原子の並びを読み、別の場所で一秒以内に組み直せる？

A案の最初の一歩です。読み取りから、離れた装置で組み直すまでを試します。

- 越えたと言える線　一種類の原子を使い、試す相手に伏せた100個の配置を用意します。位置の記録だけを送り、離れた装置で同じ配置を作ります。読み始めから配置がそろうまで一秒以内が目標です。読み取りと組み立ての時間は、別々に残します。
- 向いている人　原子を動かす装置、計測、制御を作る人
- 関連する研究　[原子を光でつまんで並べる](<../../kenkyu/genshi-wo-naraberu/README.md>)
- 結果を残す場所　[GitHub の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues/69>)

<a name="toi-jiku-no-chikamichi-same-object-evidence"></a>

#### 問い9　体の移動を、画像や複製と見分けられるか

量子状態の転送（状態の情報を移すこと）、遠隔表示（離れた場所を画面に映すこと）、物体の移動は、別々の成功として数えます。

- 越えたと言える線　印を付けた試料（実験に使う物）を使います。人体は使いません。異なる場所での計測をもとに、印を付けた同じ実物が移ったと判定する基準を示します。何をどう測るかは、この図鑑ではまだ決めていません。実験を再現するために必要な観測も、第三者が読める形で示します。
- 向いている人　物理を調べる人
- 関連する研究　[光が持つ情報を、遠くへ移す](<../../kenkyu/ryoshi-no-jotai-wo-utsusu/README.md>)
- 結果を残す場所　[GitHub の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues/19>)

この部品の研究の頁　[光が持つ情報を、遠くへ移す](<../../kenkyu/ryoshi-no-jotai-wo-utsusu/README.md>)、[原子を光でつまんで並べる](<../../kenkyu/genshi-wo-naraberu/README.md>)

## 試した結果の残し方

問いが公開されたら、その問いの GitHub に結果を書けます。
出来たこと、使った道具や条件、見せられる実例を残してください。

掲載前の試作や、研究の説明のまちがいもメールで送れます。
[試作やまちがいを送る窓口](<mailto:toraos283@gmail.com>)

問いが進んだら、図鑑の頁に結果を反映します。
載せてよいと言った人の名前を添えます。

[結果の残し方を読む](<https://github.com/imprint283-boop/himitsu-dougu/blob/main/KEKKA.md>)
