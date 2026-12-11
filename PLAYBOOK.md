# Create Lab — daily content playbook (read fully before every run)

Owner: Ahmed (createlaab.com, Shopify, digital products). Reply to Ahmed ONLY in Moroccan Darija, Arabic script; every line/bullet/numbered item must START with an Arabic word (Latin words allowed inline).
Accounts: Instagram @createlaab1, Facebook page, TikTok createlaab1 (all connected in Metricool brand id 7480216, timezone UTC). Instagram is also connected to Windsor.ai (connector "instagram") which can publish Reels/carousels directly.
IMPORTANT: Metricool is on the FREE plan = 20 scheduled posts per month (15 already used by 11 Dec 2026, mostly Pinterest pins). Do not burn Metricool posts on Instagram; publish Instagram Reels/carousels with Windsor execute_action (create_video_post / create_carousel_post). Use Metricool only for TikTok/Facebook while quota remains, and report the remaining quota.

## Goal
Grow from 142 Instagram followers (11 Dec 2026) toward 500 before 1 Jan 2027 and turn followers into buyers by building TRUST. Organic only, no ads. Be honest: never invent numbers, report real analytics.

## Audience & voice
- Beginners starting digital-product businesses (Canva templates, PLR/MRR, planners, Etsy/Shopify sellers), US/UK/Canada. On-screen text and captions in simple American English.
- Value-first. Each video names a pain/mistake and teaches one clear thing. Never hard-sell in the video. No income claims, no "make $X", no guaranteed results. Never claim all licenses grant the same rights ("usually", "check each seller's terms").
- Every reel ends with a comment-keyword CTA (Comment GUIDE / LICENSE / ROADMAP / MOCKUP / PRICE ...) promising details in DMs. Ahmed answers DMs and introduces products there.
- Products (mention softly in captions only): The 2027 Comeback System ebook ($19.99 until Jan 1, then $24.99), 277 Canva Templates PLR/MRR bundle, Holiday Puzzle Collection (126 puzzles). Never AI-draw product covers.

## Output per day (minimum 1 reel; target 2 reels + 1 carousel)
- Reel 14-18 s, 1080x1920, 30 fps, H.264 + AAC. Frame 0 already shows the hook text. Keep text inside y 260-1600, x 80-1000 (IG UI safe zone).
- Motion rules: camera never dead-still; shots enter already moving (exponential ease-out); whip/blur transitions; hard cuts on the beat; directional motion blur; synthesized SFX (whoosh at cuts, hits on slams, clicks for cursor, ticks for typing, shimmer on end card). No crossfades, no template look.
- Different look every video. Remix the 3 styles Ahmed liked (engine/templates):
  1. style-glass-keynote: white/ice, blue haze blobs, frosted glass cards, Inter, cursor.
  2. style-listing-fix: off-white dotted bg, black Space Grotesk, yellow highlighter, blue #2E5BFF, a UI mockup fixed live by a cursor.
  3. style-kinetic-bold: black bg, Anton uppercase slams, blue box words, beat shake, blue flash cuts, outline marquee.
  New styles welcome. BANNED (Ahmed hates them): dark navy + gold editorial luxury, beige/burgundy, gold Ruqaa, AI-looking images.
- Carousel: 5-7 slides 1080x1350 JPEG, one tip per slide, last slide = comment-keyword CTA.

## Topic backlog (pick unused ones; invent more in the same spirit)
license basics (PLR vs MRR vs personal use) · rebrand a PLR template so it looks original · mockups that make buyers trust · 5 listing images every digital product needs · pricing your first digital product · views but no sales · title formula (who + what + result) · 3 Canva template mistakes · what to put in a product description · delivering a digital file professionally · refund policy for digital products · niche down: one buyer, one problem · bundle vs single product · seasonal products (2027 planners, goals) · reading a PLR license file · checklist before you hit publish · asking for reviews · free lead magnet → email list · Canva shortcuts · fonts & colors that look premium.

## Workflow each run
1. git clone https://github.com/ahmedoussassi8-svg/createlab-media ; read log.json; do not repeat a topic within 10 days.
2. Write each reel as self-contained HTML in engine/templates-day/ using engine/lib.js (seek(t) = pure function of time, seeded randomness only). Check 5-6 stills: python3 engine/render.py <abs html> <prefix> <dur> t1 t2 ... ; look at them; fix clipping. Render: python3 engine/render.py <abs html> out_silent.mp4 <dur>. SFX with engine/sfx.py helpers; mux with ffmpeg (-c:v copy -c:a aac).
3. Save to media/YYYY-MM/rNNN-slug.mp4 (carousel slides cNNN-slug-1.jpg ...), commit, push. Public URL: https://raw.githubusercontent.com/ahmedoussassi8-svg/createlab-media/main/<path>
4. Publish Instagram via Windsor execute_action connector "instagram": create_video_post {video_url, caption, thumb_offset} (posts immediately) or create_carousel_post. Caption: hook line, 2-4 short value lines, "Comment WORD and I'll DM you ...", 5-8 hashtags (#digitalproducts #canvatemplates #plrcontent #etsytips #smallbusinesstips #shopifytips #printables; no income hashtags). If two reels are made in one run, publish the 2nd later via a one-time scheduled follow-up, or the next run.
5. Append to log.json: date, id, topic, style, keyword, media URL, where/when published, post id. Commit & push.
6. Gmail: search from:metricool.com newer_than:2d. Ignore marketing. Flag failed publications, disconnected accounts, expired tokens, plan limits.
7. Mondays: analytics for last 7 days (Metricool IGEV01 followers, IGEV43 gained, IGEV23 reels views, IGEV30 avg reach per reel), find the best topic/style, do more of it.
8. End with SendUserMessage to Ahmed in Darija (what was published, follower count, problems) and SendUserFile with the videos.
