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

  // ------------------------------------------------------------------ pré-diagnóstico
  const form = document.getElementById("diag");
  if (form) {
    const inputs = [...form.querySelectorAll("input")];
    const scoreEl = document.getElementById("diag-score");
    const weakEl = document.getElementById("diag-weak");
    const send = document.getElementById("diag-send");
    const update = () => {
      let sum = 0;
      let min = Infinity;
      inputs.forEach((i) => {
        const v = +i.value;
        sum += v;
        min = Math.min(min, v);
        i.nextElementSibling.textContent = v;
        i.style.setProperty("--p", `${v * 10}%`);
      });
      const max = Math.max(...inputs.map((i) => +i.value));
      const flat = max === min;
      const weak = flat ? [] : inputs.filter((i) => +i.value === min);
      inputs.forEach((i) => i.parentElement.classList.toggle("is-weak", weak.includes(i)));
      const score = Math.round((sum / (inputs.length * 10)) * 100);
      scoreEl.textContent = score;
      const names = weak.map((i) => i.name);
      weakEl.innerHTML = flat ? "Mova as notas para achar o ponto de ruído." : `Ponto de ruído: <b>${names.join(", ")}</b>`;
      const notas = inputs.map((i) => `${i.name}: ${i.value}`).join(" · ");
      send.href = wa(`Olá! Fiz o pré-diagnóstico da Frequência Empresarial. Minha frequência: ${score}/100. Ponto de ruído: ${names.join(", ") || "a definir"}. Notas: ${notas}. Quero garantir minha vaga na Edição 01.`);
      send.target = "_blank";
      send.rel = "noopener";
    };
    form.addEventListener("input", update);
    update();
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
