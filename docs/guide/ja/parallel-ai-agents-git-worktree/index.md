Source: https://no-sleep-pika.online/guide/ja/parallel-ai-agents-git-worktree/
Language: ja

MAC GUIDE · 2026-11-24

# AIエージェント2つが同じファイルを編集？まず作業フォルダを分けよう

Git worktreeでAIごとに作業フォルダを用意。作業の切り分けから変更の確認、統合までをやさしく説明します。

## 同じフォルダで編集がぶつかる理由

画面の修正とテスト作成を別々のAIに頼んでも、同じフォルダなら同じファイルを編集します。ブランチ名を2つ作るだけでは、ファイルは2組になりません。その場でブランチを切り替えると、もう一方が使うファイルも変わります。

Git worktreeは同じリポジトリに別の作業フォルダを追加する機能です。履歴を共有しつつ、フォルダごとにブランチとファイルを持てます。ただし、後で変更を統合する際の競合までは防ぎません。

- 1 フォルダを分ける

- 2 作業を割り当てる

- 3 変更を確認する

- 4 順番に統合する

## 確認済みのコミットから始める

既存のGitプロジェクトで次のコマンドを実行します。この例には少なくとも1つのコミットが必要で、HEADがその出発点です。出力が空なら変更や未追跡ファイルは報告されていません。無視されたファイルは存在する場合があります。

一覧が出たら内容を確認し、意図した変更だけをコミットするか、既存のコミットを出発点にします。秘密情報や無関係な作業をまとめて追加しないでください。新しいフォルダは未コミットの編集ではなくHEADから始まります。

```
git status --short
```

## 作業フォルダを2つ作る

元のプロジェクトで次の2つのコマンドを実行すると、隣に作業フォルダとai-ui、ai-testsブランチが作られます。未使用の名前とパスを使い、既存のものを強制的に上書きしないでください。

インストール済みの依存関係、無視された.env、ローカル設定は自動では揃いません。プロジェクトの手順で準備し、必要な秘密情報だけを渡します。サーバーを同時に起動するならポートも分けます。worktreeはセキュリティ用の隔離環境ではなく、権限があれば他のフォルダにアクセスできます。

```
git worktree add -b ai-ui ../project-ai-ui HEAD
git worktree add -b ai-tests ../project-ai-tests HEAD
```

## フォルダと担当範囲を指定する

一方をproject-ai-ui、もう一方をproject-ai-testsで起動し、絶対パスと狭い担当範囲を伝えます。例えば「画面コンポーネントのみ修正」と「既存動作のテストのみ追加、アプリコードは変更しない」です。

依存関係一覧やロックファイルなど共有しやすいファイルは担当を決めます。同じファイルの編集が必要なら順番に進めましょう。変更したファイル、実施した確認、残作業を報告してもらいます。

## 確認して1つずつ統合する

各フォルダで次の3つを実行します。statusは変更と未追跡ファイル、diffはステージ前の追跡済みファイルの変更、diff --cachedはステージ済みの変更を表示します。未追跡ファイルはdiffに出ないため、個別に開いて確認します。

必要なチェックを行い、意図した変更を各ブランチにコミットします。元のプロジェクトに戻り、統合先のブランチで1つずつ確認して取り込みます。自動的には統合されません。競合を解決し、統合後の動作を確認してから次を取り込みます。

```
git status --short
git diff
git diff --cached
```

## pikaができること

pikaはセッション設定と安全保護の条件に応じて、ローカルAIの作業中にMacを起こしておく手助けをします。担当分けやマージ、競合解決は行いません。pika 1.3のQR接続はMacの状態と許可された電源操作を表示し、AIの出力や正確な進捗率は表示しません。完了はAIの結果とプロジェクトのチェックで判断してください。

[pikaをダウンロード](https://github.com/Ezcho/no-sleep-pika/releases/download/v1.3.0/pika-1.3.0.pkg) · [インストール案内](https://no-sleep-pika.online/install/)

資料と対象範囲

no-sleep-pikaの開発者がGit公式資料に基づいて書いた一般的な手順です。特定のAIの機能や権限を前提にしていません。プロジェクトの貢献規則と秘密情報の扱いにも従ってください。

- [Git · git-worktree](https://git-scm.com/docs/git-worktree)

- [Git · git-status](https://git-scm.com/docs/git-status)

- [Git · git-diff](https://git-scm.com/docs/git-diff)

[「さっき伝えたのに」AIはなぜ前の条件を見落とす？ →](https://no-sleep-pika.online/guide/ja/why-ai-forgets-long-chats/)

[AIは「完了」と言ったのに、なぜ動かない？ →](https://no-sleep-pika.online/guide/ja/ai-says-done-but-not-working/)

pika開発者による、自社アプリを含む比較です。

[Macをスリープさせない方法：クラムシェル・caffeinate・pika →](https://no-sleep-pika.online/guide/ja/keep-mac-awake/)[Markdown](https://no-sleep-pika.online/guide/ja/parallel-ai-agents-git-worktree/index.md)
