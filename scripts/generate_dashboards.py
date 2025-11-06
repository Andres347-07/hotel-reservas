from pathlib import Path
imgs = sorted(Path('outputs').glob('dashboard_dia_*.png'))
for i,img in enumerate(imgs, start=1):
    html = f"""<html><head><meta charset="utf-8"><title>Dashboard Día {i}</title></head><body>
    <h1>Dashboard Día {i}</h1>
    <img src="{img.as_posix()}" style="max-width:100%"/>
    </body></html>"""
    out = Path('outputs')/f'dashboard_dia_{i}.html'
    out.write_text(html, encoding='utf8')
    print('wrote', out)
