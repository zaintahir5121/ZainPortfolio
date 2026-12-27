/* VISITOR TRACKING
   Google Analytics counts visits on the live site only. It keeps no advertising data,
   and sets no cookies for visitors in Europe, because the site has no consent banner. */
const GA_ID = 'G-86FZKEXGET';

/* Optional second counter:
   Create a free account at goatcounter.com, then put your code between the quotes.
   Example: if your dashboard is zain.goatcounter.com, write 'zain'. */
const GOATCOUNTER_CODE = '';

{
  const live = /(^|\.)zainabbastahir\.com$/.test(location.hostname);
  if (GOATCOUNTER_CODE && live) {
    const s = document.createElement('script');
    s.async = true;
    s.src = 'https://gc.zgo.at/count.js';
    s.dataset.goatcounter = `https://${GOATCOUNTER_CODE}.goatcounter.com/count`;
    document.head.append(s);
  }
  if (GA_ID && live) {
    window.dataLayer = window.dataLayer || [];
    window.gtag = function () { window.dataLayer.push(arguments); };
    const ads = { ad_storage: 'denied', ad_user_data: 'denied', ad_personalization: 'denied' };
    gtag('consent', 'default', { ...ads, analytics_storage: 'granted' });
    gtag('consent', 'default', { ...ads, analytics_storage: 'denied', region: 'AT BE BG HR CY CZ DK EE FI FR DE GR HU IE IT LV LT LU MT NL PL PT RO SK SI ES SE IS LI NO GB CH'.split(' ') });
    gtag('js', new Date());
    gtag('config', GA_ID);
    const g = document.createElement('script');
    g.async = true;
    g.src = 'https://www.googletagmanager.com/gtag/js?id=' + GA_ID;
    document.head.append(g);
  }
  let source = '';
  const track = name => {
    if (window.gtag) {
      gtag('event', name.replace(/[^a-z0-9]+/gi, '_').slice(0, 40));
      if (/^message-(sent|whatsapp)/.test(name)) gtag('event', 'generate_lead', { method: name.startsWith('message-sent') ? 'form' : 'whatsapp' });
    }
    if (window.goatcounter && window.goatcounter.count) window.goatcounter.count({ path: name, title: name, event: true });
    (window.trackedEvents = window.trackedEvents || []).push(name);
    note(name);
  };

  /* Visit record for Zain: pages, buttons, source and place. No name, no IP address, nothing that is typed.
     It is sent to /api/visit on this same site. Open /insights once and your own visits are not counted. */
  let mine = false, sid = '';
  const queue = [];
  try {
    mine = !!localStorage.getItem('zain-own-visit');
    sid = sessionStorage.getItem('sid') || '';
    if (!sid) { sid = crypto.randomUUID(); sessionStorage.setItem('sid', sid); }
  } catch (e) { sid = ''; }
  const send = () => {
    if (!live || mine || !sid || !queue.length) return;
    const body = JSON.stringify({ sid, source, page: location.pathname, phone: innerWidth <= 700, looking: document.documentElement.dataset.for, seconds: Math.round(performance.now() / 1000), events: queue.splice(0, 30) });
    if (!navigator.sendBeacon('/api/visit', body)) fetch('/api/visit', { method: 'POST', body, keepalive: true }).catch(() => {});
  };
  function note(name) {
    queue.push(name);
    if (/^(cv-|book-call|whatsapp|message-|survey-finished|for-hire|employer-)/.test(name)) send();
  }
  setTimeout(() => { queue.push('page'); send(); }, 5000); /* people who leave within five seconds are not counted */
  document.addEventListener('visibilitychange', () => { if (document.hidden && performance.now() > 5000) send(); });

  /* Employers and clients: the choice changes the page, the contact form and the WhatsApp text. */
  const root = document.documentElement;
  const setFor = (v, byUser) => {
    root.dataset.for = v;
    document.querySelectorAll('.switch button').forEach(b => b.setAttribute('aria-pressed', b.dataset.for === v));
    if (location.pathname === '/') {
      const r = document.querySelector(`#contact-form input[value=${v === 'hire' ? 'hiring' : 'project'}]`);
      if (r) r.checked = true;
      document.querySelectorAll('a[href*="wa.me/"]:not(#s-wa)').forEach(a => { a.href = a.href.replace(/(I%20need%20help%20with|I%20would%20like%20to%20talk%20about%20a%20role)/, v === 'hire' ? 'I%20would%20like%20to%20talk%20about%20a%20role' : 'I%20need%20help%20with'); });
    }
    if (byUser) { try { localStorage.setItem('for', v); } catch (e) { /* private mode */ } track('for-' + v); }
  };
  setFor(root.dataset.for || 'work');
  document.querySelectorAll('.switch button').forEach(b => b.addEventListener('click', () => setFor(b.dataset.for, true)));

  /* Remember where the visitor first came from, so it arrives with their message. */
  try {
    source = sessionStorage.getItem('source') || '';
    if (!source) {
      const q = new URLSearchParams(location.search);
      source = q.get('utm_source') || q.get('ref') || (document.referrer ? new URL(document.referrer).hostname : 'direct');
      sessionStorage.setItem('source', source);
    }
  } catch (e) { source = source || 'unknown'; }

  document.addEventListener('click', e => {
    const a = e.target.closest('[data-ev]');
    if (a) track(a.dataset.ev);
    const p = e.target.closest('[data-prefill]');
    if (p) {
      const m = document.getElementById('f-msg');
      if (m && p.dataset.prefill && (!m.value.trim() || m.value === m.dataset.auto)) m.value = m.dataset.auto = p.dataset.prefill + '.\n\n';
    }
    const v = e.target.closest('[data-yt]');
    if (v) {
      const f = document.createElement('iframe');
      f.className = 'videoframe';
      f.title = v.dataset.title || 'Video';
      f.allow = 'autoplay; encrypted-media; picture-in-picture';
      f.allowFullscreen = true;
      f.referrerPolicy = 'strict-origin-when-cross-origin';
      f.src = `https://www.youtube-nocookie.com/embed/${v.dataset.yt}?autoplay=1&rel=0&playsinline=1`;
      v.replaceWith(f);
    }
  });

  const calm = matchMedia('(prefers-reduced-motion: reduce)');
  const OUT = 'cubic-bezier(0.23,1,0.32,1)', INOUT = 'cubic-bezier(0.77,0,0.175,1)';
  const seen = (el, fn, amount) => {
    const io = new IntersectionObserver(es => { if (es.some(e => e.isIntersecting)) { io.disconnect(); fn(); } }, { threshold: amount });
    io.observe(el);
  };

  const wires = document.querySelector('.wires');
  if (wires) { [...wires.children].forEach((li, i) => li.style.setProperty('--i', i)); seen(wires, () => wires.classList.add('in'), .25); }

  /* Phone menu: close after a choice, on Escape, or on a tap outside. */
  const menu = document.querySelector('.menu');
  menu.addEventListener('click', e => { if (e.target.closest('a')) menu.open = false; });
  document.addEventListener('click', e => { if (!menu.contains(e.target)) menu.open = false; });
  document.addEventListener('keydown', e => { if (e.key === 'Escape' && menu.open) { menu.open = false; menu.querySelector('summary').focus(); } });

  /* Work panels: each picture plays once, when its panel is in view. The hub dots stop when it leaves. */
  document.documentElement.classList.add('js');
  const panelIO = new IntersectionObserver(es => es.forEach(e => {
    if (e.isIntersecting) e.target.closest('.cs').classList.add('in');
    else if (e.target.querySelector('.run')) e.target.closest('.cs').classList.remove('in');
  }), { threshold: 0.45 });
  document.querySelectorAll('.cs svg').forEach(x => panelIO.observe(x));

  /* First screen. One set of about 11,700 dots is the portrait and also the film: they fly in as the face, then
     spell the title of each system while the screen below shows that system at work. Any chapter can be chosen,
     also halfway through a change. Without WebGL, or with reduced motion, the plain picture stays and only the words change. */
  const cover = document.getElementById('cover');
  if (cover) {
    const says = [null, ...cover.querySelectorAll('.cap5')], chapters = [...cover.querySelectorAll('.chapters [data-ch]')], stop = cover.querySelector('.stop');
    const FIRST = 3600, EACH = 6800, last5 = chapters.length;
    let now5 = 0, spent = 0, rounds = 0, playing = false, morph = () => {};
    const go = k => {
      now5 = k; spent = 0; cover.dataset.step = k; ok.textContent = okText; ok.classList.remove('sent');
      says.forEach((p, i) => p && p.classList.toggle('on', i === k));
      chapters.forEach((b, i) => { b.setAttribute('aria-pressed', i + 1 === k); b.style.setProperty('--p', i + 1 === k ? (playing ? 0 : 1) : 0); });
      morph(k);
    };
    const setPlaying = v => { playing = v; stop.querySelector('span').textContent = v ? 'Pause' : 'Play'; stop.classList.toggle('paused', !v); };
    chapters.forEach((b, i) => b.addEventListener('click', () => { setPlaying(false); if (now5 !== i + 1) go(i + 1); }));
    const ok = cover.querySelector('.ok'), okText = ok.textContent;
    ok.addEventListener('click', () => { setPlaying(false); ok.textContent = ok.dataset.done; ok.classList.add('sent'); });
    stop.addEventListener('click', () => { if (playing) setPlaying(false); else { rounds = 0; setPlaying(true); go(now5 % last5 + 1); } });

    if (!calm.matches) (async () => {
      const cv = cover.querySelector('canvas'), img = cover.querySelector('.dots');
      const gl = cv.getContext('webgl', { alpha: true, antialias: false, premultipliedAlpha: true });
      if (!gl) return;
      const [{ w, h, d }] = await Promise.all([fetch('/assets/portrait.json').then(r => r.json()), document.fonts.load('800 100px "Sofia Sans Semi Condensed"')]);
      const face = [];
      for (let i = 0; i < d.length; i++) {
        const c = d.charCodeAt(i), tie = c >= 97, s = tie ? c - 97 : c - 48;
        if (s) face.push((i % w + 0.5) / w, (Math.floor(i / w) + 0.5) / h, Math.sqrt(s / 9), tie ? 1 : 0);
      }
      const n = face.length / 4, W = 1216, H = 1320, cell = W / w;

      /* draw a picture in white and red, then place exactly n dots on it; red becomes yellow dots */
      const shape = paint => {
        const o = document.createElement('canvas'); o.width = W; o.height = H;
        const g = o.getContext('2d', { willReadFrequently: true }); g.fillStyle = g.strokeStyle = '#fff'; g.lineCap = g.lineJoin = 'round'; paint(g);
        const px = g.getImageData(0, 0, W, H).data; let area = 0, pts;
        for (let i = 3; i < px.length; i += 16) if (px[i] > 128) area++;
        let step = Math.sqrt(area * 4 / n);
        do {
          pts = [];
          for (let y = step / 2; y < H; y += step) for (let x = step / 2; x < W; x += step) { const i = ((y | 0) * W + (x | 0)) * 4; if (px[i + 3] > 128) pts.push(x, y, px[i + 1] < 128 ? 1 : 0); }
          step *= 0.994;
        } while (pts.length / 3 < n);
        const out = new Float32Array(n * 4), total = pts.length / 3, z = step * 1.12 / (cell * 1.3);
        for (let i = 0; i < n; i++) { const j = Math.floor(i * total / n) * 3; out[i * 4] = pts[j] / W; out[i * 4 + 1] = pts[j + 1] / H; out[i * 4 + 2] = z; out[i * 4 + 3] = pts[j + 2]; }
        return out;
      };
      /* above each screen the dots spell its title */
      const PAINT = [null, ...[...cover.querySelectorAll('.word span')].map((w, i) => g => {
        if (i % 2) g.fillStyle = '#f00';
        g.font = '800 400px "Sofia Sans Semi Condensed"'; g.textAlign = 'center';
        g.font = `800 ${Math.min(270, 400 * 1120 / g.measureText(w.textContent).width)}px "Sofia Sans Semi Condensed"`;
        g.fillText(w.textContent, 608, 225);
      })];
      const shapes = [new Float32Array(face)];
      const shapeOf = k => shapes[k] = shapes[k] || shape(PAINT[k]);

      const sh = (type, src) => { const x = gl.createShader(type); gl.shaderSource(x, src); gl.compileShader(x); return x; };
      const pr = gl.createProgram();
      gl.attachShader(pr, sh(gl.VERTEX_SHADER, `
        attribute vec4 a; attribute vec3 r;
        uniform vec2 res, mouse; uniform vec4 box; uniform float away, time, sz, push, live;
        varying float hot; varying float al;
        void main(){
          vec2 p = box.xy + a.xy*box.zw;
          p += (vec2(r.x - .5, r.y - .75)*res)*away*away*(.35 + r.z);
          vec2 m = p - mouse; float R = box.w*.085, f = exp(-dot(m, m)/(R*R))*push;
          p += normalize(m + .001)*f*R*(.55 + r.x*.6);
          float wave = sin(a.x*9. - a.y*6. + time*1.1)*.07*live;
          gl_Position = vec4(p.x/res.x*2. - 1., 1. - p.y/res.y*2., 0., 1.);
          gl_PointSize = max(1.5, sz*a.z*(1. + wave + f*.5));
          hot = a.w; al = 1. - away*.75;
        }`));
      gl.attachShader(pr, sh(gl.FRAGMENT_SHADER, `
        precision mediump float; varying float hot; varying float al;
        void main(){ float d = length(gl_PointCoord - .5); float c = smoothstep(.5, .36, d)*al;
          gl_FragColor = vec4(mix(vec3(1.), vec3(1., .824, .247), clamp(hot, 0., 1.))*c, c); }`));
      gl.linkProgram(pr);
      if (!gl.getProgramParameter(pr, gl.LINK_STATUS)) return;
      gl.useProgram(pr);
      const cur = new Float32Array(n * 4), vel = new Float32Array(n * 4), rnd = new Float32Array(n * 3).map(() => Math.random()), wait = new Float32Array(n);
      let to = shapes[0], from = shapes[0], since = 0;
      for (let i = 0; i < n; i++) { cur[i * 4] = rnd[i * 3] * 3 - 2; cur[i * 4 + 1] = rnd[i * 3 + 1] * 1.3 - 0.15; cur[i * 4 + 2] = 0.5; wait[i] = rnd[i * 3 + 2] * 0.5; }
      const attr = (k, size) => { const b = gl.createBuffer(), l = gl.getAttribLocation(pr, k); gl.bindBuffer(gl.ARRAY_BUFFER, b); gl.enableVertexAttribArray(l); gl.vertexAttribPointer(l, size, gl.FLOAT, false, 0, 0); return b; };
      attr('r', 3); gl.bufferData(gl.ARRAY_BUFFER, rnd, gl.STATIC_DRAW);
      attr('a', 4); gl.bufferData(gl.ARRAY_BUFFER, cur, gl.DYNAMIC_DRAW);
      gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA);
      const u = {}; ['res', 'mouse', 'box', 'away', 'time', 'sz', 'push', 'live'].forEach(k => { u[k] = gl.getUniformLocation(pr, k); });

      morph = k => {
        from = to; to = shapeOf(k); since = 0;
        for (let i = 0; i < n; i++) { wait[i] = rnd[i * 3 + 2] * 0.4; vel[i * 4] += (rnd[i * 3] - 0.5) * 2.4; vel[i * 4 + 1] += (rnd[i * 3 + 1] - 0.6) * 2.4; }
      };
      /* every dot is a spring without bounce, so a new target can arrive at any moment */
      const move = dt => {
        since += dt; if (since > 3.2) return;
        for (let i = 0; i < n; i++) {
          const t = since < wait[i] ? from : to, om = 5.2 + rnd[i * 3] * 2.4, e = Math.exp(-om * dt);
          for (let j = i * 4, z = j + 4; j < z; j++) { const x = cur[j] - t[j], q = (vel[j] + om * x) * dt; vel[j] = (vel[j] - om * q) * e; cur[j] = t[j] + (x + q) * e; }
        }
        gl.bufferSubData(gl.ARRAY_BUFFER, 0, cur);
      };
      let px = 1;
      const size = () => {
        const c = cover.getBoundingClientRect(), i = img.getBoundingClientRect();
        px = Math.min(devicePixelRatio || 1, 2);
        cv.width = Math.round(c.width * px); cv.height = Math.round(c.height * px);
        gl.viewport(0, 0, cv.width, cv.height);
        gl.uniform2f(u.res, cv.width, cv.height);
        gl.uniform4f(u.box, (i.left - c.left) * px, (i.top - c.top) * px, i.width * px, i.height * px);
        gl.uniform1f(u.sz, i.width / w * px * 1.3);
      };
      const m = { x: 0, y: 0, tx: 0, ty: 0, on: 0, p: 0 };
      let on = false, last = 0;
      const draw = now => {
        if (!on) return;
        const dt = Math.min(60, Math.max(0, now - last)), k = 1 - Math.exp(-dt / 90); last = now;
        if (playing && !document.hidden) {
          spent += dt; const len = now5 ? EACH : FIRST;
          if (now5) chapters[now5 - 1].style.setProperty('--p', Math.min(1, spent / len));
          if (spent >= len) { if (now5 === last5 && ++rounds === 2) setPlaying(false); go((now5 + 1) % (last5 + 1)); }
        }
        move(dt / 1000);
        m.x += (m.tx - m.x) * k; m.y += (m.ty - m.y) * k; m.on *= Math.exp(-dt / 260); m.p += (m.on - m.p) * (1 - Math.exp(-dt / 120)); /* the push fades as soon as the mouse rests */
        gl.uniform2f(u.mouse, m.x * px, m.y * px); gl.uniform1f(u.push, m.p);
        gl.uniform1f(u.time, now / 1000); gl.uniform1f(u.live, now5 ? 0 : 1);
        gl.uniform1f(u.away, Math.min(1, Math.max(0, scrollY / cover.offsetHeight)));
        gl.drawArrays(gl.POINTS, 0, n);
        requestAnimationFrame(draw);
      };
      cover.addEventListener('pointermove', e => {
        const c = cover.getBoundingClientRect(); m.tx = e.clientX - c.left; m.ty = e.clientY - c.top;
        if (m.p < 0.02) { m.x = m.tx; m.y = m.ty; }
        m.on = Math.min(0.7, m.on + 0.12);
      });
      cv.addEventListener('webglcontextlost', () => { on = false; setPlaying(false); cover.classList.remove('live'); });
      await img.decode().catch(() => {});
      size();
      cover.classList.add('live');
      if (now5) morph(now5); else setPlaying(true);
      new ResizeObserver(size).observe(cover);
      new IntersectionObserver(([e]) => { const was = on; on = e.isIntersecting; if (on && !was) { last = performance.now(); requestAnimationFrame(draw); } }).observe(cover);
      /* prepare the other pictures while nothing else is happening */
      const idle = window.requestIdleCallback || (f => setTimeout(f, 300));
      const prepare = k => { if (k <= last5) idle(() => { shapeOf(k); prepare(k + 1); }); };
      setTimeout(() => prepare(1), 1800);
    })();
  }

  /* Scroll story: scroll position is the only clock, so scrolling back plays it in reverse.
     p runs 0..1. tie = tangled lines pull into the hub, out = ordered lines leave it. */
  const story = document.getElementById('story');
  if (story && !calm.matches && innerHeight >= 520) {
    story.classList.add('live');
    const stage = story.querySelector('.stage'), cv = stage.querySelector('canvas'), cx = cv.getContext('2d');
    const core = stage.querySelector('.core'), scenes = [...stage.querySelectorAll('.scene')];
    const ends = [...stage.querySelectorAll('.ends')].map(e => [...e.children]);
    const step = (a, b, x) => { const t = Math.min(1, Math.max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t); };
    let seed = 7;
    const rnd = () => (seed = seed * 16807 % 2147483647) / 2147483647;
    const lines = Array.from({ length: innerWidth <= 700 ? 56 : 88 }, (_, i) => ({ from: rnd(), to: rnd(), a: rnd() - 0.5, b: rnd() - 0.5, f1: 3 + rnd() * 5, f2: 7 + rnd() * 9, ph: rnd() * 6.3, hue: i % 13 === 0 ? 2 : i % 5 === 0 ? 1 : 0, dot: i % 3 === 0, sp: 0.05 + rnd() * 0.07 }));
    const inks = ['rgba(143,166,238,.42)', 'rgba(255,255,255,.6)', 'rgba(255,210,63,.95)'];
    let W, H, tall, u0, u1, v0, v1, slots = [], p = 0, last = 0, on = false;
    const goal = () => Math.min(1, Math.max(0, -story.getBoundingClientRect().top / (story.offsetHeight - innerHeight)));
    const size = () => {
      const d = Math.min(devicePixelRatio || 1, 2);
      W = stage.clientWidth; H = stage.clientHeight; tall = W <= 700;
      cv.width = W * d; cv.height = H * d; cx.setTransform(d, 0, 0, d, 0, 0);
      const side = Math.max(20, (W - 1200) / 2);
      [u0, u1, v0, v1] = tall ? [H * 0.41, H - 118, 14, W - 14] : [side + 60, W - side - 70, H * 0.44, H * 0.95];
      slots = ends.map((set, k) => {
        const vis = set.filter(e => e.offsetParent !== null || getComputedStyle(e).display !== 'none');
        return vis.map((e, i) => {
          const v = (i + 0.5) / vis.length, at = v0 + v * (v1 - v0);
          e.style.left = tall ? at + 'px' : k ? 'auto' : side + 'px';
          e.style.right = !tall && k ? side + 'px' : 'auto';
          e.style.top = (tall ? (k ? u1 : u0) : at) + 'px';
          return v;
        });
      });
      core.style.left = (tall ? W / 2 : (u0 + u1) / 2) - core.offsetWidth / 2 + 'px';
      core.style.top = (tall ? (u0 + u1) / 2 : (v0 + v1) / 2) - core.offsetHeight / 2 + 'px';
    };
    const draw = now => {
      const tie = step(0.18, 0.44, p), out = step(0.56, 0.8, p), reach = 1 - tie / 2 + out / 2, t = now / 1000;
      cx.clearRect(0, 0, W, H);
      const pick = (set, x) => set[Math.min(set.length - 1, Math.floor(x * set.length))];
      const across = (l, u) => {
        const s = pick(slots[0], l.from) + l.a * 0.05, e = pick(slots[1], l.to) + l.b * 0.05;
        const loose = 0.5 + 0.5 * Math.tanh((s - 0.5) * 1.2 + l.a * 2.6 * Math.sin(u * l.f1 + l.ph + t * 0.35) + l.b * 1.5 * Math.sin(u * l.f2 - t * 0.5));
        const wild = s + (loose - s) * step(0, 0.32, u);
        const calmV = u < 0.5 ? s + (0.5 + l.a * 0.1 - s) * step(0, 0.46, u) : 0.5 + l.b * 0.1 + (e - 0.5 - l.b * 0.1) * step(0.54, 1, u);
        return Math.min(1, Math.max(0, wild + (calmV - wild) * tie + Math.sin(u * 9 + l.ph + t) * 0.004));
      };
      const at = (l, u) => { const a = u0 + u * (u1 - u0), b = v0 + across(l, u) * (v1 - v0); return tall ? [b, a] : [a, b]; };
      for (const l of lines) {
        cx.beginPath();
        const end = reach + (1 - tie) * (l.sp * 5 - 0.42);
        for (let i = 0; i <= 44; i++) cx.lineTo(...at(l, end * i / 44));
        cx.strokeStyle = inks[l.hue]; cx.lineWidth = l.hue ? 1.6 : 1.1; cx.stroke();
      }
      cx.fillStyle = '#ffd23f';
      for (const l of lines) if (l.dot) {
        const [x, y] = at(l, (l.ph / 6.3 + t * l.sp) % 1 * reach);
        cx.beginPath(); cx.arc(x, y, 3, 0, 7); cx.fill();
      }
      const show = [1 - step(0.2, 0.27, p), step(0.32, 0.39, p) * (1 - step(0.58, 0.64, p)), step(0.68, 0.75, p)];
      scenes.forEach((s, i) => {
        s.style.opacity = show[i];
        s.style.transform = `translateY(${(1 - show[i]) * ((i === 0 || (i === 1 && p > 0.5)) ? -28 : 28)}px)`;
        s.classList.toggle('on', show[i] > 0.5);
      });
      const c = step(0.36, 0.46, p);
      core.style.opacity = c; core.style.transform = `scale(${0.94 + 0.06 * c})`;
      ends[1].forEach((e, i) => { e.style.opacity = step(0.7 + i * 0.025, 0.77 + i * 0.025, p); });
    };
    const frame = now => {
      if (!on) return;
      p += (goal() - p) * (1 - Math.exp(-Math.min(60, now - last) / 110)); last = now;
      draw(now);
      requestAnimationFrame(frame);
    };
    new IntersectionObserver(([e]) => {
      const was = on; on = e.isIntersecting;
      if (on && !was) { last = performance.now(); requestAnimationFrame(frame); }
    }).observe(stage);
    let wide = 0;
    new ResizeObserver(() => { size(); if (wide !== W) { wide = W; p = goal(); } draw(performance.now()); }).observe(stage);
    document.fonts.ready.then(size);
    scenes[2].querySelector('a').addEventListener('focus', () => { if (goal() < 0.75) scrollTo({ top: story.offsetTop + (story.offsetHeight - innerHeight) * 0.9, behavior: 'instant' }); });
  }

  /* Survey: three taps, then an answer for that role. Each choice is counted without any personal data.
     The answers reach Zain only if the visitor sends them. */
  const survey = document.querySelector('.survey');
  if (survey) {
    const $ = id => document.getElementById(id), steps = [...survey.querySelectorAll('.sq')], pr = [...survey.querySelectorAll('.prog i')];
    const PROBLEM = {
      cost: ['Get control of the AI bill first', 'List every team that calls an AI model. Then put one gateway in front of them, with a spending limit for each team.', 'I built this kind of hub for several software teams, and spending became visible per team.', '/ai-governance-cost-control/', 'How AI cost control works'],
      pilot: ['Find what blocks the launch', 'Test the pilot with about 30 real questions and name one owner. Fix security and access before you add features.', 'I built a compliance tool that reads policies and marks what is missing. A person makes the decision.', '/ai-consultant-malaysia/', 'How I take AI to production'],
      manual: ['Automate one daily task first', 'Choose the task with the most reading or copying. AI prepares the first draft and a person decides.', 'I built a system that writes operations reports from live data, so nobody copies numbers by hand.', '/#services', 'See eight things I can automate'],
      old: ['Replace it piece by piece', 'Find the part that slows down every change and move it first, while the old system keeps running.', 'I helped move a US healthcare enrolment service from local servers to the cloud.', '/dotnet-azure-modernisation/', 'How modernisation works']
    };
    const ROLE = {
      ceo: 'For you as CEO or owner: we agree on one number at the start, and you judge the work by it.',
      cto: 'For you as CTO or head of IT: you get the design, the risks and the trade-offs in writing, and your engineers build it with me.',
      director: 'For you as director or manager: your team keeps working while we change one process at a time.'
    };
    const got = {}, call = $('s-main').href;
    let at = 0;
    const text = (k, v) => survey.querySelector(`[data-key=${k}] button[value=${v}]`).textContent;
    const show = (i, byUser) => {
      const back = i < at;
      at = i;
      steps.forEach((s, n) => { s.hidden = n !== i; });
      pr.forEach((p, n) => p.classList.toggle('on', n < i));
      $('s-back').hidden = !i;
      $('s-back').textContent = i === 3 ? 'Start again' : 'Back';
      $('s-count').textContent = i === 3 ? 'From your answers.' : `Question ${i + 1} of 3. No email needed.`;
      if (!byUser) return;
      if (!calm.matches) steps[i].animate([{ opacity: 0, transform: `translateX(${back ? -14 : 14}px)` }, { opacity: 1, transform: 'none' }], { duration: 220, easing: OUT });
      steps[i].querySelector('h2').focus({ preventScroll: true });
      const top = survey.getBoundingClientRect().top;
      if (top < 70) scrollBy({ top: top - 90 });
    };
    const result = () => {
      const [title, first, proof, href, more] = PROBLEM[got.problem], early = got.time === 'explore';
      $('s-title').textContent = title;
      $('s-first').textContent = first;
      $('s-role').textContent = ROLE[got.role];
      $('s-proof').textContent = proof;
      const b = $('s-main');
      b.textContent = early ? 'Take the free AI check' : 'Book a 30-minute call';
      b.href = early ? '/ai-readiness-check/' : call;
      b.target = early ? '' : '_blank';
      b.rel = 'noopener';
      b.dataset.ev = early ? 'survey-check' : 'survey-book-call';
      $('s-more').href = href;
      $('s-more').textContent = more;
      const said = `My role: ${text('role', got.role)}. Fix first: ${text('problem', got.problem)}. When: ${text('time', got.time)}`;
      $('s-send').dataset.prefill = said;
      const wa = document.querySelector('a[href*="wa.me/"]:not(#s-wa)');
      if (wa) $('s-wa').href = `${wa.href.split('?')[0]}?text=${encodeURIComponent(`Hi Zain, I answered the questions on your website. ${said}.`)}`;
    };
    survey.addEventListener('click', e => {
      const b = e.target.closest('.opts button');
      if (!b) return;
      const step = steps[at], key = step.dataset.key;
      got[key] = b.value;
      step.querySelectorAll('button').forEach(x => x.setAttribute('aria-pressed', x === b));
      track(`survey-${key}-${b.value}`);
      if (b.value === 'hiring') { location.href = '/hire/'; return; }
      if (at === 2) { result(); track('survey-finished'); try { localStorage.setItem('survey', 'done'); } catch (x) { /* private mode */ } }
      show(at + 1, true);
    });
    $('s-back').addEventListener('click', () => {
      if (at === 3) steps.forEach(s => s.querySelectorAll('.opts button').forEach(x => x.removeAttribute('aria-pressed')));
      show(at === 3 ? 0 : at - 1, true);
    });
  }

  /* A small corner card reminds people about the survey: once, after 25 seconds, never on phones,
     never over the survey or the contact form, and never again after it is closed. */
  let asked = '';
  try { asked = localStorage.getItem('survey') || ''; } catch (e) { asked = 'done'; }
  if (!asked && innerWidth > 700 && !/^\/(hire|ai-readiness-check|thanks)\//.test(location.pathname)) {
    const busy = () => [survey, document.getElementById('story'), document.getElementById('contact')].some(x => {
      if (!x) return false;
      const r = x.getBoundingClientRect();
      return r.top < innerHeight && r.bottom > 0;
    });
    const ask = setInterval(() => {
      let done = false;
      try { done = !!localStorage.getItem('survey'); } catch (e) { done = true; }
      if (done) { clearInterval(ask); return; }
      if (performance.now() < 25000 || document.hidden || busy()) return;
      clearInterval(ask);
      const n = document.createElement('aside');
      n.className = 'nudge';
      n.setAttribute('aria-label', 'Short survey');
      n.innerHTML = '<button class="x" type="button" aria-label="Close"></button><b>Not sure where to start?</b><p>Answer 3 questions and see what I would fix first.</p><a class="btn small dark" href="/#survey" data-ev="nudge-start">Start</a>';
      const bye = () => {
        try { localStorage.setItem('survey', 'closed'); } catch (e) { /* private mode */ }
        n.classList.add('bye');
        setTimeout(() => n.remove(), 160);
      };
      n.addEventListener('click', e => { if (e.target.closest('.x, a')) bye(); });
      document.body.append(n);
      track('nudge-shown');
    }, 1000);
  }

  /* AI hub demo */
  const demo = document.getElementById('demo');
  if (demo) {
    const cases = [
      { team: 0, model: 0, steps: ['Product team, allowed', 'No private data found', 'Short question, small model', 'Saved with its source'], log: 'Answered by the small model, at low cost, with the source saved.' },
      { team: 1, model: 1, steps: ['Data team, allowed', 'No private data found', 'Long task, inside the team budget', 'Saved with both contracts'], log: 'Answered by the large model, because this task needs it. The cost goes to the Data team.' },
      { team: 3, model: -1, stop: 1, steps: ['New squad, allowed', 'ID number found, request stopped', 'Nothing spent', 'The stop is recorded'], log: 'Stopped inside the hub. The ID number never reached an AI model.' }
    ];
    const btns = [...demo.querySelectorAll('.reqs button')], teams = [...demo.querySelectorAll('.teams span')], models = [...demo.querySelectorAll('.models span')];
    const lis = [...demo.querySelectorAll('.mid li')], log = demo.querySelector('.log'), dots = [...demo.querySelectorAll('.wire em')];
    let turn = 0;
    const wait = ms => new Promise(r => setTimeout(r, calm.matches ? 0 : ms));
    const travel = d => {
      if (calm.matches) return Promise.resolve();
      const axis = d.parentNode.offsetWidth > d.parentNode.offsetHeight ? 'X' : 'Y';
      const len = Math.max(d.parentNode.offsetWidth, d.parentNode.offsetHeight);
      return d.animate([{ opacity: 1, transform: `translate${axis}(0)` }, { opacity: 1, transform: `translate${axis}(${len}px)` }], { duration: 420, easing: INOUT }).finished.catch(() => {});
    };
    const run = async i => {
      const me = ++turn, c = cases[i], old = () => me !== turn;
      btns.forEach((b, n) => b.setAttribute('aria-pressed', n === i));
      dots.forEach(d => d.getAnimations().forEach(a => a.cancel()));
      teams.forEach((t, n) => t.classList.toggle('on', n === c.team));
      models.forEach(m => m.classList.remove('on'));
      lis.forEach(l => { l.className = 'wait'; });
      log.classList.add('wait');
      await travel(dots[0]); if (old()) return;
      for (let n = 0; n < lis.length; n++) {
        lis[n].querySelector('small').textContent = c.steps[n];
        lis[n].className = c.stop === n ? 'stop' : 'ok';
        await wait(260); if (old()) return;
      }
      if (c.model >= 0) { await travel(dots[1]); if (old()) return; models[c.model].classList.add('on'); }
      log.textContent = c.log;
      log.classList.remove('wait');
    };
    btns.forEach((b, i) => b.addEventListener('click', () => { track('demo-' + (i + 1)); run(i); }));
    if (!calm.matches) seen(demo.querySelector('.mid'), () => { if (!turn) run(0); }, 0.6);
  }

  /* Automation services: pick one and the example travels through the flow */
  const sv = document.getElementById('services');
  if (sv) {
    const tabs = [...sv.querySelectorAll('[role=tab]')], panels = [...sv.querySelectorAll('.panel')];
    let played = false;
    const play = p => {
      still();
      if (calm.matches) return;
      const enter = (el, delay) => el.animate([{ opacity: 0, transform: 'scale(.96)' }, { opacity: 1, transform: 'none' }], { duration: 280, delay, easing: OUT, fill: 'backwards' });
      const slide = (el, delay, k) => {
        const across = el.parentNode.offsetWidth > el.parentNode.offsetHeight, len = Math.max(el.parentNode.offsetWidth, el.parentNode.offsetHeight), ax = across ? 'X' : 'Y';
        el.animate([{ opacity: 1, transform: `translate${ax}(0)` }, { opacity: 1, transform: `translate${ax}(${len}px)` }], { duration: 380 * Math.max(k, 0.65), delay, easing: INOUT });
      };
      /* The first run explains the steps. After that the visitor knows them, so it plays about twice as fast. */
      const k = played ? 0.5 : 1;
      played = true;
      const d = p.querySelectorAll('.pipe em');
      enter(p.querySelector('.from'), 0);
      slide(d[0], 180 * k, k);
      enter(p.querySelector('.ai'), 480 * k);
      slide(d[1], 700 * k, k);
      enter(p.querySelector('.to'), 1000 * k);
    };
    const still = () => sv.querySelectorAll('.flow *').forEach(x => x.getAnimations().forEach(a => a.cancel()));
    const pick = (i, byKey) => {
      tabs.forEach((t, n) => { t.setAttribute('aria-selected', n === i); t.tabIndex = n === i ? 0 : -1; });
      panels.forEach((p, n) => p.classList.toggle('show', n === i));
      sv.classList.toggle('bykey', !!byKey);
      if (byKey) { still(); tabs[i].focus(); } else play(panels[i]);
    };
    tabs.forEach((t, i) => {
      t.addEventListener('click', () => { track('service-viewed-' + (i + 1)); pick(i); });
      t.addEventListener('keydown', e => {
        const k = { ArrowDown: 1, ArrowRight: 1, ArrowUp: -1, ArrowLeft: -1 }[e.key];
        if (k) { e.preventDefault(); pick((i + k + tabs.length) % tabs.length, true); }
      });
    });
    seen(sv.querySelector('.panels'), () => play(sv.querySelector('.panel.show')), 0.4);
  }

  /* Cost calculator */
  const calc = document.getElementById('calculator');
  if (calc) {
    const $ = id => document.getElementById(id), v = id => +$(id).value;
    const usd = n => '$' + Math.round(n).toLocaleString('en-US');
    const draw = () => {
      calc.querySelectorAll('input[type=range]').forEach(i => {
        const u = i.dataset.unit, n = +i.value;
        $(i.id + '-o').textContent = u === '$' ? '$' + n.toFixed(2) : n.toLocaleString('en-US') + u;
        i.style.setProperty('--p', (n - i.min) / (i.max - i.min) * 100 + '%');
      });
      const m = v('c-req') * 22 * v('c-tok') / 1e6, s = v('c-share') / 100;
      const before = m * v('c-big');
      const after = m * (1 - v('c-cache') / 100) * ((1 - s) * v('c-big') + s * Math.min(v('c-small'), v('c-big')));
      const pct = Math.round((1 - after / before) * 100);
      $('c-before').textContent = usd(before);
      $('c-after').textContent = usd(after);
      $('c-bar').style.transform = `scaleX(${after / before})`;
      $('c-save').textContent = pct > 0 ? `About ${pct}% less, or ${usd((before - after) * 12)} a year` : 'No saving with these settings';
      $('c-cta').dataset.prefill = `I used your calculator: ${v('c-req').toLocaleString('en-US')} requests a day, about ${usd(before)} a month now and ${usd(after)} through a hub`;
    };
    calc.addEventListener('input', draw);
    calc.addEventListener('change', () => track('calculator-used'), { once: true });
    draw();
  }

  /* Readiness check */
  const ready = document.getElementById('ready');
  if (ready) {
    const $ = id => document.getElementById(id), sets = [...ready.querySelectorAll('fieldset')], dots = [...document.querySelectorAll('#ready-result .dots i')];
    let done = false;
    const draw = () => {
      const a = sets.map(f => { const c = f.querySelector('input:checked'); return c ? +c.value : null; });
      const n = a.filter(x => x !== null).length;
      dots.forEach((d, i) => { d.className = a[i] === null ? '' : 's' + a[i]; });
      $('ready-count').textContent = n + ' of ' + sets.length + ' answered';
      $('ready-out').hidden = n < sets.length;
      if (n < sets.length) return;
      const fix = sets.map((f, i) => ({ f, s: a[i], i })).filter(x => x.s < 2).sort((x, y) => x.s - y.s || x.i - y.i);
      const sum = a.reduce((x, y) => x + y, 0), no = a.includes(0);
      $('ready-title').textContent = !fix.length ? 'Ready for a small release' : sum >= 8 && !no ? 'Close. Finish these first' : sum >= 6 ? 'Good start, with real gaps' : 'Start with the basics';
      $('ready-text').textContent = fix.length ? 'Work on these in order:' : 'Start with one team, watch the answers every day, and grow from there.';
      $('ready-list').replaceChildren(...fix.slice(0, 3).map(x => {
        const li = document.createElement('li'), b = document.createElement('strong');
        b.textContent = x.f.dataset.title + '. ';
        li.append(b, x.f.dataset.advice);
        return li;
      }));
      $('ready-cta').dataset.prefill = 'I did your AI check. Result: ' + $('ready-title').textContent + (fix.length ? '. To fix: ' + fix.slice(0, 3).map(x => x.f.dataset.title.toLowerCase()).join(', ') : '');
      if (!done) {
        done = true;
        track('check-finished');
        const box = $('ready-result').getBoundingClientRect();
        if (box.top > innerHeight - 160 || box.top < 0) $('ready-result').scrollIntoView({ block: 'center' });
      }
    };
    ready.addEventListener('change', draw);
    ready.addEventListener('submit', e => e.preventDefault());
    $('ready-reset').addEventListener('click', () => { ready.reset(); done = false; draw(); ready.querySelector('input').focus(); });
    draw();
  }

  /* The host may add its own badge in the bottom right corner. While it is there, the phone bar makes room for it. */
  new MutationObserver((_, watch) => {
    if (!document.getElementById('nl-badge-frame')) return;
    document.documentElement.classList.add('has-badge');
    watch.disconnect();
  }).observe(document.body, { childList: true });
  if (document.getElementById('nl-badge-frame')) document.documentElement.classList.add('has-badge');
  /* The WhatsApp button waits until the first screen, which has its own link, has passed. */
  const wafloat = document.querySelector('.wafloat'), firstScreen = document.getElementById('cover');
  if (firstScreen) new IntersectionObserver(([e]) => wafloat.classList.toggle('off', e.isIntersecting)).observe(firstScreen);
  const form = document.getElementById('contact-form');
  if (form) {
    const status = document.getElementById('f-status');
    document.getElementById('f-source').value = source;
    document.getElementById('f-page').value = location.pathname;
    /* Errors sit next to the field. They appear after leaving a field or sending, and clear while typing. */
    form.noValidate = true;
    const fields = ['f-name', 'f-email', 'f-msg'].map(id => document.getElementById(id));
    const words = { 'f-name': 'Please write your name.', 'f-email': 'Please write your email, so I can reply.', 'f-msg': 'Please write a sentence or two about it.' };
    const check = f => {
      const empty = !f.value.trim();
      const bad = empty || !f.validity.valid;
      f.setAttribute('aria-invalid', bad);
      document.getElementById(f.getAttribute('aria-describedby')).textContent = !bad ? '' : empty ? words[f.id] : 'This email looks incomplete. Example: name@company.com';
      return !bad;
    };
    fields.forEach(f => {
      f.addEventListener('blur', () => { if (f.value.trim()) check(f); });
      f.addEventListener('input', () => { if (f.getAttribute('aria-invalid') === 'true') check(f); });
    });
    /* WhatsApp needs only the message: it opens a chat with the text already written, and the visitor presses send. */
    document.getElementById('f-wa').addEventListener('click', () => {
      if (!check(fields[2])) { fields[2].focus(); return; }
      const name = fields[0].value.trim(), about = form.querySelector('[name=reason]:checked + span').textContent;
      track('message-whatsapp');
      open(`https://wa.me/60103635921?text=${encodeURIComponent(`Hi Zain,${name ? ` I am ${name}.` : ''} ${about}.\n\n${fields[2].value.trim()}`)}`, '_blank', 'noopener');
    });
    form.addEventListener('submit', async e => {
      e.preventDefault();
      const wrong = fields.filter(f => !check(f));
      if (wrong.length) { status.textContent = ''; wrong[0].focus(); return; }
      const btn = form.querySelector('button');
      btn.disabled = true;
      btn.classList.add('busy');
      status.className = 'status';
      status.textContent = 'Sending...';
      try {
        const r = await fetch('/', {
          method: 'POST',
          headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
          body: new URLSearchParams(new FormData(form)).toString()
        });
        if (!r.ok) throw new Error(r.status);
        track('message-sent-' + form.elements.reason.value);
        form.reset();
        status.className = 'status ok';
        status.textContent = 'Thank you, your message was sent. I usually reply within a day.';
      } catch (err) {
        status.className = 'status bad';
        status.textContent = 'Your message was not sent. Please use WhatsApp or book a call.';
      }
      btn.disabled = false;
      btn.classList.remove('busy');
    });
  }
}
