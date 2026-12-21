#!/usr/bin/env python3
"""index.html 재생성: 상품 목록(#list)은 그대로 두고 헤더·스타일·푸터만 새 공통 디자인으로 교체.

사용: python3 tools/build_index.py   (리포지토리 루트에서 실행)
"""
import io
import re
import sys

SRC = "index.html"

src = io.open(SRC, encoding="utf-8").read()

# 1) 상품 목록 블록 보존 (<div id="list"> ... </div> 직전의 empty 블록 앞까지)
i = src.index('<div id="list">')
j = src.index('<div class="empty" id="empty">')
products = src[i:j].rstrip()
products = products.rstrip()
if not products.endswith("</div>"):
    sys.exit("list block boundary not found")

# 2) 헤드 메타(og·title 등) 보존: <title> 부터 <link rel="stylesheet"...> 전까지 그대로 사용
head_start = src.index("<title>")
style_start = src.index("<style>")
head_meta = src[head_start:style_start].rstrip()

CSS = r"""
<style>
*,*::before,*::after{box-sizing:border-box}
:root{
  --ink:#17181c; --ink-2:#5b5f68; --ink-3:#6f737c;
  --bg:#f5f5f7; --card:#fff; --line:#e7e8ec; --line-2:#f1f1f4;
  --brand:#ff5a1f; --brand-ink:#c8440b; --brand-soft:#fff2ec; --cta:#d2450f;
  --r:16px; --navh:52px; --max:640px;
  --shadow:0 1px 2px rgba(17,18,22,.04),0 8px 20px rgba(17,18,22,.045);
}
html{-webkit-text-size-adjust:100%;scroll-behavior:smooth}
body{
  margin:0; background:var(--bg); color:var(--ink); word-break:keep-all; overflow-wrap:anywhere;
  -webkit-tap-highlight-color:transparent;
  font-family:"Pretendard Variable",Pretendard,-apple-system,BlinkMacSystemFont,"Apple SD Gothic Neo","Malgun Gothic","Noto Sans KR",system-ui,sans-serif;
  font-size:15px; line-height:1.5; letter-spacing:-.01em;
  -webkit-font-smoothing:antialiased;
  padding-bottom:env(safe-area-inset-bottom);
}
a{color:inherit;text-decoration:none}
:focus-visible{outline:2px solid var(--brand);outline-offset:2px;border-radius:6px}
.wrap{max-width:var(--max);margin:0 auto;padding:0 16px}

/* ── 공통 상단 바 ── */
.sitebar{position:sticky;top:0;z-index:40;background:rgba(255,255,255,.9);backdrop-filter:saturate(1.7) blur(14px);-webkit-backdrop-filter:saturate(1.7) blur(14px);border-bottom:1px solid var(--line)}
.sitebar-in{display:flex;align-items:center;gap:8px;height:var(--navh)}
.mark{display:flex;align-items:center;gap:7px;flex:0 0 auto}
.mark-i{width:24px;height:24px;border-radius:8px;background:var(--brand);color:#fff;display:grid;place-items:center;font-size:12px;font-weight:900;letter-spacing:0}
.mark-t{font-size:13.5px;font-weight:800;letter-spacing:-.02em;white-space:nowrap}
.mark-t b{color:var(--brand-ink);font-weight:900}
.nav{display:flex;align-items:center;gap:2px;margin-left:auto;overflow-x:auto;scrollbar-width:none;-webkit-overflow-scrolling:touch}
.nav::-webkit-scrollbar{display:none}
.nav a{flex:0 0 auto;display:flex;align-items:center;gap:5px;height:34px;padding:0 9px;border-radius:9px;font-size:12.5px;font-weight:700;color:var(--ink-2);white-space:nowrap;letter-spacing:-.02em;transition:background .15s,color .15s}
.nav a:hover{background:var(--line-2);color:var(--ink)}
.nav a[aria-current]{background:var(--ink);color:#fff}
.nav .ic{font-size:13px;line-height:1}
.nav .x{display:none}
@media (min-width:600px){.nav .x{display:inline}}
@media (max-width:430px){.mark-t{display:none}}

/* ── 히어로 ── */
.hero{background:linear-gradient(170deg,#fff 0%,#fff7f3 55%,#ffe9df 100%);border-bottom:1px solid var(--line);padding:26px 0 22px}
.eyebrow{display:inline-flex;align-items:center;gap:7px;margin:0;font-size:11.5px;font-weight:800;color:var(--brand-ink);background:#fff;border:1px solid #ffd9c7;border-radius:999px;padding:5px 11px;letter-spacing:-.01em}
.eyebrow .dot{width:6px;height:6px;border-radius:50%;background:var(--brand)}
h1{margin:13px 0 8px;font-size:26px;line-height:1.24;font-weight:900;letter-spacing:-.04em}
.lead{margin:0;color:var(--ink-2);font-size:13.5px;line-height:1.6}
.stats{display:flex;align-items:center;gap:6px;margin-top:16px;flex-wrap:wrap}
.stats .st{display:inline-flex;align-items:baseline;gap:4px;background:#fff;border:1px solid var(--line);border-radius:999px;padding:6px 11px;font-size:11.5px;font-weight:600;color:var(--ink-2)}
.stats .st b{font-size:12.5px;font-weight:900;color:var(--ink);letter-spacing:-.02em}
.stats .yt{margin-left:auto;font-size:12px;font-weight:800;color:var(--brand-ink);border-bottom:1px solid currentColor;padding-bottom:1px}

/* ── 고지 ── */
.notice{display:flex;gap:8px;margin:14px 0 0;background:var(--card);border:1px solid var(--line);border-radius:12px;padding:11px 13px;font-size:11.5px;line-height:1.55;color:var(--ink-2)}
.notice b{color:var(--ink);font-weight:800}
.notice .ic{flex:0 0 auto;line-height:1.4}

/* ── 크로스링크 ── */
.xlink{display:flex;align-items:center;gap:10px;margin:16px 0 0;background:var(--brand-soft);border:1px solid #ffdccd;border-radius:12px;padding:11px 13px}
.xlink .k{flex:0 0 auto;font-size:10.5px;font-weight:900;color:var(--brand-ink);background:#fff;border-radius:6px;padding:3px 6px;letter-spacing:0}
.xlink .t{flex:1;min-width:0;font-size:12.5px;font-weight:700;color:var(--ink-2);line-height:1.4}
.xlink .t b{color:var(--brand-ink);font-weight:800}
.xlink .ar{flex:0 0 auto;color:var(--brand-ink);font-weight:900}
.xlink-end{margin:18px 0 2px}

/* ── 검색 ── */
.search{position:sticky;top:var(--navh);z-index:30;background:rgba(245,245,247,.94);backdrop-filter:blur(12px);-webkit-backdrop-filter:blur(12px);border-bottom:1px solid var(--line);padding:10px 0 8px}
.search-box{display:flex;align-items:center;gap:8px;background:var(--card);border:1px solid var(--line);border-radius:12px;padding:0 12px;height:44px;box-shadow:0 1px 2px rgba(0,0,0,.03)}
.search-box svg{flex:0 0 auto;color:var(--ink-3)}
#q{flex:1;border:0;outline:0;background:transparent;font:inherit;font-size:15px;color:var(--ink);min-width:0}
#q::placeholder{color:var(--ink-3)}
#clear{border:0;background:var(--line-2);color:var(--ink-2);width:22px;height:22px;border-radius:50%;font-size:11px;line-height:1;display:none;cursor:pointer;padding:0}
#clear.show{display:block}
#q::-webkit-search-cancel-button,#q::-webkit-search-decoration{-webkit-appearance:none;appearance:none;display:none}
.chips{display:flex;gap:6px;overflow-x:auto;padding:8px 0 1px;scrollbar-width:none;-webkit-overflow-scrolling:touch;-webkit-mask-image:linear-gradient(to right,#000 calc(100% - 22px),transparent);mask-image:linear-gradient(to right,#000 calc(100% - 22px),transparent)}
.chips::-webkit-scrollbar{display:none}
.chip{flex:0 0 auto;border:1px solid var(--line);background:var(--card);color:var(--ink-2);font:inherit;font-size:12.5px;font-weight:700;padding:7px 12px;border-radius:999px;cursor:pointer;transition:.15s;letter-spacing:-.01em}
.chip:hover{border-color:#d9dbe1}
.chip.is-on{background:var(--ink);border-color:var(--ink);color:#fff}

/* ── 목록 ── */
main.wrap{padding:16px 16px 8px}
.meta-line{display:flex;align-items:center;gap:6px;margin:0 2px 12px;font-size:11.5px;color:var(--ink-3)}
#count{font-weight:700;color:var(--ink-2);margin:0}
.card{background:var(--card);border:1px solid var(--line);border-radius:var(--r);padding:16px;margin-bottom:12px;box-shadow:var(--shadow);scroll-margin-top:calc(var(--navh) + 112px)}
@keyframes flash{0%{box-shadow:0 0 0 3px rgba(255,90,31,.35)}100%{box-shadow:var(--shadow)}}
.card.flash{animation:flash 1.6s ease-out}
.card-head{display:flex;align-items:flex-start;gap:10px}
.ep-badge{flex:0 0 auto;background:var(--brand-soft);color:var(--brand-ink);font-weight:900;font-size:12px;letter-spacing:.02em;padding:5px 9px 4px;border-radius:9px;text-align:center;line-height:1.2}
.ep-badge time{display:block;font-size:9.5px;font-weight:600;letter-spacing:0;color:#a98b7b;margin-top:2px}
.head-text{flex:1;min-width:0}
.head-text h2{margin:0;font-size:16px;font-weight:800;letter-spacing:-.025em;line-height:1.35}
.sub{margin:3px 0 0;font-size:12px;color:var(--ink-3);line-height:1.45}
.total{flex:0 0 auto;text-align:right;font-size:10.5px;color:var(--ink-3);line-height:1.35;padding-top:1px}
.total b{font-size:13.5px;color:var(--ink);font-weight:900;letter-spacing:-.02em}
.video{display:flex;align-items:center;gap:9px;margin:12px 0 2px;background:var(--line-2);border-radius:10px;padding:9px 11px;font-size:12px;color:var(--ink-2)}
.video .play{flex:0 0 auto;width:20px;height:20px;border-radius:50%;background:var(--brand);color:#fff;font-size:8px;display:grid;place-items:center;padding-left:2px}
.v-title{flex:1;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.v-cta{flex:0 0 auto;color:var(--brand-ink);font-weight:800;font-size:11.5px}
.products{list-style:none;margin:6px 0 0;padding:0}
.product{display:flex;align-items:center;gap:10px;padding:12px 0;border-top:1px solid var(--line-2)}
.product:first-child{border-top:0}
.p-main{display:flex;align-items:center;gap:10px;flex:1;min-width:0;color:inherit}
.p-main:active{opacity:.82}
.thumb{flex:0 0 auto;width:72px;height:72px;border-radius:10px;background:var(--line-2);object-fit:cover;border:1px solid var(--line-2)}
.p-body{flex:1;min-width:0}
.p-name{margin:0 0 5px;font-size:13px;line-height:1.4;font-weight:600;color:var(--ink);display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.p-meta{margin:0;display:flex;align-items:baseline;gap:7px;flex-wrap:wrap}
.price{font-size:15.5px;font-weight:900;letter-spacing:-.02em}
.price span{font-size:11.5px;font-weight:700}
.reviews{font-size:11px;color:var(--ink-3)}
.buy{flex:0 0 auto;display:inline-flex;align-items:center;justify-content:center;background:var(--cta);color:#fff;font-size:12px;font-weight:800;height:40px;padding:0 12px;border-radius:10px;white-space:nowrap;letter-spacing:-.02em;box-shadow:0 1px 2px rgba(210,69,15,.28)}
.buy:active{transform:translateY(1px);filter:brightness(.95)}
.card:active{transform:scale(.998)}

/* ── 빈 결과 · 푸터 ── */
.empty{display:none;text-align:center;color:var(--ink-3);font-size:13px;padding:44px 10px}
.empty.show{display:block}
.empty b{display:block;color:var(--ink);font-size:15px;margin-bottom:6px}
footer{border-top:1px solid var(--line);margin-top:12px;padding:24px 0 40px;font-size:11.5px;line-height:1.7;color:var(--ink-3)}
footer .f-top{display:flex;align-items:baseline;gap:8px;flex-wrap:wrap;margin-bottom:12px}
footer .f-brand{font-size:13px;font-weight:900;color:var(--ink);letter-spacing:-.02em}
footer .f-sub{font-size:11px;color:var(--ink-3)}
footer .f-nav{display:flex;flex-wrap:wrap;gap:6px;margin:0 0 14px}
footer .f-nav a{display:inline-flex;align-items:center;gap:4px;background:var(--card);border:1px solid var(--line);border-radius:999px;padding:6px 10px;font-size:11.5px;font-weight:700;color:var(--ink-2)}
footer .f-nav a:hover{border-color:#d9dbe1;color:var(--ink)}
footer p{margin:0 0 8px}
footer b{color:var(--ink-2);font-weight:800}
footer .f-meta{margin-top:14px;font-size:11px;color:#a3a7b0}
@media (max-width:359px){.thumb{width:62px;height:62px}}

/* ── 데스크톱 ── */
@media (min-width:840px){
  :root{--max:1000px}
  .hero{padding:44px 0 36px}
  .eyebrow{font-size:12px;padding:6px 13px}
  h1{font-size:34px;letter-spacing:-.045em}
  .lead{font-size:15px;max-width:660px}
  .stats{margin-top:20px}
  .stats .st{padding:7px 12px;font-size:12px}
  .stats .st b{font-size:13px}
  .notice{font-size:12px}
  main.wrap{padding-top:22px}
  #list{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px;align-items:start}
  .card{margin-bottom:0;padding:18px}
  .thumb{width:76px;height:76px}
  .search{padding:12px 0 10px}
  footer .f-brand{font-size:14px}
}
@media (max-width:389px){.product{flex-wrap:wrap}.buy{order:3;flex:1 0 100%;margin-top:9px}}
@media (prefers-color-scheme:dark){
  :root{--ink:#f1f2f4;--ink-2:#b7bac2;--ink-3:#969ba5;--bg:#0e0f12;--card:#18191d;--line:#282a30;--line-2:#202227;--brand:#ff6a35;--brand-ink:#ff9d76;--brand-soft:#3a1d12;--cta:#d2450f;--shadow:none}
  .sitebar{background:rgba(14,15,18,.9)}
  .nav a:hover{background:#22242a}
  .nav a[aria-current]{background:#f1f2f4;color:#0e0f12}
  .hero{background:linear-gradient(170deg,#18191d 0%,#221711 60%,#2b1a12 100%)}
  .eyebrow{background:#1c1d22;border-color:#43281a}
  .stats .st{background:#18191d}
  .notice{background:#18191d}
  .xlink{background:#241811;border-color:#3d2617}
  .xlink .k{background:#2e1e15;color:#ff9d76}
  .xlink .t{color:#c9c3bd}
  .search{background:rgba(14,15,18,.94)}
  .search-box,.chip{background:#18191d}
  .chip.is-on{background:#f1f2f4;border-color:#f1f2f4;color:#0e0f12}
  .ep-badge{color:#ff9d76}
  .ep-badge time{color:#8a7166}
  #clear{background:#2a2c33;color:#c9cbd2}
  .video{background:#202227}
  .product{border-top-color:#202227}
  .thumb{background:#202227;border-color:#202227}
  .card{box-shadow:none}
  footer .f-nav a{background:#18191d}
  footer .f-meta{color:#767a84}
}

/* ── 허브 경로 카드 ── */
.paths{display:grid;gap:10px;margin:16px 0 0}
@media (min-width:720px){.paths{grid-template-columns:1fr 1fr;gap:14px}}
a.path{display:block;background:var(--card);border:1px solid var(--line);border-radius:var(--r);padding:16px;box-shadow:var(--shadow);transition:border-color .15s,transform .15s}
a.path:hover{border-color:#ffcfb8;transform:translateY(-1px)}
.path .p-k{display:inline-flex;align-items:center;gap:5px;font-size:10.5px;font-weight:900;color:var(--brand-ink);background:var(--brand-soft);border-radius:6px;padding:3px 7px;letter-spacing:0}
.path h2{margin:9px 0 4px;font-size:16.5px;font-weight:900;letter-spacing:-.03em;color:var(--ink)}
.path p{margin:0;font-size:12.5px;color:var(--ink-2);line-height:1.55}
.path ul{margin:9px 0 0;padding:0;list-style:none;display:flex;flex-wrap:wrap;gap:5px}
.path li{font-size:11px;font-weight:700;color:var(--ink-2);background:var(--line-2);border-radius:999px;padding:4px 8px}
.path .p-go{display:inline-flex;align-items:center;gap:4px;margin-top:11px;font-size:12px;font-weight:800;color:var(--brand-ink)}
.sect-t{display:flex;align-items:baseline;gap:8px;margin:24px 2px 8px}
.sect-t h2{margin:0;font-size:15px;font-weight:900;letter-spacing:-.03em;color:var(--ink)}
.sect-t span{font-size:11.5px;color:var(--ink-3);font-weight:600}
@media (prefers-color-scheme:dark){
  a.path:hover{border-color:#5a3925}
  .path li{background:#202227;color:#b7bac2}
}

/* ── 최신 번호별 픽 ── */
.latest{margin:18px 0 0}
.latest-head{display:flex;align-items:center;gap:8px;margin:0 2px 10px}
.latest-head h2{margin:0;font-size:17px;font-weight:900;letter-spacing:-.03em;color:var(--ink)}
.latest-now{display:inline-block;margin-left:4px;padding:3px 8px;border-radius:999px;background:var(--brand);color:#fff;font-size:10.5px;font-weight:900;letter-spacing:-.01em;font-style:normal;vertical-align:3px;line-height:1.1}
.pick-card{position:relative;background:var(--card);border:2px solid #ffc4aa;border-radius:20px;padding:18px;box-shadow:0 10px 26px rgba(255,90,31,.10);overflow:hidden}
.pick-card::before{content:"";position:absolute;left:0;right:0;top:0;height:5px;background:linear-gradient(90deg,var(--brand),#ffb38a)}
.pick-head{display:flex;align-items:flex-start;gap:14px}
.pick-no{flex:0 0 auto;display:flex;flex-direction:column;align-items:center;justify-content:center;min-width:70px;padding:9px 10px 7px;border-radius:16px;background:var(--brand);color:#fff;line-height:1}
.pick-no-k{font-size:9.5px;font-weight:800;letter-spacing:.12em;opacity:.9}
.pick-no b{font-size:34px;font-weight:900;letter-spacing:-.05em;margin-top:2px}
.pick-info{flex:1;min-width:0}
.pick-kicker{margin:0 0 4px;font-size:11px;font-weight:800;color:var(--brand-ink);letter-spacing:-.01em}
.pick-info h3{margin:0;font-size:19px;font-weight:900;letter-spacing:-.035em;line-height:1.3;color:var(--ink)}
.pick-sub{margin:5px 0 0;font-size:12px;color:var(--ink-2);line-height:1.5}
.pick-deal{display:flex;align-items:baseline;justify-content:space-between;gap:8px;flex-wrap:wrap;margin-top:14px}
.pick-price{display:flex;align-items:baseline;gap:7px;flex-wrap:wrap}
.pick-off{display:inline-flex;align-items:center;border-radius:7px;background:var(--brand-soft);color:var(--brand-ink);font-size:11.5px;font-weight:900;padding:3px 7px}
.pick-price b{font-size:27px;font-weight:900;letter-spacing:-.04em;color:var(--ink);line-height:1.1}
.pick-price b span{font-size:14px;font-weight:800;margin-left:1px}
.pick-price s{font-size:12px;color:var(--ink-3);font-weight:600}
.pick-live{margin:0;font-size:11px;color:var(--ink-3);font-weight:600}
.pick-points{list-style:none;display:flex;flex-wrap:wrap;gap:5px;margin:12px 0 0;padding:0}
.pick-points li{font-size:11.5px;font-weight:700;color:var(--ink-2);background:var(--line-2);border-radius:999px;padding:5px 9px}
.pick-cta{display:flex;align-items:center;justify-content:center;gap:6px;margin-top:14px;height:52px;border-radius:14px;background:var(--cta);color:#fff;font-size:16px;font-weight:900;letter-spacing:-.02em;box-shadow:0 4px 12px rgba(210,69,15,.3)}
.pick-cta:active{transform:translateY(1px);filter:brightness(.96)}
.pick-notice{margin:9px 2px 0;font-size:11px;line-height:1.5;color:var(--ink-3);text-align:center}

/* ── 이전 상품 아카이브(접이식) ── */
.archive{margin:22px 0 0;border-top:1px solid var(--line);padding-top:16px}
.archive>summary{display:flex;align-items:baseline;gap:8px;flex-wrap:wrap;list-style:none;cursor:pointer;user-select:none;padding:2px 16px 4px}
.archive>summary::-webkit-details-marker{display:none}
.archive>summary::before{content:"▸";font-size:12px;color:var(--brand);transition:transform .15s;display:inline-block}
.archive[open]>summary::before{transform:rotate(90deg)}
.archive[open]>summary{margin-bottom:6px}
.archive-t{font-size:15px;font-weight:900;letter-spacing:-.03em;color:var(--ink)}
.archive-s{font-size:11.5px;color:var(--ink-3);font-weight:600}
.archive-body{padding:16px 16px 8px}
@media (min-width:840px){
  .latest{margin-top:26px}
  .latest-head h2{font-size:20px}
  .pick-card{padding:24px}
  .pick-head{gap:18px}
  .pick-no{min-width:88px;padding:12px 12px 10px}
  .pick-no b{font-size:44px}
  .pick-kicker{font-size:12px}
  .pick-info h3{font-size:23px}
  .pick-sub{font-size:13px}
  .pick-price b{font-size:33px}
  .pick-cta{height:56px;font-size:17px}
  .archive-body{padding:22px 16px 8px}
}
@media (prefers-color-scheme:dark){
  .pick-card{border-color:#6b3a22;box-shadow:none}
  .pick-points li{background:#202227;color:#b7bac2}
  .archive{border-top-color:#282a30}
}
</style>
"""

HTML = """<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="color-scheme" content="light dark">
__HEAD_META__
__CSS__
</head>
<body>

<header class="sitebar">
  <div class="wrap sitebar-in">
    <a class="mark" href="./" aria-label="생활 꿀템 Pick 홈">
      <span class="mark-i" aria-hidden="true">P</span>
      <span class="mark-t">생활 꿀템 <b>Pick</b></span>
    </a>
    <nav class="nav" aria-label="채널 바로가기">
      <a href="./" aria-current="page"><span class="ic" aria-hidden="true">🛍️</span>꿀템 모음</a>
      <a href="calc/"><span class="ic" aria-hidden="true">🧮</span>계산기<span class="x">&nbsp;12선</span></a>
      <a href="en/"><span class="ic" aria-hidden="true">🌐</span>English<span class="x">&nbsp;5종</span></a>
      <a href="https://tmttt.tistory.com" target="_blank" rel="noopener"><span class="ic" aria-hidden="true">📝</span>블로그</a>
      <a href="https://www.youtube.com/@lifechange_pick" target="_blank" rel="noopener"><span class="ic" aria-hidden="true">📺</span>유튜브</a>
    </nav>
  </div>
</header>

<header class="hero">
  <div class="wrap">
    <p class="eyebrow"><span class="dot" aria-hidden="true"></span>쇼핑 쇼츠 · 계산기 · 영문 웹툴</p>
    <h1>영상에 나온 아이템도,<br>돈 계산도 한 곳에서</h1>
    <p class="lead">오늘의 최신 픽 <b>01번 욕실장 걸이 선반</b>부터, 그동안 소개한 생활 아이템 53개와 직접 만든 무료 계산기 17종을 한 페이지에 모았습니다. 필요한 것만 골라 쓰세요. 로그인 없이, 입력값은 서버로 보내지 않습니다.</p>
    <div class="stats">
      <span class="st"><b>01</b>번 최신 픽</span>
      <span class="st"><b>27</b>편 쇼핑 쇼츠</span>
      <span class="st"><b>53</b>개 상품</span>
      <span class="st"><b>12</b>종 국문 계산기</span>
      <span class="st"><b>5</b>종 영문 계산기</span>
      <a class="yt" href="https://www.youtube.com/@lifechange_pick" target="_blank" rel="noopener">유튜브 채널 ↗</a>
    </div>
  </div>
</header>

<div class="wrap">
  <section class="latest" aria-labelledby="latest-title">
    <div class="latest-head">
      <h2 id="latest-title">🔥 번호별 바로가기 픽 <em class="latest-now">최신</em></h2>
    </div>

    <article class="pick-card" id="pick01">
      <div class="pick-head">
        <div class="pick-no" role="img" aria-label="01번 픽">
          <span class="pick-no-k">PICK</span>
          <b>01</b>
        </div>
        <div class="pick-info">
          <p class="pick-kicker">오늘의 최신 픽 · 욕실 수납</p>
          <h3>달팽이리빙 욕실장 걸이 선반</h3>
          <p class="pick-sub">304 스테인리스 스틸 걸이형 수납 바스켓 · 슬림 390×140×335~385mm</p>
        </div>
      </div>
      <div class="pick-deal">
        <div class="pick-price">
          <span class="pick-off">쿠폰 15%</span>
          <b>16,910<span>원</span></b>
          <s>19,900원</s>
        </div>
        <p class="pick-live">12/21 기준 쿠폰가</p>
      </div>
      <ul class="pick-points">
        <li>리뷰 123개</li>
        <li>로켓배송 · 무료배송 · 무료반품</li>
        <li>내일(12/22) 새벽 도착</li>
      </ul>
      <a class="pick-cta" data-coupang="01" href="https://link.coupang.com/a/jEi5PxIEPA" target="_blank" rel="noopener sponsored" aria-label="달팽이리빙 욕실장 걸이 선반 쿠팡에서 바로가기">쿠팡에서 바로가기 <span aria-hidden="true">→</span></a>
      <p class="pick-notice">이 페이지의 쿠팡 파트너스 링크를 통해 구매 시 일정액의 수수료를 제공받습니다.</p>
    </article>
  </section>
</div>

<details class="archive" id="archive">
  <summary class="wrap"><span class="archive-t">📦 이전 상품 아카이브</span><span class="archive-s">EP.01 ~ EP.27 · 53개 상품 · 눌러서 펼치기</span></summary>

<div class="search">
  <div class="wrap">
    <div class="search-box">
      <svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"></circle><path d="M20 20l-3.6-3.6"></path></svg>
      <input id="q" type="search" inputmode="search" autocomplete="off" placeholder="상품명·테마·화수 검색 (예: 가습기)" aria-label="상품 검색">
      <button id="clear" type="button" aria-label="검색어 지우기">✕</button>
    </div>
    <div class="chips" role="group" aria-label="테마 필터"><button class="chip is-on" type="button" data-tag="전체">전체</button><button class="chip" type="button" data-tag="암막커튼">암막커튼</button><button class="chip" type="button" data-tag="헤어드라이어">헤어드라이어</button><button class="chip" type="button" data-tag="이동식 선반">이동식 선반</button><button class="chip" type="button" data-tag="스팀다리미">스팀다리미</button><button class="chip" type="button" data-tag="계란찜기">계란찜기</button><button class="chip" type="button" data-tag="구강세정기">구강세정기</button><button class="chip" type="button" data-tag="선물·디퓨저">선물·디퓨저</button><button class="chip" type="button" data-tag="침실·난방">침실·난방</button><button class="chip" type="button" data-tag="자취·조명">자취·조명</button><button class="chip" type="button" data-tag="제습·결로">제습·결로</button><button class="chip" type="button" data-tag="거실·카펫">거실·카펫</button><button class="chip" type="button" data-tag="손님맞이">손님맞이</button><button class="chip" type="button" data-tag="주방·기름때">주방·기름때</button><button class="chip" type="button" data-tag="데스크·선정리">데스크·선정리</button><button class="chip" type="button" data-tag="창문·문틈">창문·문틈</button><button class="chip" type="button" data-tag="옷장·수납">옷장·수납</button><button class="chip" type="button" data-tag="현관·신발장">현관·신발장</button><button class="chip" type="button" data-tag="냉장고">냉장고</button><button class="chip" type="button" data-tag="싱크대">싱크대</button><button class="chip" type="button" data-tag="욕실">욕실</button><button class="chip" type="button" data-tag="빨래">빨래</button><button class="chip" type="button" data-tag="먼지·털">먼지·털</button><button class="chip" type="button" data-tag="온열">온열</button><button class="chip" type="button" data-tag="가습기">가습기</button><button class="chip" type="button" data-tag="보풀제거기">보풀제거기</button><button class="chip" type="button" data-tag="전기그릴">전기그릴</button></div>
  </div>
</div>

<main class="wrap archive-body">
  <p class="meta-line"><span id="count">전체 27편 · 53개 상품</span><span class="asof">· 가격은 각 영상 게시일 기준</span></p>
__PRODUCTS__
  <div class="empty" id="empty"><b>찾는 상품이 없어요</b>다른 단어로 검색하거나 ‘전체’를 눌러보세요.</div>
  <a class="xlink xlink-end" href="en/">
    <span class="k">EN</span>
    <span class="t">US 2026 계산기 5종 — overtime · hourly · sales tax · loan · compound <b>보기</b></span>
    <span class="ar" aria-hidden="true">→</span>
  </a>
  <a class="xlink xlink-end" href="calc/">
    <span class="k">계산기</span>
    <span class="t">연말정산·퇴직금·4대보험·대출이자, 2026 계산기 12선 <b>보기</b></span>
    <span class="ar" aria-hidden="true">→</span>
  </a>
</main>
</details>

<div class="wrap">
  <section class="paths" aria-label="계산기 모음">
    <a class="path" href="calc/">
      <span class="p-k">🧮 계산기 12선</span>
      <h2>2026 국문 계산기</h2>
      <p>연말정산 환급액부터 퇴직금·4대보험·대출이자까지. 2026년 요율과 고시 기준으로 계산하고, 모바일에서 바로 씁니다.</p>
      <ul><li>연말정산</li><li>퇴직금</li><li>4대보험</li><li>대출이자</li><li>부가세</li></ul>
      <span class="p-go">계산기 열기 <span aria-hidden="true">→</span></span>
    </a>
    <a class="path" href="en/">
      <span class="p-k">🌐 English · US 2026</span>
      <h2>영문 계산기 5종</h2>
      <p>미국 세법·노동법 기준 영문 웹툴. 초과근무 절세액, 시급에서 연봉, 영수증 판매세 역산, 대출 상환, 복리.</p>
      <ul><li>Overtime tax</li><li>Hourly → salary</li><li>Reverse sales tax</li><li>Loan payment</li><li>Compound interest</li></ul>
      <span class="p-go">Open the tools <span aria-hidden="true">→</span></span>
    </a>
  </section>
</div>

<footer>
  <div class="wrap">
    <div class="f-top">
      <span class="f-brand">생활 꿀템 Pick</span>
      <span class="f-sub">이거사면인생바뀜 쇼핑 쇼츠 · 계산기 12선 · 영문 계산기 5종</span>
    </div>
    <nav class="f-nav" aria-label="사이트 바로가기">
      <a href="./"><span aria-hidden="true">🛍️</span>꿀템 모음</a>
      <a href="calc/"><span aria-hidden="true">🧮</span>계산기 12선</a>
      <a href="en/"><span aria-hidden="true">🌐</span>영문 계산기 5종</a>
      <a href="https://tmttt.tistory.com" target="_blank" rel="noopener"><span aria-hidden="true">📝</span>인싸정보통</a>
      <a href="https://www.youtube.com/@lifechange_pick" target="_blank" rel="noopener"><span aria-hidden="true">📺</span>@lifechange_pick</a>
      <a href="https://www.threads.com/@piem92" target="_blank" rel="noopener"><span aria-hidden="true">🧵</span>스레드 @piem92</a>
    </nav>
    <p><b>상품 안내</b> — 이 페이지는 최신 번호별 픽(01번)과 채널 영상 EP.01~EP.27에 소개한 상품을 다시 찾아보기 쉽게 모은 안내 페이지입니다.</p>
    <p><b>계산기 안내</b> — 계산기는 모두 브라우저에서만 동작하며 입력값을 서버로 보내지 않습니다. 결과는 참고용 추정치입니다.</p>
    <p><b>쿠팡 파트너스 고지</b> — 이 페이지의 링크는 쿠팡 파트너스 활동의 일환으로, 이에 따른 일정액의 수수료를 제공받습니다.</p>
    <p><b>면책</b> — 상품 정보·가격·재고·상품평 수는 쿠팡 판매 페이지 기준이며 시점에 따라 달라질 수 있습니다. 구매 결정과 책임은 구매자에게 있습니다.</p>
    <p class="f-meta">최종 업데이트 2026-12-21 · © 2026 생활 꿀템 Pick</p>
  </div>
</footer>

<script>
(function(){
  var q=document.getElementById('q'), clearBtn=document.getElementById('clear'),
      count=document.getElementById('count'), empty=document.getElementById('empty'),
      archive=document.getElementById('archive'),
      cards=[].slice.call(document.querySelectorAll('.card')),
      chips=[].slice.call(document.querySelectorAll('.chip')),
      tag='전체';

  // ── 채널별 쿠팡 링크 자동 분기 (?ch=yt|ig|th · 기본값 lifechangeyt) ──
  var COUPANG={
    '01':{
      yt:'https://link.coupang.com/a/jEi5PxIEPA', // lifechangeyt
      ig:'https://link.coupang.com/a/jEi9IuRfLo', // piem92ig
      th:'https://link.coupang.com/a/jEi77UpbzM'  // piem92th
    }
  };
  var CH={yt:'yt',youtube:'yt',lifechangeyt:'yt',ig:'ig',instagram:'ig',piem92ig:'ig',th:'th',threads:'th',piem92th:'th'};
  var ch='yt';
  try{
    var m=(location.search||'').match(/[?&]ch=([^&#]*)/i);
    var raw=m?decodeURIComponent(m[1]).toLowerCase():'';
    if(CH[raw]) ch=CH[raw];
  }catch(e){}
  [].slice.call(document.querySelectorAll('[data-coupang]')).forEach(function(a){
    var set=COUPANG[a.getAttribute('data-coupang')];
    if(set) a.href=set[ch]||set.yt;
  });

  function openArchive(){ if(archive && !archive.open) archive.open=true; }

  function norm(s){return (s||'').toLowerCase().replace(/\\s+/g,' ').trim();}

  function apply(){
    var term=norm(q.value), shown=0;
    cards.forEach(function(c){
      var okTag=(tag==='전체'||c.dataset.tag===tag);
      var okText=!term||norm(c.dataset.search).indexOf(term)>-1;
      var on=okTag&&okText;
      c.style.display=on?'':'none';
      if(on) shown++;
    });
    var base=(tag==='전체'?'전체':tag);
    count.textContent = term ? ('“'+q.value.trim()+'” 검색 결과 '+shown+'편') : (base+' '+shown+'편');
    empty.classList.toggle('show', shown===0);
    clearBtn.classList.toggle('show', !!q.value);
  }

  q.addEventListener('input', function(){
    openArchive();
    if(q.value.trim() && tag!=='전체'){
      tag='전체';
      chips.forEach(function(c){c.classList.toggle('is-on', c.dataset.tag==='전체');});
    }
    apply();
  });
  clearBtn.addEventListener('click', function(){q.value='';q.focus();apply();});
  chips.forEach(function(ch){
    ch.addEventListener('click', function(){
      openArchive();
      tag=ch.dataset.tag;
      chips.forEach(function(c){c.classList.toggle('is-on', c===ch);});
      ch.scrollIntoView({block:'nearest',inline:'nearest'});
      apply();
    });
  });
  // 화수 바로가기: #ep06 → 해당 편 카드로 이동
  var h=location.hash.match(/^#ep(\\d+)$/);
  if(h){
    var el=document.getElementById('ep'+h[1]);
    if(el){
      openArchive();
      el.scrollIntoView({block:'start'});
      el.classList.add('flash');
      setTimeout(function(){el.classList.remove('flash');},1800);
    }
  }
})();
</script>
</body>
</html>
"""

doc = HTML.replace("__HEAD_META__", head_meta).replace("__CSS__", CSS.rstrip()).replace("__PRODUCTS__", products)
io.open(SRC, "w", encoding="utf-8").write(doc)
print("wrote %s (%d bytes)" % (SRC, len(doc.encode("utf-8"))))
print("articles:", len(re.findall(r'<article class="card"', doc)), "products:", len(re.findall(r'class="product"', doc)))
