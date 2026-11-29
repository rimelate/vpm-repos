# rimerime VPM

rimerimeのVRChat向けツールを、VCC（VPM）からまとめて追加するためのリポジトリです。

**[VCCに追加](https://rimelate.github.io/vpm-repos/)**

ALCOMを使う場合・手動で登録する場合は、次のURLを貼り付けてください。

```text
https://rimelate.github.io/vpm-repos/index.json
```

## 仕組み

各ツールのリポジトリは、Releaseを公開すると自分の `vpm` ブランチに `index.json` を作ります。
このリポジトリは `sources.json` に書いたツールの `index.json` をまとめ、GitHub Pagesに公開します。

- 1時間ごとに自動で更新します。すぐ反映したい場合は、Actionsの `Deploy VPM listing` を手動で実行してください。
- ツール側のリポジトリに `LISTING_TOKEN` を設定すると、Release公開時にすぐ更新します。

## ツールを追加する

1. `sources.json` にパッケージIDとリスティングのURLを追加します。
2. `site/index.html` のツール一覧に紹介を追加します。
3. mainにプッシュすると公開されます。
