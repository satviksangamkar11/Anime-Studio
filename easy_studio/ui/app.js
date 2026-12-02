"use strict";

const STRINGS = {
  hi: {
    appTitle: "ईज़ी स्टूडियो",
    home: "मुख्य पृष्ठ",
    langToggle: "English",
    tellSatvik: "सतविक को बताओ",
    copied: "कॉपी हो गया",
    leftToday: (n) => `आज बचे: ₹${Math.round(n)}`,
    diskLow: "कंप्यूटर में जगह कम है",
    newReel: "नई रील",
    comingSoon: "जल्द आ रहा है",
    steps: {
      kahani: "कहानी",
      tasveeren: "तस्वीरें",
      chhota: "छोटा वीडियो",
      bada: "बड़ा वीडियो",
      final: "तैयार",
    },
    stepHelp: {
      kahani: "अभी इस रील की कहानी तैयार की जा रही है।",
      tasveeren: "इस रील की तस्वीरें और हिस्से तैयार हैं। आप छोटा नमूना बना सकती हैं।",
      chhota: "अब छोटा नमूना वीडियो बनाइए और देखकर मंज़ूर कीजिए।",
      bada: "छोटा नमूना मंज़ूर हो गया है। अब आप बड़ा और साफ़ वीडियो बना सकती हैं।",
      final: "यह रील पूरी तरह तैयार है।",
    },
    makeDraft: "छोटा नमूना बनाओ",
    makeFinish: "उच्च गुणवत्ता वाला वीडियो बनाओ",
    moneyAsk: (mins, rupees, left) =>
      `इसमें लगभग ${mins} मिनट लगेंगे, ₹${Math.round(rupees)}। आज बचे: ₹${Math.round(left)}। शुरू करें?`,
    yes: "हाँ",
    no: "नहीं",
    close: "बंद करें",
    queuedMsg: "काम कतार में लग गया है।",
    busyMsg: "अभी एक वीडियो बन रहा है। कृपया इंतज़ार करें।",
    errorMsg: "अभी काम शुरू नहीं हो सका। कृपया सतविक को बताएं।",
  },
  en: {
    appTitle: "Easy Studio",
    home: "Home",
    langToggle: "हिंदी",
    tellSatvik: "Tell Satvik",
    copied: "Copied",
    leftToday: (n) => `Left today: ₹${Math.round(n)}`,
    diskLow: "Disk space is low",
    newReel: "New Reel",
    comingSoon: "Coming soon",
    steps: {
      kahani: "Story",
      tasveeren: "Pictures",
      chhota: "Small Video",
      bada: "Big Video",
      final: "Ready",
    },
    stepHelp: {
      kahani: "The story for this reel is still being prepared.",
      tasveeren: "Pictures for this reel are ready. You can make a small preview.",
      chhota: "Make a small preview video and check it first.",
      bada: "The small preview is approved. Now you can make the high quality video.",
      final: "This reel is completely ready.",
    },
    makeDraft: "Make Small Preview",
    makeFinish: "Make High Quality Video",
    moneyAsk: (mins, rupees, left) =>
      `This will take about ${mins} minutes, ₹${Math.round(rupees)}. Left today: ₹${Math.round(left)}. Start?`,
    yes: "Yes",
    no: "No",
    close: "Close",
    queuedMsg: "Added to the queue.",
    busyMsg: "A video is already being made. Please wait.",
    errorMsg: "Could not start right now. Please tell Satvik.",
  },
};

const state = {
  lang: "hi",
  reels: [],
  status: { left_today_rupees: 0, disk_free_gb: 0, disk_low: false, busy: false },
  currentReel: null,
};

function t() {
  return STRINGS[state.lang];
}

function showToast(msg) {
  const el = document.getElementById("toast");
  el.textContent = msg;
  el.classList.remove("hidden");
  clearTimeout(showToast._timer);
  showToast._timer = setTimeout(() => el.classList.add("hidden"), 2600);
}

async function fetchJson(url, opts) {
  const res = await fetch(url, opts);
  const data = await res.json();
  return { ok: res.ok, data };
}

async function refreshData() {
  const [reelsRes, statusRes] = await Promise.all([
    fetchJson("/api/reels"),
    fetchJson("/api/status"),
  ]);
  if (reelsRes.ok) state.reels = reelsRes.data;
  if (statusRes.ok) state.status = statusRes.data;
  if (state.currentReel) {
    state.currentReel =
      state.reels.find((r) => r.name === state.currentReel.name) || null;
  }
  renderAll();
}

function renderTopBar() {
  const dict = t();
  const homeBtn = document.getElementById("homeBtn");
  const titleBar = document.getElementById("reelTitleBar");
  const pillsWrap = document.getElementById("stepPills");
  const leftPill = document.getElementById("leftTodayPill");
  const diskPill = document.getElementById("diskWarnPill");
  const langBtn = document.getElementById("langBtn");
  const helpBtn = document.getElementById("helpBtn");

  homeBtn.textContent = dict.home;
  langBtn.textContent = dict.langToggle;
  helpBtn.textContent = dict.tellSatvik;
  leftPill.textContent = dict.leftToday(state.status.left_today_rupees);

  if (state.status.disk_low) {
    diskPill.textContent = dict.diskLow;
    diskPill.classList.remove("hidden");
  } else {
    diskPill.classList.add("hidden");
  }

  if (state.currentReel) {
    homeBtn.classList.remove("hidden");
    titleBar.textContent = state.currentReel.title;
    pillsWrap.classList.remove("hidden");
    const activeStep =
      state.currentReel.step === "final" ? "bada" : state.currentReel.step;
    pillsWrap.querySelectorAll(".pill").forEach((pill) => {
      const key = pill.dataset.step;
      pill.textContent = dict.steps[key];
      pill.classList.toggle("active", key === activeStep);
    });
  } else {
    homeBtn.classList.add("hidden");
    titleBar.textContent = dict.appTitle;
    pillsWrap.classList.add("hidden");
  }
}

function renderHome(main) {
  const dict = t();
  const grid = document.createElement("div");
  grid.className = "home-grid";

  for (const reel of state.reels) {
    const card = document.createElement("button");
    card.type = "button";
    card.className = "reel-card";
    card.addEventListener("click", () => {
      state.currentReel = reel;
      renderAll();
    });

    if (reel.picture) {
      const img = document.createElement("img");
      img.className = "reel-thumb";
      img.src = reel.picture;
      img.alt = reel.title;
      card.appendChild(img);
    }

    const body = document.createElement("div");
    body.className = "reel-card-body";

    const title = document.createElement("h2");
    title.className = "reel-card-title";
    title.textContent = reel.title;

    const step = document.createElement("span");
    step.className = "reel-card-step";
    step.textContent = dict.steps[reel.step] || reel.step;

    body.appendChild(title);
    body.appendChild(step);
    card.appendChild(body);
    grid.appendChild(card);
  }

  const newCard = document.createElement("button");
  newCard.type = "button";
  newCard.className = "reel-card new-reel-card";
  newCard.addEventListener("click", () => showToast(dict.comingSoon));

  const plus = document.createElement("div");
  plus.className = "new-reel-plus";
  plus.textContent = "+";

  const label = document.createElement("div");
  label.className = "reel-card-title";
  label.textContent = dict.newReel;

  newCard.appendChild(plus);
  newCard.appendChild(label);
  grid.appendChild(newCard);

  main.appendChild(grid);
}

function renderReelView(main) {
  const dict = t();
  const reel = state.currentReel;
  const card = document.createElement("section");
  card.className = "step-card";

  const heading = document.createElement("h1");
  heading.textContent = dict.steps[reel.step] || reel.step;

  const desc = document.createElement("p");
  desc.textContent = dict.stepHelp[reel.step] || "";

  const actions = document.createElement("div");
  actions.className = "step-actions";

  if (reel.step !== "kahani" && reel.step !== "final") {
    const draftBtn = document.createElement("button");
    draftBtn.type = "button";
    draftBtn.className = "btn btn-primary";
    draftBtn.textContent = dict.makeDraft;
    draftBtn.addEventListener("click", () => openMoneyBox(reel, "draft"));
    actions.appendChild(draftBtn);
  }

  if (reel.drafts_approved && reel.step !== "final") {
    const finishBtn = document.createElement("button");
    finishBtn.type = "button";
    finishBtn.className = "btn btn-green";
    finishBtn.textContent = dict.makeFinish;
    finishBtn.addEventListener("click", () => openMoneyBox(reel, "finish"));
    actions.appendChild(finishBtn);
  }

  card.appendChild(heading);
  card.appendChild(desc);
  card.appendChild(actions);
  main.appendChild(card);
}

function renderAll() {
  renderTopBar();
  const main = document.getElementById("mainArea");
  main.innerHTML = "";
  if (state.currentReel) {
    renderReelView(main);
  } else {
    renderHome(main);
  }
}

function closeMoneyModal() {
  document.getElementById("moneyModal").classList.add("hidden");
}

async function openMoneyBox(reel, stage) {
  const dict = t();
  const clipsParam = (reel.clips || []).join(",");
  const url = `/api/money_box?reel=${encodeURIComponent(reel.name)}&stage=${encodeURIComponent(stage)}&clips=${encodeURIComponent(clipsParam)}`;
  const { ok, data } = await fetchJson(url);
  if (!ok) {
    showToast(dict.errorMsg);
    return;
  }

  const modal = document.getElementById("moneyModal");
  const msgEl = document.getElementById("moneyMessage");
  const actEl = document.getElementById("moneyActions");
  actEl.innerHTML = "";

  if (!data.allowed) {
    msgEl.textContent = data.reason_hi || dict.errorMsg;
    const closeBtn = document.createElement("button");
    closeBtn.type = "button";
    closeBtn.className = "btn btn-soft";
    closeBtn.textContent = dict.close;
    closeBtn.addEventListener("click", closeMoneyModal);
    actEl.appendChild(closeBtn);
  } else {
    msgEl.textContent = dict.moneyAsk(data.minutes, data.rupees, data.left_today);

    const yesBtn = document.createElement("button");
    yesBtn.type = "button";
    yesBtn.className = "btn btn-green";
    yesBtn.textContent = dict.yes;
    yesBtn.addEventListener("click", async () => {
      const startRes = await fetchJson("/api/start", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          reel: reel.name,
          stage,
          clips: reel.clips || [],
          confirm: true,
        }),
      });
      closeMoneyModal();
      if (startRes.ok && startRes.data.queued) {
        showToast(dict.queuedMsg);
      } else {
        showToast(startRes.data.reason_hi || dict.errorMsg);
      }
      refreshData();
    });

    const noBtn = document.createElement("button");
    noBtn.type = "button";
    noBtn.className = "btn btn-soft";
    noBtn.textContent = dict.no;
    noBtn.addEventListener("click", closeMoneyModal);

    actEl.appendChild(yesBtn);
    actEl.appendChild(noBtn);
  }

  modal.classList.remove("hidden");
}

async function copyHelpReport() {
  const dict = t();
  const reelName = state.currentReel ? state.currentReel.name : "home";
  const stepName = state.currentReel ? state.currentReel.step : "home";
  const report = [
    `Easy Studio report`,
    `Reel: ${reelName}`,
    `Step: ${stepName}`,
    `Left today: Rs ${Math.round(state.status.left_today_rupees)}`,
    `Disk free: ${state.status.disk_free_gb} GB`,
    `Busy: ${state.status.busy ? "yes" : "no"}`,
  ].join("\n");

  try {
    await navigator.clipboard.writeText(report);
  } catch {
    const ta = document.createElement("textarea");
    ta.value = report;
    document.body.appendChild(ta);
    ta.select();
    document.execCommand("copy");
    ta.remove();
  }
  showToast(dict.copied);
}

document.getElementById("homeBtn").addEventListener("click", () => {
  state.currentReel = null;
  renderAll();
});

document.getElementById("langBtn").addEventListener("click", () => {
  state.lang = state.lang === "hi" ? "en" : "hi";
  document.documentElement.lang = state.lang;
  renderAll();
});

document.getElementById("helpBtn").addEventListener("click", copyHelpReport);

refreshData();
