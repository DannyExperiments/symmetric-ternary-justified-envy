"""Build the animated and self-contained interactive guides."""
import html
import json
import textwrap
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

directory = Path(__file__).resolve().parent
data = json.loads((directory / "steps.json").read_text())
frames = []
for title, nodes, explain in data["steps"]:
    img = Image.new("RGB", (920,500), "#efece5")
    draw = ImageDraw.Draw(img)
    ink = "#173b39"
    warm = "#a23b23"
    draw.text((460,63), title, font=ImageFont.load_default(34), fill=ink, anchor="mm")
    draw.line((64,111,856,111), fill="#88988b", width=2)
    centers = (178,460,742)
    for x, content in zip(centers,nodes):
        draw.rounded_rectangle((x-118,181,x+118,294), radius=12, fill="white", outline=ink, width=2)
        lines = content.split("|")
        y_start = 238 - 13 * (len(lines)-1)
        for i,line in enumerate(lines):
            draw.text((x,y_start + 26*i),line, font=ImageFont.load_default(21), anchor="mm", fill=warm if i else ink)
    for x in (310,592):
        draw.line((x,238,x+18,238),fill=warm,width=3)
        draw.polygon([(x+20,238),(x+12,231),(x+12,245)],fill=warm)
    draw.line((64,350,856,350), fill="#88988b", width=2)
    lines = textwrap.wrap(explain,70)
    for i,line in enumerate(lines):
        draw.text((460,394+28*i),line,font=ImageFont.load_default(22),anchor="mm",fill=ink)
    frames.append(img)
frames[0].save(directory / "guide.gif", save_all=True, append_images=frames[1:], duration=3100, loop=0)

title = html.escape(data["title"])
buttons = "\n".join(f'<button type="button" aria-pressed="{str(i==0).lower()}">{html.escape(button)}</button>'
                    for i,button in enumerate(data["tabs"]))
first_title, first_nodes, first_detail = data["steps"][0]
first_nodes_html = "<b aria-hidden='true'>→</b>".join(
    "<span>"+html.escape(node).replace("|","<br>")+"</span>" for node in first_nodes)
page = """<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>PAGE_TITLE</title>
<style>
*{box-sizing:border-box}body{background:#efece5;color:#173b39;margin:0;font:18px system-ui,sans-serif}main{max-width:870px;margin:auto;padding:2rem 1.4rem}h1{font:700 clamp(2.2rem,7vw,4.4rem)/1.01 Georgia,serif;margin:0 0 1.1rem}nav{display:flex;flex-wrap:wrap;gap:.5rem}button{font:inherit;color:inherit;background:#fff;border:1px solid #173b39;padding:.45rem .65rem;border-radius:5px}button[aria-pressed=true]{background:#173b39;color:#fff}button:focus-visible{outline:3px solid #a23b23;outline-offset:3px}article{padding:.8rem 0 1rem;border-block:1px solid #88988b;margin:1rem 0}a{color:#173b39}.diagram{display:flex;align-items:center;gap:.55rem;flex-wrap:wrap}.diagram span{display:block;background:#fff;border:1px solid #88988b;border-radius:7px;padding:.6rem .7rem;white-space:pre-line}.diagram b{color:#a23b23}
</style>
<main>
<h1>PAGE_TITLE</h1>
<nav aria-label="Proof steps">NAV_BUTTONS</nav>
<article aria-live="polite">
<h2>FIRST_TITLE</h2><div class="diagram">FIRST_DIAGRAM</div><p>FIRST_DETAIL</p>
</article>
<p><a href="../proof/PROOF.md">Read the complete proof</a> · <a href="guide.gif">Animated guide</a></p>
</main>
<script>
const diagrams = DIAGRAM_DATA;
const buttons = Array.from(document.querySelectorAll("nav button"));
const article = document.querySelector("article");
function render(index) {
  const [title,nodes,explanation] = diagrams[index];
  const heading = document.createElement("h2");
  heading.textContent = title;
  const box = document.createElement("div");
  box.className = "diagram";
  nodes.forEach((node, position) => {
    if (position > 0) {
      const arrow = document.createElement("b");
      arrow.textContent = "→";
      arrow.setAttribute("aria-hidden", "true");
      box.append(arrow);
    }
    const card = document.createElement("span");
    card.textContent = node.split("|").join("\\n");
    box.append(card);
  });
  const detail = document.createElement("p");
  detail.textContent = explanation;
  article.replaceChildren(heading,box,detail);
  buttons.forEach((button,position) => button.setAttribute("aria-pressed",String(position === index)));
}
buttons.forEach((button,index) => button.addEventListener("click",() => render(index)));
</script>
</html>
"""
for key,val in {"PAGE_TITLE":title,"NAV_BUTTONS":buttons,"FIRST_TITLE":html.escape(first_title),
                "FIRST_DIAGRAM":first_nodes_html,"FIRST_DETAIL":html.escape(first_detail),
                "DIAGRAM_DATA":json.dumps(data["steps"],ensure_ascii=False).replace("<","\\u003c")}.items():
    page=page.replace(key,val)
(directory/"explore.html").write_text(page)
