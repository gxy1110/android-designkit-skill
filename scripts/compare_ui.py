#!/usr/bin/env python3
"""Build a self-contained DesignKit screenshot comparison. Uses only the standard library."""
import argparse
import base64
import html
import struct
from pathlib import Path
from string import Template


def png(path):
    data = path.read_bytes()
    if (not data.startswith(b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            or not data.endswith(b"\x00\x00\x00\x00IEND\xaeB\x60\x82")):
        raise ValueError(f"Expected a complete PNG screenshot: {path}")
    width, height = struct.unpack_from(">II", data, 16)
    if not width or not height:
        raise ValueError(f"Invalid PNG dimensions: {path}")
    return (width, height), base64.b64encode(data).decode("ascii")


VIEW = Template("""<!doctype html>
<html lang="zh-CN">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>DesignKit · 界面对照</title>
<style>
* {box-sizing:border-box}
body {margin:0;color:#232634;background:#f5f5f8;font:15px/1.5 system-ui,"Microsoft YaHei",sans-serif}
main {margin:0 auto;padding:20px;max-width:1120px;text-align:center}
header,nav,footer {display:flex;align-items:center;gap:8px;flex-wrap:wrap;justify-content:center}
header {justify-content:space-between;color:#686a7a}
h1 {font-size:19px;color:#22232e;margin:0}
nav {margin:18px 0}
button {font:inherit;padding:8px 16px;background:white;border-radius:24px;border:1px solid #dedde5;cursor:pointer;color:inherit}
button[aria-pressed=true] {color:white;background:#55469c;border-color:transparent}
#view {--split:50%;--ratio:calc($width / $height);position:relative;isolation:isolate;overflow:hidden;touch-action:pan-y;
  width:min(100%,max(240px,(100vh - 234px) * var(--ratio)));aspect-ratio:var(--ratio);margin:auto;
  box-shadow:0 5px 28px #23283420;cursor:ew-resize}
#view.crop {--ratio:calc($width / $bottom);width:100%}
img {position:absolute;bottom:0;left:0;width:100%;pointer-events:none;user-select:none}
#before {clip-path:inset(0 calc(100% - var(--split)) 0 0)}
#view::after {content:"";position:absolute;left:var(--split);inset-block:0;border-left:2px solid #fff;box-shadow:0 0 3px #181b23}
#view.diff {cursor:default}
.diff #before {clip-path:none;mix-blend-mode:difference}
.diff::after {display:none}
footer {margin:16px 0 4px}
footer span {overflow-wrap:anywhere;max-width:30%}
input {width:min(300px,35%);accent-color:#55469c}
small {color:#63677c}
</style>
<main>
<header><h1>DesignKit · 界面对照</h1><span>$width × $height px</span></header>
<nav>
<button id="crop" aria-pressed="$pressed">放大底部 · $bottom px</button>
<button id="diff" aria-pressed="false">显示差异</button>
</nav>
<div id="view" class="$crop">
<img alt="$right" src="data:image/png;base64,$after">
<img id="before" alt="$left" src="data:image/png;base64,$before">
</div>
<footer><span>$left</span>
<input type="range" id="split" min="0" max="100" value="50" aria-label="左图显示比例">
<span>$right</span></footer>
<small id="help" aria-live="polite"></small>
</main>
<script>
const view = document.getElementById('view');
const split = document.getElementById('split');
const help = document.getElementById('help');
function render() {
  view.style.setProperty('--split', split.value + '%');
  split.disabled = view.classList.contains('diff');
  help.textContent = split.disabled
    ? '两图重合的部分呈黑色。亮色表示存在差异。'
    : '拖动图片上的分界线，或用滑杆和方向键对照。';
}
for (const button of document.querySelectorAll('button')) {
  button.onclick = () => {
    button.setAttribute('aria-pressed', view.classList.toggle(button.id));
    render();
  };
}
function slide(event) {
  if (split.disabled || !event.isPrimary) return;
  const box = view.getBoundingClientRect();
  split.value = (event.clientX - box.left) / box.width * 100;
  render();
}
view.onpointerdown = event => {
  if (event.button !== 0) return;
  view.setPointerCapture(event.pointerId);
  slide(event);
};
view.onpointermove = event => {
  if (view.hasPointerCapture(event.pointerId)) slide(event);
};
split.oninput = render;
render();
</script>
</html>
""")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("before", type=Path)
    parser.add_argument("after", type=Path)
    parser.add_argument("-o", "--output", type=Path, required=True, help="New local .html file")
    parser.add_argument("--bottom", type=int, help="Start zoomed to the bottom N pixels")
    parser.add_argument("--left", default="修改前", help="Left screenshot label")
    parser.add_argument("--right", default="修改后", help="Right screenshot label")
    args = parser.parse_args()
    if args.output.suffix.lower() != ".html":
        parser.error("Output must end in .html")
    try:
        (width, height), before = png(args.before)
        size, after = png(args.after)
        if size != (width, height):
            parser.error(f"Use the same resolution: {(width, height)} vs {size}")
        if args.bottom is not None and not 1 <= args.bottom <= height:
            parser.error(f"--bottom must be in 1..{height}")
        view = VIEW.substitute(
            width=width, height=height, before=before, after=after,
            left=html.escape(args.left), right=html.escape(args.right),
            bottom=args.bottom or max(1, height // 5),
            crop="crop" if args.bottom else "", pressed="true" if args.bottom else "false",
        )
        with args.output.open("x", encoding="utf-8") as out:
            out.write(view)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(args.output.resolve())


if __name__ == "__main__":
    main()
