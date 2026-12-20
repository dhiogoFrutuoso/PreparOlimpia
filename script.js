(() => {
  const VALID_ROUTES = new Set([
    "inicio",
    "nivel-1",
    "nivel-2",
    "nivel-3",
    "obmep",
    "obm",
    "sobre",
    "contato",
  ]);

  const PAGE_TITLES = {
    inicio: "PreparOlímpia — Prepare-se para as Olimpíadas de Matemática",
    "nivel-1": "Nível 1: Olimpíada Mandacaru — PreparOlímpia",
    "nivel-2": "Nível 2: Olimpíada Canguru — PreparOlímpia",
    "nivel-3": "Nível 3: OBMEP ou OBM — PreparOlímpia",
    obmep: "OBMEP — PreparOlímpia",
    obm: "OBM — PreparOlímpia",
    sobre: "Sobre & Direitos Autorais — PreparOlímpia",
    contato: "Contato — PreparOlímpia",
  };

  const views = document.querySelectorAll(".view");
  const navLinks = document.querySelectorAll(".pill-nav .nav-link");
  const CHECKLIST_STORAGE_KEY = "preparolimpia_checklist_v1";

  function resolveRouteFromHash() {
    const raw = window.location.hash.replace(/^#\/?/, "").trim().toLowerCase();
    return VALID_ROUTES.has(raw) ? raw : "inicio";
  }

  function showRoute(route, { updateHash = false, scroll = true } = {}) {
    const target = VALID_ROUTES.has(route) ? route : "inicio";

    views.forEach((view) => {
      const isActive = view.dataset.view === target;
      view.classList.toggle("active", isActive);
    });

    const activeNavKey = target === "obmep" || target === "obm" ? "nivel-3" : target;
    navLinks.forEach((link) => {
      const isMatch = link.dataset.route === activeNavKey;
      link.classList.toggle("active", isMatch);
      if (isMatch) {
        link.setAttribute("aria-current", "page");
      } else {
        link.removeAttribute("aria-current");
      }
    });

    document.title = PAGE_TITLES[target] || PAGE_TITLES.inicio;

    if (updateHash && window.location.hash !== `#${target}`) {
      window.location.hash = `#${target}`;
    }

    if (scroll) {
      window.scrollTo({ top: 0, behavior: "smooth" });
    }
  }

  // Intercept internal route clicks for instant navigation
  document.addEventListener("click", (event) => {
    const anchor = event.target.closest("a[data-route]");
    if (!anchor) return;
    const route = anchor.dataset.route;
    if (!VALID_ROUTES.has(route)) return;
    event.preventDefault();
    showRoute(route, { updateHash: true, scroll: true });
  });

  window.addEventListener("hashchange", () => {
    showRoute(resolveRouteFromHash(), { updateHash: false, scroll: true });
  });

  // Restore and persist study checklist progress in localStorage
  function initChecklists() {
    let saved = {};
    try {
      saved = JSON.parse(localStorage.getItem(CHECKLIST_STORAGE_KEY) || "{}");
    } catch {
      saved = {};
    }

    document.querySelectorAll('.checklist input[type="checkbox"][data-key]').forEach((box) => {
      const key = box.dataset.key;
      if (saved[key]) {
        box.checked = true;
      }
      box.addEventListener("change", () => {
        saved[key] = box.checked;
        try {
          localStorage.setItem(CHECKLIST_STORAGE_KEY, JSON.stringify(saved));
        } catch {
          // Ignore storage quota or privacy-mode errors
        }
      });
    });
  }

  // Contact form client-side validation & feedback
  function initContactForm() {
    const form = document.getElementById("contact-form");
    const feedback = document.getElementById("form-feedback");
    if (!form || !feedback) return;

    form.addEventListener("submit", (event) => {
      event.preventDefault();
      const nome = form.nome.value.trim();
      const email = form.email.value.trim();
      const mensagem = form.mensagem.value.trim();

      if (!nome || !email || !mensagem) {
        feedback.textContent = "Preencha todos os campos antes de enviar.";
        feedback.style.color = "#ffdf7e";
        return;
      }

      if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) {
        feedback.textContent = "Informe um endereço de e-mail válido.";
        feedback.style.color = "#ffdf7e";
        return;
      }

      feedback.textContent = `Obrigado, ${nome}! Mensagem registrada localmente (conecte um serviço de envio ou e-mail oficial para receber respostas).`;
      feedback.style.color = "#9ef0b8";
      form.reset();
    });
  }

  // Initial load
  showRoute(resolveRouteFromHash(), { updateHash: false, scroll: false });
  initChecklists();
  initContactForm();
})();
