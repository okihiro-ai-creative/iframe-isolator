import os
import sys
import argparse
from pathlib import Path

def escape_html_for_js_template(html_content):
    """
    JavaScriptのテンプレートリテラル(``)内に安全に埋め込むためのエスケープ処理
    """
    # 1. バックスラッシュ (自身のエスケープ)
    safe_js_html = html_content.replace('\\', '\\\\')
    # 2. バッククォート (テンプレートリテラルの区切り文字)
    safe_js_html = safe_js_html.replace('`', '\\`')
    # 3. ドル記号 (JSの変数展開 ${} の防止)
    safe_js_html = safe_js_html.replace('$', '\\$')
    # 4. 閉じscriptタグ (HTMLパーサーによるスクリプト早期終了の防止)
    safe_js_html = safe_js_html.replace('</script>', '<\\/script>')
    
    return safe_js_html

def main():
    parser = argparse.ArgumentParser(description="HTMLをIsolation Protocol (Iframe) で包み込みます。")
    parser.add_argument("input", help="入力HTMLファイルのパス、またはHTML文字列")
    parser.add_argument("--output", "-o", help="出力ファイルパス")
    args = parser.parse_args()

    # 入力がファイルのパスか文字列か判定
    if os.path.isfile(args.input):
        with open(args.input, "r", encoding="utf-8") as f:
            html_content = f.read()
    else:
        html_content = args.input

    # テンプレートの読み込み
    script_dir = Path(__file__).parent
    template_path = script_dir.parent / "templates" / "loader_template.html"
    
    if not template_path.exists():
        print(f"[ERROR] テンプレートが見つかりません: {template_path}")
        sys.exit(1)
        
    template = template_path.read_text(encoding="utf-8")

    # エスケープと置換
    safe_html = escape_html_for_js_template(html_content)
    final_html = template.replace("{{CONTENT}}", safe_html)

    # 出力処理
    if args.output:
        output_path = Path(args.output)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(final_html, encoding="utf-8")
        print(f"[SUCCESS] 隔離済みHTMLを出力しました: {output_path}")
    else:
        # 出力先の指定がない場合は標準出力（または特定の一時ディレクトリ）
        print(final_html)

if __name__ == "__main__":
    main()
