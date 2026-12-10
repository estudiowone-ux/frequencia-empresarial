/* Frequência Empresarial · interações da página de vendas */
(() => {
  // ------------------------------------------------------------------ configuração
  // Número real do atendimento (DDI + DDD + número). Mensagem por botão em data-wa-text.
  const WA_NUMBER = "5511942429283";
  const WA_DEFAULT = "Olá! Vim pelo site da Frequência Empresarial e quero saber mais sobre a Edição 01.";
  // Quando a data e o local estiverem fechados, preencha aqui (aparecem no card de preço).
  const EDICAO = { nome: "Edição 01", quando: "janeiro de 2027", local: "" };

  const wa = (t) => `https://wa.me/${WA_NUMBER}?text=${encodeURIComponent(t || WA_DEFAULT)}`;
  document.documentElement.classList.add("js");
  document.querySelectorAll("[data-wa]").forEach((a) => {
    if (a.id === "diag-send") return;
    a.href = wa(a.dataset.waText);
    a.target = "_blank";
    a.rel = "noopener";
  });
  document.querySelectorAll("[data-edicao]").forEach((e) => (e.textContent = EDICAO.nome));
  document.querySelectorAll("[data-quando]").forEach((e) => (e.textContent = EDICAO.quando));
  if (EDICAO.local) document.querySelectorAll("[data-local]").forEach((e) => (e.textContent = `Local: ${EDICAO.local}.`));
  const y = document.getElementById("y");
  if (y) y.textContent = new Date().getFullYear();

  // "Voltar ao topo": o cabeçalho é fixo, então o navegador não rola até ele sozinho
  document.querySelectorAll('a[href="#top"]').forEach((a) =>
    a.addEventListener("click", (e) => {
      if (window.Lenis && window.gsap && !matchMedia("(prefers-reduced-motion: reduce)").matches) return;
      e.preventDefault();
      window.scrollTo({ top: 0, behavior: "smooth" });
    })
  );

  // ------------------------------------------------------------------ topo e barra móvel
  const top = document.querySelector(".top");
  const mcta = document.querySelector(".mcta");
  const inv = document.getElementById("investimento");
  const onScroll = () => {
    const sy = window.scrollY;
    top.classList.toggle("is-solid", sy > 40);
    if (mcta) {
      const r = inv.getBoundingClientRect();
      const inPrice = r.top < innerHeight && r.bottom > 0;
      mcta.classList.toggle("is-on", sy > innerHeight * 0.8 && !inPrice);
    }
  };
  addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  // ------------------------------------------------------------------ pré-diagnóstico com gráfico radar (8 frequências)
  let radarResult = "";
  let touched = false;
  const form = document.getElementById("diag");
  if (form) {
    const inputs = [...form.querySelectorAll("input")];
    const scoreEl = document.getElementById("diag-score");
    const weakEl = document.getElementById("diag-weak");
    const svg = document.querySelector(".radar__svg");
    const NS = "http://www.w3.org/2000/svg";
    const R = 160;
    const n = inputs.length;
    const pt = (i, r) => {
      const a = (Math.PI * 2 * i) / n - Math.PI / 2;
      return [Math.cos(a) * r, Math.sin(a) * r];
    };
    const mk = (tag, attrs, parent) => {
      const el = document.createElementNS(NS, tag);
      Object.entries(attrs).forEach(([k, v]) => el.setAttribute(k, v));
      parent.appendChild(el);
      return el;
    };
    const rings = svg.querySelector(".radar__rings");
    const axes = svg.querySelector(".radar__axes");
    const dotsG = svg.querySelector(".radar__dots");
    const labelsG = svg.querySelector(".radar__labels");
    const shape = svg.querySelector(".radar__shape");
    [0.25, 0.5, 0.75, 1].forEach((f) => mk("polygon", { points: inputs.map((_, i) => pt(i, R * f).join(",")).join(" ") }, rings));
    const dots = [];
    const labels = [];
    inputs.forEach((inp, i) => {
      const [x, y] = pt(i, R);
      mk("line", { x1: 0, y1: 0, x2: x, y2: y }, axes);
      dots.push(mk("circle", { r: 5, cx: 0, cy: 0 }, dotsG));
      const [lx, ly] = pt(i, R + 30);
      const anchor = Math.abs(lx) < 4 ? "middle" : lx > 0 ? "start" : "end";
      const t = mk("text", { x: lx, y: ly + 4, "text-anchor": anchor }, labelsG);
      t.innerHTML = `${inp.dataset.short} <tspan class="n">5</tspan>`;
      labels.push(t);
    });
    // valores desenhados (animam até as notas)
    const live = inputs.map(() => 0);
    const render = () => {
      shape.setAttribute("points", live.map((v, i) => pt(i, (R * v) / 10).join(",")).join(" "));
      live.forEach((v, i) => {
        const [x, y] = pt(i, (R * v) / 10);
        dots[i].setAttribute("cx", x.toFixed(1));
        dots[i].setAttribute("cy", y.toFixed(1));
      });
    };
    let raf = 0;
    const animate = () => {
      cancelAnimationFrame(raf);
      const step = () => {
        let moving = false;
        inputs.forEach((inp, i) => {
          const d = +inp.value - live[i];
          if (Math.abs(d) > 0.01) {
            live[i] += d * 0.18;
            moving = true;
          } else live[i] = +inp.value;
        });
        render();
        if (moving) raf = requestAnimationFrame(step);
      };
      raf = requestAnimationFrame(step);
    };
    const update = () => {
      const vals = inputs.map((i) => +i.value);
      const min = Math.min(...vals);
      const max = Math.max(...vals);
      const flat = max === min;
      const weak = flat ? [] : inputs.filter((i) => +i.value === min);
      inputs.forEach((inp, k) => {
        inp.nextElementSibling.textContent = inp.value;
        inp.style.setProperty("--p", `${inp.value * 10}%`);
        const w = weak.includes(inp);
        inp.parentElement.classList.toggle("is-weak", w);
        dots[k].classList.toggle("is-weak", w);
        labels[k].classList.toggle("is-weak", w);
        labels[k].querySelector(".n").textContent = inp.value;
      });
      const score = Math.round((vals.reduce((a, b) => a + b, 0) / (n * 10)) * 100);
      scoreEl.textContent = score;
      const names = weak.map((i) => i.name);
      weakEl.innerHTML = flat ? "Mova as notas para achar o ponto de ruído." : `Ponto de ruído: <b>${names.join(", ")}</b>. É por aqui que o plano começa.`;
      const notas = inputs.map((i) => `${i.name} ${i.value}`).join(", ");
      // o resultado vai junto na aplicação (formulário abaixo), só se a pessoa mexeu nas notas
      if (touched) {
        radarResult = `Pré-diagnóstico: ${score}/100. Ponto de ruído: ${names.join(", ") || "a definir"}. Notas: ${notas}.`;
        const box = document.getElementById("apf-radar");
        if (box) {
          box.hidden = false;
          box.textContent = `Seu pré-diagnóstico (${score}/100, ruído em ${names.join(", ") || "a definir"}) vai junto na aplicação.`;
        }
      }
      animate();
    };
    form.addEventListener("input", () => { touched = true; update(); });
    // o gráfico cresce quando aparece na tela
    const io = new IntersectionObserver((es) => {
      if (es.some((e) => e.isIntersecting)) {
        update();
        io.disconnect();
      }
    }, { threshold: 0.3 });
    io.observe(svg);
    render();
  }

  // ------------------------------------------------------------------ aplicação para o Diagnóstico 360° (vai para o WhatsApp, nada é salvo)
  const apf = document.getElementById("apf");
  if (apf) {
    const err = document.getElementById("apf-err");
    document.querySelectorAll("[data-interesse]").forEach((b) =>
      b.addEventListener("click", () => {
        const sel = apf.elements.interesse;
        if (sel) sel.value = b.dataset.interesse;
      })
    );
    const val = (n) => {
      const el = apf.elements[n];
      return (el && (el.value || "").trim()) || "";
    };
    apf.addEventListener("input", (e) => {
      const t = e.target;
      t.classList.remove("is-bad");
      const g = t.closest(".chips");
      if (g) g.classList.remove("is-bad");
    });
    apf.addEventListener("submit", (e) => {
      e.preventDefault();
      const req = ["nome", "cargo", "empresa", "segmento", "equipe", "faturamento", "area"];
      let first = null;
      req.forEach((n) => {
        const ok = !!val(n);
        const el = apf.elements[n];
        const target = el instanceof RadioNodeList ? el[0].closest(".chips") : el;
        target.classList.toggle("is-bad", !ok);
        if (!ok && !first) first = target;
      });
      err.hidden = !first;
      if (first) {
        (first.querySelector ? first.querySelector("input,select,textarea") || first : first).focus();
        return;
      }
      const linhas = [
        "Olá! Quero agendar o Diagnóstico 360° da Frequência Empresarial.",
        "",
        `Nome: ${val("nome")} (${val("cargo")})`,
        `Empresa: ${val("empresa")}${val("site") ? " · " + val("site") : ""}`,
        `Segmento: ${val("segmento")}`,
        `Equipe: ${val("equipe")}`,
        `Faturamento: ${val("faturamento")}`,
        `Área que mais trava: ${val("area")}`,
      ];
      if (val("gargalo")) linhas.push(`Principal gargalo: ${val("gargalo")}`);
      linhas.push(`Formato de interesse: ${val("interesse")}`);
      if (radarResult) linhas.push(radarResult);
      const url = wa(linhas.join("\n"));
      const w = window.open(url, "_blank");
      if (w) w.opener = null;
      else location.href = url;
    });
  }

  // ------------------------------------------------------------------ vídeo da linha do tempo
  const film = document.querySelector(".film");
  if (film) {
    const v = film.querySelector("video");
    film.querySelector(".film__play").addEventListener("click", () => {
      v.play();
    });
    v.addEventListener("play", () => film.classList.add("is-playing"));
    v.addEventListener("ended", () => film.classList.remove("is-playing"));
  }

  // ------------------------------------------------------------------ sinal: do ruído ao alinhamento
  const path = document.getElementById("signal-path");
  const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (path) {
    const W = 1440;
    const H = 120;
    const N = 180;
    const seeds = Array.from({ length: N + 1 }, (_, i) => Math.sin(i * 12.9898) * 43758.5453 % 1);
    let calm = reduce ? 1 : 0;
    let t = 0;
    const draw = () => {
      let d = "";
      for (let i = 0; i <= N; i++) {
        const x = (i / N) * W;
        const noise = (seeds[i] - 0.5) * 70 + Math.sin(i * 0.9 + t * 3) * 14;
        const wave = Math.sin((i / N) * Math.PI * 6 + t) * 16;
        const yv = H / 2 + noise * (1 - calm) + wave * calm;
        d += `${i ? "L" : "M"}${x.toFixed(1)} ${yv.toFixed(1)}`;
      }
      path.setAttribute("d", d);
    };
    draw();
    if (!reduce) {
      const start = performance.now();
      const loop = (now) => {
        t = (now - start) / 1600;
        calm = Math.min(1, Math.max(0, (now - start - 500) / 1800));
        calm = 1 - Math.pow(1 - calm, 3);
        draw();
        if (document.visibilityState === "visible") requestAnimationFrame(loop);
        else document.addEventListener("visibilitychange", () => requestAnimationFrame(loop), { once: true });
      };
      requestAnimationFrame(loop);
    }
  }

  // ------------------------------------------------------------------ rolagem e entradas
  const ready = () => {
    if (!window.gsap || reduce) {
      document.querySelectorAll(".reveal").forEach((e) => (e.style.opacity = 1));
      return;
    }
    const { gsap } = window;
    gsap.registerPlugin(window.ScrollTrigger);
    if (window.Lenis) {
      const lenis = new window.Lenis({ duration: 1.05 });
      lenis.on("scroll", window.ScrollTrigger.update);
      gsap.ticker.add((time) => lenis.raf(time * 1000));
      gsap.ticker.lagSmoothing(0);
      document.querySelectorAll('a[href^="#"]').forEach((a) =>
        a.addEventListener("click", (e) => {
          const id = a.getAttribute("href");
          if (id.length < 2) return;
          if (id === "#top") {
            e.preventDefault();
            lenis.scrollTo(0);
            return;
          }
          const el = document.querySelector(id);
          if (!el) return;
          e.preventDefault();
          lenis.scrollTo(el, { offset: -76 });
        })
      );
    }
    gsap.from(".hero__txt > *", { y: 30, opacity: 0, duration: 0.9, ease: "power3.out", stagger: 0.08 });
    gsap.from(".por", { y: 40, opacity: 0, duration: 1, ease: "power3.out", stagger: 0.15, delay: 0.2 });
    window.ScrollTrigger.batch(".reveal", {
      start: "top 88%",
      once: true,
      onEnter: (els) => gsap.to(els, { opacity: 1, y: 0, duration: 0.9, ease: "power3.out", stagger: 0.08 }),
    });
    // contadores: o número final já está no HTML; aqui só sobe contando
    document.querySelectorAll("[data-count]").forEach((el) => {
      const end = +el.dataset.count;
      const pre = el.dataset.prefix || "";
      const o = { v: 0 };
      window.ScrollTrigger.create({
        trigger: el,
        start: "top 92%",
        once: true,
        onEnter: () =>
          gsap.to(o, {
            v: end,
            duration: 1.4,
            ease: "power2.out",
            onUpdate: () => (el.textContent = pre + Math.round(o.v).toLocaleString("pt-BR")),
          }),
      });
    });
  };
  if (document.readyState === "complete") ready();
  else addEventListener("load", ready);
})();
