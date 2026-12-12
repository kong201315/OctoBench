"""Basic runtime checks only; not independent physics validation."""
import json, hashlib, shutil, os
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'runs'/'smoke'
OUT.mkdir(parents=True,exist_ok=True)
results=[]
with sync_playwright() as p:
    executable=os.environ.get("OCTOBENCH_CHROMIUM") or (shutil.which("chromium") if not Path(p.chromium.executable_path).exists() else None)
    browser=p.chromium.launch(headless=True, **({"executable_path":executable} if executable else {}))
    for src in sorted((ROOT/'submissions').glob('*/octopus_on_wheels.html')):
        for label,w,h in [('desktop',1440,900),('mobile',390,844)]:
            errors=[]; requests=[]; console=[]
            ctx=browser.new_context(viewport={'width':w,'height':h},service_workers='block',accept_downloads=False)
            def block(route):
                requests.append(route.request.url)
                route.abort()
            ctx.route('**/*',block)
            page=ctx.new_page()
            page.on('pageerror',lambda e: errors.append(str(e)))
            page.on('console',lambda m: console.append(m.text) if m.type=='error' else None)
            row={'model':src.parent.name,'viewport':label,'sha256':hashlib.sha256(src.read_bytes()).hexdigest()}
            try:
                page.set_content(src.read_text(encoding='utf-8-sig'),wait_until='load',timeout=15000)
                page.wait_for_timeout(500)
                row.update(page.evaluate("""() => ({svg:document.querySelectorAll('svg').length,svgNodes:document.querySelectorAll('svg *').length,forbiddenDom:[...document.querySelectorAll('canvas,foreignObject,svg image,svg feImage,video,iframe,object,embed')].map(n=>n.tagName),nonSvgBodyElements:[...document.body.querySelectorAll('*')].filter(n=>n.namespaceURI!=='http://www.w3.org/2000/svg'&&!['SCRIPT','STYLE','NOSCRIPT'].includes(n.tagName)).map(n=>n.tagName)})"""))
                page.screenshot(path=str(OUT/f'{src.parent.name}-{label}.png'),timeout=15000)
            except Exception as e:errors.append(str(e))
            finally:
                row.update(page_errors=errors,console_errors=console,blocked_requests=requests)
                row['basic_pass']=bool(row.get('svg')) and not any([row.get('forbiddenDom'),row.get('nonSvgBodyElements'),errors,console,requests])
                results.append(row)
                print(src.parent.name,label,'PASS' if row['basic_pass'] else 'REVIEW',flush=True)
                ctx.close()
    browser.close()
(OUT/'report.json').write_text(json.dumps(results,ensure_ascii=False,indent=2)+'\n')
raise SystemExit(0 if all(x['basic_pass'] for x in results) else 1)
