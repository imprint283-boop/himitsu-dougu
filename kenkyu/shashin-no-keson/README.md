[図鑑の研究「写真の欠けた所を補う」を読む](<https://himitsu-dougu-zukan.pages.dev/#r-shashin-no-keson>)

# 写真の欠けた所を補う

## この研究に関わる問い

### [隠れた模様を当てられる？](<#toi-shashin-no-keson-hidden-pattern>)

#### あなたなら何を試せるか

- **資料を読んで試す**　模様の途切れた紙を見て、線の続きが読めそうな箇所と合図が判断しづらい箇所を選んでみてください。
- **コードや装置を動かして試す**　紙の探偵遊びを三回行って、線がつながった回数と合図が合った回数を別々に数えてみてください。

[GitHub の課題に書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/45>)

### [補った場所が分かる見せ方は？](<#toi-shashin-no-keson-visible-reconstruction>)

#### あなたなら何を試せるか

- **資料を読んで試す**　画像の見本を読み、補った場所が分かりづらい例から、元の場所と区別する表示を一つ提案してみてください。
- **コードや装置を動かして試す**　見本10件を初めて見る5人に見せ、元からある場所と補った場所を正しく見分けた件数を、1人ずつ記録してみてください。

[GitHub の課題に書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/47>)

- [この研究の課題を見る](<https://github.com/imprint283-boop/himitsu-dougu/issues?q=is%3Aissue+label%3A%22%E6%8A%80%E8%A1%93%3A%E5%86%99%E7%9C%9F%E3%81%AE%E6%AC%A0%E3%81%91%E3%81%9F%E6%89%80%E3%82%92%E8%A3%9C%E3%81%86%22>)
- [新しい案を書く](<https://github.com/imprint283-boop/himitsu-dougu/issues/new?title=%E3%80%90%E5%86%99%E7%9C%9F%E3%81%AE%E6%AC%A0%E3%81%91%E3%81%9F%E6%89%80%E3%82%92%E8%A3%9C%E3%81%86%E3%80%91&body=%E5%9B%B3%E9%91%91%E3%81%AE%E9%A0%81%EF%BC%9A%E7%A0%94%E7%A9%B6%E3%80%8E%E5%86%99%E7%9C%9F%E3%81%AE%E6%AC%A0%E3%81%91%E3%81%9F%E6%89%80%E3%82%92%E8%A3%9C%E3%81%86%E3%80%8F%0A%0A>)
- [GitHub の研究の部屋を見る](<https://github.com/imprint283-boop/himitsu-dougu/tree/main/kenkyu/shashin-no-keson/>)

## 何を解く研究か

写真の欠けた所を、周りの様子を手がかりに描き足す

写真が傷んだときに、残っている部分を手がかりにして、欠けた所を補う研究です。傷や汚れのある写真で、見えなくなった所に何があったかを推定します。文字を読むときも、資料に残っていた線と、計算で補った線を分けて確かめます。

調べた日　2026年12月7日

## 今どこまで来た？

小さい画像で学ばせた方法を、より大きな画像でも比べた研究があります。画像の細かさを表すときは、画素（画像を作る小さな点）の数を見ます。LaMa の訓練には256×256画素の画像を使いました。論文の図6では、2048画素までの画像を比べています。

## 問いの測り方と条件

<a name="toi-shashin-no-keson-hidden-pattern"></a>

### 隠れた模様を当てられる？

周りを見て想像しやすい所と、隠れたままでは分からない所のちがいを調べます。

- 越えたと言える線　紙に線と小さな合図を描き、線の途中と合図を別の紙でかくします。見る人が両方を予想してから、かくした紙を外します。3回試し、線がつながった回数と合図が当たった回数を別々に残します。
- 向いている人　だれでも

- [タイムふろしきの研究室](<../../dougu/time-furoshiki/README.md#toi-shashin-no-keson-hidden-pattern>)

<a name="toi-shashin-no-keson-visible-reconstruction"></a>

### 補った場所が分かる見せ方は？

写真で補った所が元の姿に見えると、どこまでが実際に残っていた記録か判断しにくくなります。

- 越えたと言える線　初めて見る5人それぞれに、同じ見本10件を見せます。1件ずつ、元からある場所か、補った場所かを答えてもらいます。1人ずつ正しく見分けた件数を数え、5人とも10件中8件以上なら、出来たと言えます。
- 向いている人　表示を作る人

- [タイムふろしきの研究室](<../../dougu/time-furoshiki/README.md#toi-shashin-no-keson-visible-reconstruction>)

## いちばん進んだ仕組み

### 写真の傷とぼけを分けて直す

2020年 · 香港城市大学・Microsoft Research Asia など

古い写真のすじや汚れと、ぼけや粒状の雑音では、直し方を変える方法があります。香港城市大学・Microsoft Research Asia などが2020年に発表しました。実際の古写真、人工的に傷めた画像、傷む前の画像の3領域（画像を分けたグループ）を扱いました。すじや汚れを直す処理と、ぼけや粒状の雑音を直す処理に、別の経路を使いました。

- [CVPR 論文・方法](<https://openaccess.thecvf.com/content_CVPR_2020/papers/Wan_Bringing_Old_Photos_Back_to_Life_CVPR_2020_paper.pdf#page=3>)
- [研究コード（保管公開）](<https://github.com/microsoft/Bringing-Old-Photos-Back-to-Life>)

### 大きく欠けた画像を補う

2022年 · Samsung

写真が大きく欠けたときは、画像全体の模様が手がかりになります。Samsung のチームは2022年に、WACV（画像をコンピューターで扱う研究の会議）で LaMa を発表しました。この研究では、256×256画素の画像でモデルを訓練しました。論文の図6では2048画素まで比較しました。フーリエ畳み込み（模様の繰り返し方を手がかりに、画像全体の情報を拾う計算）で、画像全体の模様を捉えます。正解が残っていれば、補った所を元の画像と比べられます。実際の古写真を補う場合は、得られる証拠が違います。

- [WACV 論文・図6](<https://openaccess.thecvf.com/content/WACV2022/papers/Suvorov_Resolution-Robust_Large_Mask_Inpainting_With_Fourier_Convolutions_WACV_2022_paper.pdf#page=7>)
- [研究コードとモデル](<https://github.com/advimman/lama>)
- [論文の要旨と実験](<https://arxiv.org/abs/2109.07161>)

### 石に刻まれた文字を画像から補う

2025年 · 華南理工大学・INTSIG

古い資料に刻まれた文字は、傷の周りを手がかりに補う方法があります。華南理工大学と INTSIG は2025年に、AutoHDR を発表しました。傷の場所を見つけ、周りから文字を推定して画像を補います。論文では、大きく傷んだ資料の文字認識精度（文字をどれだけ正しく読めたかを示す値）が46.83%から84.05%になりました。人が確認して修正する条件では94.25%と報告しています。データを使うには申請が要ります。

- [ACL 論文・比較評価](<https://aclanthology.org/2025.acl-long.1402.pdf#page=1>)
- [研究コードと利用条件](<https://github.com/SCUT-DLVCLab/AutoHDR>)

### Vesuvius Challenge

2024年 · Vesuvius Challenge

火山の噴火で焼けた巻物を、実物を開かずに読む取り組みがあります。2024年の発表では、賞の条件を満たした提出に、全体で2,000文字を超える読み取りが含まれていました。

- [取り組みの入口](<https://scrollprize.org/>)
- [2023年の賞の結果発表](<https://scrollprize.org/grandprize>)

## データと物差し

### 使えるデータ

- **AutoHDR のデータとコード**　傷のある碑文（石などに刻まれた文）を補う研究で使ったコードが公開されています。データを使うには申請が必要です。
  - [コードとデータの利用条件](<https://github.com/SCUT-DLVCLab/AutoHDR>)

### どう測るか

- **欠損の幅と画像の品質**　画像を補うときは、隠した所の幅によって結果がどう変わるかを見ます。LaMa の論文では、マスク（画像を隠す範囲）が細い場合と広い場合を分けました。FID（画像の集まり同士で見た目の特徴がどれだけ違うかを示す値）を比べています。LPIPS（画像どうしの見た目の違いを、学習した特徴で測る値）も比べています。図鑑の試験には元絵があるので、消した所の画素誤差（元の画像と各点の値がどれだけ違うか）も測ります。
  - [論文・表4](<https://openaccess.thecvf.com/content/WACV2022/papers/Suvorov_Resolution-Robust_Large_Mask_Inpainting_With_Fourier_Convolutions_WACV_2022_paper.pdf#page=7>)
- **元と同じ場所**　図鑑の試験では、隠した場所だけを取り出します。元の画像と、計算で補った画像の同じ場所を比べます。

## まだ解けていない壁

- 元の写真が残っていないと、補った所が自然に見えても、元の模様と同じかは分かりません。

## この研究が効く道具と機能

- [タイムふろしき](<../../dougu/time-furoshiki/README.md>)／その物の、前の状態を知る　古い写真を調べる時、実際に写った場所と、後から補った場所を分けます。
