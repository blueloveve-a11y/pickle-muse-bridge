#!/usr/bin/env python3
"""Build the talkhaebu.pages.dev index.html with simplified free-sample apply flow.

Input : site/index.html (current live, fetched 2026-12-23 08:50 KST)
Output: site/index.html (in place; original kept as index.live-orig.html)
"""
import shutil
from pathlib import Path

ROOT = Path(__file__).parent
SITE = ROOT / "site"
SRC = SITE / "index.html"
ORIG = ROOT / "index.live-orig.html"

if not ORIG.exists():
    shutil.copyfile(SRC, ORIG)

s = ORIG.read_text(encoding="utf-8")

# --- 1. JSON-LD FAQ: remove leftover "방 인원·연락처" wording -----------------
old_faq = "공유 화면에서 Gmail을 눌러 받는 사람에 blueloveve@gmail.com을 붙여넣고 전송하시면 됩니다. 제목·내용·방 인원·연락처는 아무것도 적지 않으셔도 됩니다."
new_faq = "공유 화면에서 Gmail을 눌러 받는 사람에 blueloveve@gmail.com을 붙여넣고 파일만 보내주시면 됩니다. 제목·본문은 아무것도 적지 않으셔도 됩니다."
assert s.count(old_faq) == 1, s.count(old_faq)
s = s.replace(old_faq, new_faq)

# --- 2. modal CSS -------------------------------------------------------------
MODAL_CSS = """
/* ==== 무료 맛보기 신청 모달 / 모바일 바텀시트 ==== */
.apply-modal{position:fixed;inset:0;z-index:100;display:flex;align-items:flex-end;justify-content:center}
.apply-modal[hidden]{display:none}
.apply-backdrop{position:absolute;inset:0;background:rgba(10,14,35,.64);-webkit-backdrop-filter:blur(3px);backdrop-filter:blur(3px)}
.apply-sheet{position:relative;z-index:1;width:min(560px,100%);max-height:92vh;max-height:92dvh;overflow-y:auto;-webkit-overflow-scrolling:touch;background:var(--surface);color:var(--ink);border:3px solid var(--navy);border-bottom:0;border-radius:28px 28px 0 0;padding:30px 20px calc(26px + env(safe-area-inset-bottom));box-shadow:0 -18px 50px rgba(10,14,35,.35);animation:applyUp .22s ease-out}
@media(min-width:640px){.apply-modal{align-items:center;padding:20px}.apply-sheet{border-bottom:3px solid var(--navy);border-radius:28px;padding:32px 28px}}
@keyframes applyUp{from{transform:translateY(26px);opacity:.55}to{transform:translateY(0);opacity:1}}
@media(prefers-reduced-motion:reduce){.apply-sheet{animation:none}}
.apply-x{position:absolute;top:10px;right:10px;width:46px;height:46px;border-radius:50%;border:2px solid var(--navy);background:var(--bg);color:var(--ink);font-family:inherit;font-size:28px;font-weight:900;line-height:1;cursor:pointer;display:grid;place-items:center}
.apply-x:active{transform:translateY(2px)}
.apply-kicker{margin:0 0 6px;font-weight:900;font-size:14px;letter-spacing:.04em;color:var(--coral)}
.apply-title{font-family:"Black Han Sans","Pretendard Variable",sans-serif;font-weight:400;font-size:clamp(27px,7.4vw,36px);line-height:1.22;letter-spacing:-.01em;margin:0 48px 18px 0}
.apply-copy{display:block;width:100%;box-sizing:border-box;border:0;border-radius:22px;background:var(--coral);color:#fff;padding:18px 14px;font-family:inherit;font-weight:900;font-size:22px;line-height:1.3;cursor:pointer;box-shadow:0 6px 0 var(--navy);text-align:center}
.apply-copy:active{transform:translateY(3px);box-shadow:0 3px 0 var(--navy)}
.apply-copy .apply-copy-label{display:block}
.apply-copy .apply-copy-mail{display:block;font-size:19px;font-weight:800;margin-top:4px;word-break:break-all}
.apply-copy-msg{min-height:26px;margin:12px 0 0;font-size:18px;font-weight:900;line-height:1.4;color:var(--teal);text-align:center}
.apply-steps{margin-top:14px;background:#fff7d6;color:#141a33;border:3px solid #141a33;border-radius:22px;padding:18px 18px 12px}
.apply-steps h3{margin:0 0 8px;font-size:20px;font-weight:900;font-family:inherit}
.apply-steps ol{margin:0;padding-left:24px;font-size:17px;line-height:1.7;font-weight:600}
.apply-steps li{padding:4px 0}
.apply-steps .k{display:inline-block;background:#fff;border:1px solid #c9c2a0;border-radius:6px;padding:1px 5px;font-weight:900}
.apply-emph{margin:16px 0 0;font-size:17px;line-height:1.6;font-weight:900;text-align:center}
.apply-pc{margin:14px 0 0;text-align:center;font-size:14px}
.apply-pc a{color:var(--muted);text-decoration:underline}
"""
assert s.count("</style>") == 1
s = s.replace("</style>", MODAL_CSS + "</style>")

# --- 3. replace tail (sticky → end) ------------------------------------------
i = s.index('<div class="sticky">')
TAIL = '''<div class="sticky"><div class="sticky-in">
  <div><b>무료 맛보기 먼저</b><small>재밌으면 그때 9,900원 · 24시간 내 발송</small></div>
  <a class="btn small" href="#apply" data-apply>신청하기 →</a>
</div></div>

<section style="max-width:640px;margin:0 auto;padding:48px 20px;font-family:sans-serif">
<h2 style="font-size:30px;font-weight:900">대화 파일, 이렇게 보내면 돼요 (1분)</h2>
<ol style="font-size:19px;line-height:2.1;padding-left:24px">
<li>카카오톡에서 <b>해부할 단톡방</b>을 여세요</li>
<li>오른쪽 위 <b>≡ 메뉴</b> → <b>⚙️ 설정</b>에서 <b>대화 내용 내보내기</b>를 누르세요</li>
<li><b>텍스트 메시지만 저장</b>을 누르세요 (사진 포함 아님!)</li>
<li>공유 화면에서 <b>Gmail</b> 누르기</li>
<li>받는 사람에 <b>복사한 주소를 붙여넣고</b> 파일만 보내기. 끝!</li>
</ol>
<p style="background:#fff7d6;padding:16px;border-radius:12px">어렵거나 막히면 파일 없이 메일만 보내주세요. 순서대로 알려드립니다.</p>
</section>

<section id="apply" style="max-width:640px;margin:0 auto;padding:64px 20px 110px;font-family:sans-serif">
<h2 style="font-size:32px;font-weight:900;line-height:1.25">내 단톡방 리포트 신청</h2>
<p style="font-size:19px;line-height:1.6">결제부터 하지 않습니다. 무료 맛보기 먼저 보내드리고, 재밌으면 그때 9,900원입니다. 아무것도 적지 않고 파일만 보내면 끝!</p>
<button type="button" class="btn" data-apply style="display:flex;width:100%;margin-top:24px;font-family:inherit;border:0;cursor:pointer">무료 맛보기 신청하기</button>
<p style="color:#666;font-size:15px;line-height:1.6;margin-top:16px">버튼을 누르면 이메일 주소 복사와 카톡 3단계 안내가 열립니다. 분석이 끝나면 원본 파일은 자동으로 바로 파기됩니다. 맛보기는 보내주신 메일로 답장해 드려요.</p>
</section>

<div id="applyModal" class="apply-modal" role="dialog" aria-modal="true" aria-labelledby="applyModalTitle" hidden>
  <div class="apply-backdrop" data-apply-close></div>
  <div class="apply-sheet" role="document">
    <button type="button" class="apply-x" aria-label="닫기" data-apply-close>×</button>
    <p class="apply-kicker">톡해부 무료 맛보기 신청</p>
    <h2 id="applyModalTitle" class="apply-title">아무것도 적지 마세요.<br>파일만 보내면 끝!</h2>
    <button id="copyEmailBtn" type="button" class="apply-copy">
      <span class="apply-copy-label">📋 이메일 주소 복사</span>
      <span class="apply-copy-mail">blueloveve@gmail.com</span>
    </button>
    <p id="copyEmailMsg" class="apply-copy-msg" aria-live="polite"></p>
    <div class="apply-steps">
      <h3>카톡에서 파일만 보내는 3단계</h3>
      <ol>
        <li>단톡방 오른쪽 위 <span class="k">≡</span> → <b>설정</b> → <b>대화 내용 내보내기</b> → <b>텍스트 메시지만 저장</b></li>
        <li><b>Gmail(또는 메일 앱)</b> 선택</li>
        <li>받는 사람에 <b>복사한 주소 붙여넣고 전송!</b></li>
      </ol>
    </div>
    <p class="apply-emph">제목·내용·인원·연락처 아무것도 안 적으셔도 돼요! 파일만 보내시면 보낸 메일로 무료 맛보기 리포트를 답장 드립니다.</p>
    <p class="apply-pc"><a href="mailto:blueloveve@gmail.com?subject=%ED%86%A1%ED%95%B4%EB%B6%80%20%EB%AC%B4%EB%A3%8C%20%EB%A7%9B%EB%B3%B4%EA%B8%B0%20%EC%8B%A0%EC%B2%AD">PC에 txt 파일이 있다면 메일로 바로 열기</a></p>
  </div>
</div>

<script>
(function(){
  var modal=document.getElementById('applyModal');
  var copyBtn=document.getElementById('copyEmailBtn');
  var copyLabel=copyBtn.querySelector('.apply-copy-label');
  var msg=document.getElementById('copyEmailMsg');
  var email='blueloveve@gmail.com';
  var lastFocus=null;
  function openModal(){
    if(!modal.hidden) return;
    lastFocus=document.activeElement;
    modal.hidden=false;
    document.documentElement.style.overflow='hidden';
    setTimeout(function(){ try{ copyBtn.focus(); }catch(e){} },30);
  }
  function closeModal(){
    if(modal.hidden) return;
    modal.hidden=true;
    document.documentElement.style.overflow='';
    if(lastFocus && lastFocus.focus){ try{ lastFocus.focus(); }catch(e){} }
  }
  document.addEventListener('click',function(e){
    var el=e.target;
    if(!el || !el.closest) return;
    var opener=el.closest('[data-apply]');
    if(opener){ e.preventDefault(); openModal(); return; }
    if(el.closest('[data-apply-close]')){ e.preventDefault(); closeModal(); return; }
    if(el===modal){ closeModal(); }
  });
  document.addEventListener('keydown',function(e){
    if((e.key==='Escape'||e.key==='Esc') && !modal.hidden){ closeModal(); }
  });
  if(location.hash==='#apply'){ openModal(); }
  window.addEventListener('hashchange',function(){ if(location.hash==='#apply') openModal(); });
  function done(){
    copyLabel.textContent='✅ 복사되었습니다!';
    msg.textContent='✅ 복사되었습니다! 이제 카톡에서 파일만 보내면 돼요.';
  }
  function fallback(){
    var ta=document.createElement('textarea');
    ta.value=email; ta.setAttribute('readonly','');
    ta.style.position='fixed'; ta.style.top='0'; ta.style.left='0'; ta.style.opacity='0';
    document.body.appendChild(ta); ta.focus(); ta.select();
    var ok=false;
    try{ ok=document.execCommand('copy'); }catch(err){ ok=false; }
    document.body.removeChild(ta);
    if(ok){ done(); }
    else{ msg.textContent='주소를 길게 눌러 복사해 주세요: '+email; }
  }
  copyBtn.addEventListener('click',function(){
    if(navigator.clipboard && navigator.clipboard.writeText){
      navigator.clipboard.writeText(email).then(done).catch(fallback);
    } else { fallback(); }
  });
})();
</script>
</body>
</html>
'''
s = s[:i] + TAIL

# --- 4. every #apply CTA opens the modal -------------------------------------
n = s.count('href="#apply"')
s = s.replace('href="#apply"', 'href="#apply" data-apply')
# the tail one was already marked; avoid double attribute
s = s.replace('href="#apply" data-apply data-apply', 'href="#apply" data-apply')
print("apply links marked:", n)

SRC.write_text(s, encoding="utf-8")
print("written", SRC, len(s.encode("utf-8")), "bytes")
