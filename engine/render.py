import sys, subprocess, asyncio
from playwright.async_api import async_playwright
html, out, dur = sys.argv[1], sys.argv[2], float(sys.argv[3])
stills = [float(x) for x in sys.argv[4:]]
FPS=30
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--font-render-hinting=none","--disable-gpu-vsync"])
        pg = await b.new_page(viewport={"width":1080,"height":1920}, device_scale_factor=1)
        await pg.goto("file://"+html); await pg.evaluate("window.__ready"); await pg.evaluate("document.fonts.ready")
        await pg.wait_for_timeout(300)
        if stills:
            for t in stills:
                await pg.evaluate(f"seek({t})"); await pg.screenshot(path=f"{out}_{t:05.2f}.jpg", type="jpeg", quality=90)
            await b.close(); return
        ff = subprocess.Popen(["ffmpeg","-v","error","-y","-f","image2pipe","-framerate",str(FPS),"-c:v","mjpeg","-i","-","-c:v","libx264","-preset","veryfast","-crf","17","-pix_fmt","yuv420p",out], stdin=subprocess.PIPE)
        n=int(dur*FPS)
        for i in range(n):
            await pg.evaluate(f"seek({i/FPS})")
            ff.stdin.write(await pg.screenshot(type="jpeg", quality=93))
        ff.stdin.close(); ff.wait(); await b.close()
asyncio.run(main())
