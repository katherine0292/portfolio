# PDF 作品集（AI 交互 / 智能硬件交互方向）

- 成品：`Katherine-Lin-Portfolio.pdf`（25 页，1600×1000）
- 源文件：`index.html` + `style.css`，图片在 `img/`（来自 CircleU、Wildling、MusicTag、Transfer-Coach 各仓库）
- 字体与网页版一致：Noto Sans SC（中文）+ Carlito（拉丁）

## 重新生成

```bash
mkdir -p fonts && curl -sS "https://fonts.googleapis.com/css2?family=Noto+Sans+SC:wght@400;500;700" -A "Mozilla/5.0" \
  | grep -oE "font-weight: [0-9]+|https://[^)]*\.ttf" | paste - - | while read _ w u; do curl -sSL -o "fonts/NotoSansSC-$w.ttf" "$u"; done
node build.js            # 输出 Katherine-Lin-Portfolio.pdf
node build.js /tmp/prev  # 同时导出每页 PNG 预览
```
