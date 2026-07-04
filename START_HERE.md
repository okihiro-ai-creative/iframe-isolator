# クイックスタートガイド: iframe-isolator

本スキルは、生成したHTMLや既存のLPコードを、全画面固定・最前面の `<iframe>` 内に隔離して展開させるローダーHTMLを生成します。
これにより、親サイト（WordPressのテーマやプラグインなど）のCSSやJavaScriptによるデザイン崩れ（外部CSSの干渉）を100%遮断することができます。

---

## 🚀 使用方法

Pythonスクリプトを実行して、対象のHTMLファイルを隔離用HTMLに変換します。

```powershell
# 入力HTMLファイルを指定して、新しく隔離済みHTMLファイルを出力する
python "scripts\isolate.py" "【入力するHTMLファイルのパス】" -o "【出力するHTMLファイルのパス】"

# 例:
# python "scripts\isolate.py" "index.html" -o "isolated_index.html"
```

この結果出力される `isolated_index.html`（例）は、WordPressの固定ページなどに直接HTMLコードブロックやカスタムHTMLとして配置して使用することができます。

---

## 📁 ディレクトリ構成
- `SKILL.md`: スキル定義ドキュメント
- `scripts/isolate.py`: 隔離処理を行う Python コアスクリプト
- `templates/loader_template.html`: 基盤となるローダーHTMLテンプレート

---

このツールのカスタマイズや、似たツールの新規開発を相談したい場合は、README.md末尾のリンクを確認してください。
