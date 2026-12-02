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
      tasveeren: "इस रील की तस्वीरें तैयार हैं। अब आप छोटा नमूना बना सकती हैं।",
      chhota: "छोटे नमूने देखकर बताएं कि हर हिस्सा कैसा लगा।",
      bada: "छोटा नमूना मंज़ूर है। अब उच्च गुणवत्ता वाला वीडियो बनाएं और जांचें।",
      final: "आपकी पूरी रील तैयार है।",
    },
    clipTitle: (id) => `हिस्सा ${id}`,
    makeDraft: "छोटा नमूना बनाओ",
    makeFinish: "उच्च गुणवत्ता वाला वीडियो बनाओ",
    makeFinal: "पूरी रील बनाओ",
    btnGood: "अच्छा है",
    btnChange: "बदलना है",
    btnCropLater: "अच्छा, थोड़ा काटकर ठीक",
    badgeApproved: "मंज़ूर",
    badgeChange: "बदलना है",
    openFolder: "वीडियो फ़ोल्डर खोलें",
    whatsappHint: "इसे WhatsApp में खींचकर डालें",
    workingNow: "वीडियो बन रहा है, कृपया थोड़ा इंतज़ार करें।",
    aboutMinutes: (m) => `लगभग ${m} मिनट`,
    moneyAsk: (mins, rupees, left) =>
      `इसमें लगभग ${mins} मिनट लगेंगे, ₹${Math.round(rupees)}। आज बचे: ₹${Math.round(left)}। शुरू करें?`,
    yes: "हाँ",
    no: "नहीं",
    close: "बंद करें",
    queuedMsg: "काम शुरू होने के लिए लग गया है।",
    savedMsg: "आपकी पसंद सहेज ली गई है।",
    folderOpened: "फ़ोल्डर खुल गया।",
    errorMsg: "अभी काम पूरा नहीं हो सका। कृपया सतविक को बताएं।",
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
      tasveeren: "Pictures are ready. You can make a small preview now.",
      chhota: "Watch each small preview and choose if it looks good.",
      bada: "Small preview is approved. Now make and check the high quality video.",
      final: "Your final reel is ready.",
    },
    clipTitle: (id) => `Part ${id}`,
    makeDraft: "Make Small Preview",
    makeFinish: "Make High Quality Video",
    makeFinal: "Make Full Reel",
    btnGood: "Looks Good",
    btnChange: "Needs Change",
    btnCropLater: "Good, Crop Slightly",
    badgeApproved: "Approved",
    badgeChange: "Needs Change",
    openFolder: "Open Video Folder",
    whatsappHint: "Drag this into WhatsApp to share",
    workingNow: "Making your video now, please wait.",
    aboutMinutes: (m) => `About ${m} minutes`,
    moneyAsk: (mins, rupees, left) =>
      `This will take about ${mins} minutes, ₹${Math.round(rupees)}. Left today: ₹${Math.round(left)}. Start?`,
    yes: "Yes",
    no: "No",
    close: "Close",
    queuedMsg: "Added to the queue.",
    savedMsg: "Your choice has been saved.",
    folderOpened: "Folder opened.",
    errorMsg: "Could not complete right now. Please tell Satvik.",
  },
};

const state = {
  lang: "hi",
  reels: [],
  jobs: [],
  status: { left_today_rupees: 0, disk_free_gb: 0, disk_low: false, busy: false },
  currentReel: null,
};

let pollTimer = null;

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
  if (state.currentReel) {
    const jobsRes = await fetchJson(
      `/api/jobs?reel=${encodeURIComponent(state.currentReel.name)}`
    );
    state.jobs = jobsRes.ok ? jobsRes.data : [];
  } else {
    state.jobs = [];
  }
  renderAll();
  schedulePollIfActive();
}

function activeJobForCurrentReel() {
  return state.jobs.find((j) => j.state === "running" || j.state === "queued") || null;
}

function schedulePollIfActive() {
  if (pollTimer) {
    clearTimeout(pollTimer);
    pollTimer = null;
  }
  if (state.currentReel && activeJobForCurrentReel()) {
    pollTimer = setTimeout(refreshData, 3000);
  }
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
      refreshData();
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

async function sendDecision(reelName, artefactId, choice) {
  const dict = t();
  const res = await fetchJson("/api/decision", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      reel: reelName,
      artefact: artefactId,
      choice,
      note: "",
    }),
  });
  if (res.ok && res.data.ok) {
    showToast(dict.savedMsg);
    await refreshData();
  } else {
    showToast(res.data.reason_hi || dict.errorMsg);
  }
}

async function startFinalJob(reelName) {
  const dict = t();
  const res = await fetchJson("/api/final", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ reel: reelName }),
  });
  if (res.ok && res.data.queued) {
    showToast(dict.queuedMsg);
    await refreshData();
  } else {
    showToast(res.data.reason_hi || dict.errorMsg);
  }
}

async function openFinalFolder(reelName) {
  const dict = t();
  const res = await fetchJson("/api/open_folder", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ reel: reelName }),
  });
  if (res.ok) {
    showToast(dict.folderOpened);
  } else {
    showToast(dict.errorMsg);
  }
}

function renderClipReviewList(reel, mode) {
  const dict = t();
  const list = document.createElement("div");
  list.className = "clip-list";

  for (const item of reel.clip_items || []) {
    const isDraft = mode === "draft";
    const ready = isDraft ? item.draft_ready : item.finish_ready;
    if (!ready) continue;

    const artefactId = isDraft ? item.draft_artefact : item.finish_artefact;
    const approved = isDraft ? item.draft_approved : item.finish_approved;
    const decision = isDraft ? item.draft_decision : item.finish_decision;

    const box = document.createElement("div");
    box.className = "clip-box";

    const head = document.createElement("div");
    head.className = "clip-header";

    const label = document.createElement("span");
    label.className = "clip-label";
    label.textContent = dict.clipTitle(item.id);
    head.appendChild(label);

    if (approved) {
      const badge = document.createElement("span");
      badge.className = "badge-ok";
      badge.textContent = dict.badgeApproved;
      head.appendChild(badge);
    } else if (decision === "change") {
      const badge = document.createElement("span");
      badge.className = "badge-change";
      badge.textContent = dict.badgeChange;
      head.appendChild(badge);
    }
    box.appendChild(head);

    const video = document.createElement("video");
    video.className = "clip-video";
    video.controls = true;
    video.src = `/api/clip?reel=${encodeURIComponent(reel.name)}&artefact=${encodeURIComponent(artefactId)}`;
    box.appendChild(video);

    const btns = document.createElement("div");
    btns.className = "clip-buttons";

    const goodBtn = document.createElement("button");
    goodBtn.type = "button";
    goodBtn.className = "btn btn-green";
    goodBtn.textContent = dict.btnGood;
    goodBtn.addEventListener("click", () => sendDecision(reel.name, artefactId, "good"));
    btns.appendChild(goodBtn);

    const changeBtn = document.createElement("button");
    changeBtn.type = "button";
    changeBtn.className = "btn btn-soft";
    changeBtn.textContent = dict.btnChange;
    changeBtn.addEventListener("click", () => sendDecision(reel.name, artefactId, "change"));
    btns.appendChild(changeBtn);

    if (isDraft) {
      const cropBtn = document.createElement("button");
      cropBtn.type = "button";
      cropBtn.className = "btn btn-primary";
      cropBtn.textContent = dict.btnCropLater;
      cropBtn.addEventListener("click", () => sendDecision(reel.name, artefactId, "crop_later"));
      btns.appendChild(cropBtn);
    }

    box.appendChild(btns);
    list.appendChild(box);
  }

  return list;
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

  card.appendChild(heading);
  card.appendChild(desc);

  // Active job progress box
  const activeJob = activeJobForCurrentReel();
  if (activeJob) {
    const pbox = document.createElement("div");
    pbox.className = "progress-box";

    const ptitle = document.createElement("div");
    ptitle.className = "progress-title";
    ptitle.textContent = `${dict.workingNow} ${dict.aboutMinutes(activeJob.expected_minutes || 5)}`;

    const track = document.createElement("div");
    track.className = "progress-track";
    const bar = document.createElement("div");
    bar.className = "progress-bar";
    track.appendChild(bar);

    pbox.appendChild(ptitle);
    pbox.appendChild(track);
    card.appendChild(pbox);
  }

  // Final phone video screen
  if (reel.final_phone_ready) {
    const video = document.createElement("video");
    video.className = "clip-video";
    video.controls = true;
    video.src = `/api/clip?reel=${encodeURIComponent(reel.name)}&artefact=final_phone`;
    card.appendChild(video);

    const openBtn = document.createElement("button");
    openBtn.type = "button";
    openBtn.className = "btn btn-green";
    openBtn.textContent = dict.openFolder;
    openBtn.addEventListener("click", () => openFinalFolder(reel.name));
    card.appendChild(openBtn);

    const hint = document.createElement("div");
    hint.className = "whatsapp-hint";
    hint.textContent = dict.whatsappHint;
    card.appendChild(hint);
  } else if (reel.step === "bada" || reel.step === "final") {
    const finishList = renderClipReviewList(reel, "finish");
    if (finishList.children.length > 0) {
      card.appendChild(finishList);
    }
  } else if (reel.step === "chhota" || reel.step === "tasveeren") {
    const draftList = renderClipReviewList(reel, "draft");
    if (draftList.children.length > 0) {
      card.appendChild(draftList);
    }
  }

  const actions = document.createElement("div");
  actions.className = "step-actions";

  if (!activeJob && reel.step !== "kahani" && !reel.all_2k_approved) {
    const draftBtn = document.createElement("button");
    draftBtn.type = "button";
    draftBtn.className = "btn btn-primary";
    draftBtn.textContent = dict.makeDraft;
    draftBtn.addEventListener("click", () => openMoneyBox(reel, "draft"));
    actions.appendChild(draftBtn);
  }

  if (!activeJob && reel.drafts_approved && !reel.all_2k_approved) {
    const finishBtn = document.createElement("button");
    finishBtn.type = "button";
    finishBtn.className = "btn btn-green";
    finishBtn.textContent = dict.makeFinish;
    finishBtn.addEventListener("click", () => openMoneyBox(reel, "finish"));
    actions.appendChild(finishBtn);
  }

  if (!activeJob && reel.all_2k_approved) {
    const finalBtn = document.createElement("button");
    finalBtn.type = "button";
    finalBtn.className = "btn btn-green";
    finalBtn.textContent = dict.makeFinal;
    finalBtn.addEventListener("click", () => startFinalJob(reel.name));
    actions.appendChild(finalBtn);
  }

  if (actions.children.length > 0) {
    card.appendChild(actions);
  }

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
  state.jobs = [];
  if (pollTimer) {
    clearTimeout(pollTimer);
    pollTimer = null;
  }
  renderAll();
});

document.getElementById("langBtn").addEventListener("click", () => {
  state.lang = state.lang === "hi" ? "en" : "hi";
  document.documentElement.lang = state.lang;
  renderAll();
});

document.getElementById("helpBtn").addEventListener("click", copyHelpReport);

refreshData();
