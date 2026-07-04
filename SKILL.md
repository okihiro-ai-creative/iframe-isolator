---
name: iframe-isolator
description: "Isolation Protocol: HTMLを安全なIframe内にカプセル化し、WordPressテーマなどの外部CSS干渉を100%遮断するスキル。"
---

# Iframe Isolator (Isolation Protocol)

## 概要

本スキルは、生成したHTMLや既存のLPコードを、全画面固定・最前面の `<iframe>` 内に隔離して展開させるローダーHTMLを生成するスキルです。これにより、親サイト（WordPressなど）のCSSやJavaScriptによる意図しないデザイン崩れを完全に防ぐことができます。

---

## 🛠️ コア機能

1.  **CSS干渉の100%遮断**: `<iframe>` 内にコンテンツを閉じ込めることで、外部スタイルの影響を完全に排除する。
2.  **全画面固定表示**: `fixed` ポジションと `zIndex: 2147483647` を使用し、常に最前面で表示。
3.  **WordPress管理バー対応**: 親ウィンドウに `admin-bar` クラスがある場合、自動的に表示位置をオフセットする。
4.  **二重スクロール防止**: 親ウィンドウのスクロールを無効化し、スムーズな操作感を実現。

---

## 📜 実行方法

Pythonスクリプトを実行してください。

### コマンド例（ファイルの入力を受けて隔離済みHTMLを出力する）

```powershell
python "scripts\isolate.py" "【入力HTMLのパス】" -o "【出力HTMLのパス】"
```

### コマンド例（直接HTML文字列を渡す）

```powershell
python "scripts\isolate.py" "<html>...</html>" -o "output.html"
```

---

## 📂 フォルダ構造

-   `START_HERE.md`: クイックスタートガイド
-   `SKILL.md`: スキル定義（本ファイル）
-   `scripts/isolate.py`: コアロジック（エスケープ・埋め込み処理）
-   `templates/loader_template.html`: 基盤となるローダーHTMLテンプレート

---

## ✅ 完了条件

- [ ] 生成されたHTMLに `document.createElement('iframe')` が含まれているか？
- [ ] コンテンツがテンプレートリテラル内で正しくエスケープされているか？
- [ ] 実行時に Exit code 0 が返されているか？
