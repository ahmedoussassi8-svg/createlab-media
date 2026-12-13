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

## Quality bar (Ahmed, 11 Dec 2026) — mandatory
- Look must be LUXURY + PROFESSIONAL, never "simple". Use: glossy 3D glass cards with perspective tilt, a specular light sweep (shine) passing over cards and big words, soft reflections under objects, large soft glows, depth-of-field blur on background layers, smooth camera moves, layered depth (foreground/background parallax). The 3D glossy calendar look is the reference.
- NO film grain/noise overlay and NO small dot particles/confetti: Ahmed says they make the quality look weak.
- Items with status "held" in log.json must never be published.

## Sales push until 1 Jan 2027 (Ahmed's #1 priority: sales > followers)
- Goal: at least 3 sales of The 2027 Comeback System before 1 Jan 2027 (price $19.99, rises to $24.99 on Jan 1).
- Every day publish ONE "comeback" audience reel (people who want to keep their 2027 goals: one goal, minimum day, never miss twice, restart in 24h, 90-day plan, weekly review, January reset) + ONE seller reel (digital-product sellers). Mark comeback reels with "audience":"comeback" in log.json; they always go in the MORNING slot (12:00 UTC), seller reels in the evening slot.
- Comments are rare on this small account: comeback reel captions end with "The full system is in my bio ($19.99 until Jan 1)" and ask viewers to SAVE/SHARE the reel; a comment keyword on screen is optional. From 26 Dec add urgency: "$19.99 until Jan 1, then $24.99".
- Make a new comeback reel every morning run if fewer than 2 comeback reels are pending (regardless of the seller queue).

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

## Workflow each run (AUTO-PUBLISH MODE, active since 11 Dec 2026)
Instagram @createlaab1 is connected in Windsor.ai (connector "instagram", account id 17841477112799649). Windsor publishes immediately (no future scheduling), so the morning run makes content and publishes item 1, the evening run publishes the pending item.
1. Work in a clone of this repo (git clone https://github.com/ahmedoussassi8-svg/createlab-media). Read log.json: items with "status":"pending" are ready to publish (skip any whose "not_before" UTC time is still in the future; keep at least 5 hours between two reels); do not repeat a topic or keyword within 10 days.
2. MORNING run: make 2 new reels (+1 carousel when time allows). Write each reel as self-contained HTML in engine/templates/ (relative paths ../fonts/ and ../lib.js) using lib.js (seek(t) pure function of time, seeded randomness only). Check 5-6 stills: python3 engine/render.py <abs html> <prefix> <dur> t1 t2 ...; LOOK at them; fix clipping. Render: python3 engine/render.py <abs html> out_silent.mp4 <dur>; SFX via engine/sfx.py helpers; mux with ffmpeg (-c:v copy -c:a aac -shortest -movflags +faststart).
3. Save to media/YYYY-MM/rNNN-slug.mp4 (carousel slides media/YYYY-MM/cNNN-slug-N.jpg, 1080x1350 JPEG), add them to log.json with status "pending" and their full caption, commit and push (git -c push.negotiate=true push). Wait ~1 min, then confirm the raw URL answers 200: https://raw.githubusercontent.com/ahmedoussassi8-svg/createlab-media/main/<path>
4. Publish with Windsor execute_action (connector instagram, account 17841477112799649): reels with create_video_post {video_url, caption, thumb_offset (ms of a frame showing the hook), share_to_feed true}; carousels with create_carousel_post {image_urls, caption}. Morning run: publish the oldest pending reel (+ the carousel if any). Evening run: publish the next pending reel. Set status "published", published_at and media_id in log.json; commit and push.
5. Caption: hook line, 2-4 short value lines, "Comment WORD and I'll DM you ...", 5-8 hashtags (#digitalproducts #canvatemplates #plrcontent #etsytips #smallbusinesstips #shopifytips #printables; no income hashtags).
6. Gmail: search from:metricool.com newer_than:2d; ignore marketing; flag failed publications, disconnected accounts, expired tokens, plan limits.
7. Mondays (morning run): Metricool analytics brand 7480216, last 7 days (IGEV01 followers, IGEV43 gained, IGEV23 reels views, IGEV30 avg reach per reel, top reels); honest short report vs the 500 goal; do more of what worked.
8. Report to Ahmed with SendUserMessage in Darija (every line starts with an Arabic word): what was published (and links if available), the follower count, the comment keyword and a short DM reply script for people who comment it, and that he can add the same video to TikTok/Facebook from his phone with a trending audio. SendUserFile the new videos so he can repost them on TikTok and Facebook.
