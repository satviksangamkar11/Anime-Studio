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
    steps: {
      kahani: "कहानी",
      tasveeren: "तस्वीरें",
      chhota: "छोटा वीडियो",
      bada: "बड़ा वीडियो",
      final: "तैयार",
    },
    stepHelp: {
      kahani: "कहानी और उसके हिस्सों को पढ़ें और जांचें।",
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
    workingNow: "काम चल रहा है, कृपया थोड़ा इंतज़ार करें।",
    storyWorking: "आपकी कहानी तैयार हो रही है, कृपया थोड़ा इंतज़ार करें।",
    aboutMinutes: (m) => `लगभग ${m} मिनट`,
    moneyAsk: (mins, rupees, left) =>
      `इसमें लगभग ${mins} मिनट लगेंगे, ₹${Math.round(rupees)}। आज बचे: ₹${Math.round(left)}। शुरू करें?`,
    yes: "हाँ",
    no: "नहीं",
    close: "बंद करें",
    next: "आगे बढ़ें",
    back: "पीछे जाएं",
    queuedMsg: "काम शुरू होने के लिए लग गया है।",
    savedMsg: "आपकी पसंद सहेज ली गई है।",
    folderOpened: "फ़ोल्डर खुल गया।",
    errorMsg: "अभी काम पूरा नहीं हो सका। कृपया सतविक को बताएं।",
    changeTitle: "क्या बदलना है?",
    wordsPlaceholder: "अपने शब्दों में लिखें, Hinglish चलेगा",
    sendChange: "आगे बढ़ें",
    thinking: "सोच रहे हैं...",
    needsOwner: "यह सतविक से पूछना होगा",
    ownerPinLabel: "मालिक का PIN",
    ownerPinOk: "ठीक",
    pinGranted: "एक अतिरिक्त मौका मिल गया।",
    cropTitle: "काटने के बाद ऐसा दिखेगा",
    cropGood: "अच्छा",
    cropChange: "बदलना",
    wizardTitle1: "कहानी चुनें या लिखें",
    wizardWritePlaceholder: "अपनी कहानी लिखें (Hinglish चलेगा)",
    wizardNeedStory: "कृपया कोई कहानी चुनें या लिखें।",
    wizardTitle2: "पात्र चुनें",
    wizardNeedChars: "कृपया कम से कम एक पात्र चुनें।",
    wizardTitle3: "संगीत का भाव चुनें",
    wizardNeedMood: "कृपया संगीत का भाव चुनें।",
    wizardCreateBtn: "कहानी बनाओ",
    loginOpenBtn: "लॉग इन करें",
    loginRecheckBtn: "फिर से जाँचें",
    loginHelpLine: "अगर कोड या पासवर्ड चाहिए जो आपके पास नहीं है: सतविक को बताओ",
    loginDefaultMsg: "लॉग आउट हो गया है। नीचे बटन दबाकर लॉग इन करें।",
    loginOpenedToast: "लॉग इन पेज खुल गया है।",
    loginStillOut: "अभी लॉग इन पूरा नहीं हुआ है।",
    loginResumed: "लॉग इन हो गया, काम फिर शुरू हो रहा है।",
    chips: [
      { key: "face_wrong", label: "चेहरा अलग है" },
      { key: "missing", label: "कोई ग़ायब है" },
      { key: "too_dark", label: "बहुत अंधेरा" },
      { key: "wrong_place", label: "ग़लत जगह" },
      { key: "other", label: "कुछ और" },
    ],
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
    steps: {
      kahani: "Story",
      tasveeren: "Pictures",
      chhota: "Small Video",
      bada: "Big Video",
      final: "Ready",
    },
    stepHelp: {
      kahani: "Read the story and check the parts.",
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
    workingNow: "Working now, please wait.",
    storyWorking: "Writing your story now, please wait.",
    aboutMinutes: (m) => `About ${m} minutes`,
    moneyAsk: (mins, rupees, left) =>
      `This will take about ${mins} minutes, ₹${Math.round(rupees)}. Left today: ₹${Math.round(left)}. Start?`,
    yes: "Yes",
    no: "No",
    close: "Close",
    next: "Next",
    back: "Back",
    queuedMsg: "Added to the queue.",
    savedMsg: "Your choice has been saved.",
    folderOpened: "Folder opened.",
    errorMsg: "Could not complete right now. Please tell Satvik.",
    changeTitle: "What should we change?",
    wordsPlaceholder: "Write in your own words (Hinglish is fine)",
    sendChange: "Continue",
    thinking: "Thinking...",
    needsOwner: "Please ask Satvik about this",
    ownerPinLabel: "Owner PIN",
    ownerPinOk: "OK",
    pinGranted: "One extra try granted.",
    cropTitle: "Preview after crop",
    cropGood: "Good",
    cropChange: "Change",
    wizardTitle1: "Pick or write a story",
    wizardWritePlaceholder: "Write your story (Hinglish is fine)",
    wizardNeedStory: "Please pick a story or write one.",
    wizardTitle2: "Choose characters",
    wizardNeedChars: "Please pick at least one character.",
    wizardTitle3: "Choose music mood",
    wizardNeedMood: "Please choose a music mood.",
    wizardCreateBtn: "Make Story",
    loginOpenBtn: "Sign In",
    loginRecheckBtn: "Check Again",
    loginHelpLine: "If you need a code or password you don't have: Tell Satvik",
    loginDefaultMsg: "Signed out. Press the button below to sign in.",
    loginOpenedToast: "Sign-in page opened.",
    loginStillOut: "Still signed out. Please sign in and try again.",
    loginResumed: "Signed in! Resuming work now.",
    chips: [
      { key: "face_wrong", label: "Face looks different" },
      { key: "missing", label: "Someone is missing" },
      { key: "too_dark", label: "Too dark" },
      { key: "wrong_place", label: "Wrong place" },
      { key: "other", label: "Something else" },
    ],
  },
};

const state = {
  lang: "hi",
  reels: [],
  allJobs: [],
  jobs: [],
  status: { left_today_rupees: 0, disk_free_gb: 0, disk_low: false, busy: false },
  currentReel: null,
  wizard: null,
  templates: [],
  moods: [],
  library: [],
};

let pollTimer = null;
let loginPollTimer = null;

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
  return { ok: res.ok, status: res.status, data };
}

async function refreshData() {
  const [reelsRes, statusRes, allJobsRes] = await Promise.all([
    fetchJson("/api/reels"),
    fetchJson("/api/status"),
    fetchJson("/api/jobs"),
  ]);
  if (reelsRes.ok) state.reels = reelsRes.data;
  if (statusRes.ok) state.status = statusRes.data;
  if (allJobsRes.ok) state.allJobs = allJobsRes.data;

  if (state.currentReel) {
    state.currentReel =
      state.reels.find((r) => r.name === state.currentReel.name) || null;
  }
  if (state.currentReel) {
    state.jobs = state.allJobs.filter((j) => j.reel === state.currentReel.name);
  } else {
    state.jobs = [];
  }

  renderAll();
  renderLoginOverlay();
  schedulePollIfActive();
  scheduleLoginPoll();
}

function activeJobForCurrentReel() {
  return state.jobs.find((j) => j.state === "running" || j.state === "queued") || null;
}

function waitingLoginJob() {
  return state.allJobs.find((j) => j.state === "waiting_login") || null;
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

function scheduleLoginPoll() {
  if (loginPollTimer) {
    clearTimeout(loginPollTimer);
    loginPollTimer = null;
  }
  const wj = waitingLoginJob();
  if (!wj) return;

  loginPollTimer = setTimeout(async () => {
    const res = await fetchJson("/api/logins");
    if (res.ok && wj.account && res.data[wj.account] && res.data[wj.account].logged_in) {
      await fetchJson("/api/login_recheck", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({}),
      });
      await refreshData();
      return;
    }
    scheduleLoginPoll();
  }, 10000);
}

function renderLoginOverlay() {
  const dict = t();
  const overlay = document.getElementById("loginOverlay");
  const card = document.getElementById("loginCard");
  const wj = waitingLoginJob();

  if (!wj) {
    overlay.classList.add("hidden");
    card.innerHTML = "";
    return;
  }

  card.innerHTML = "";
  const msg = document.createElement("p");
  msg.className = "modal-text";
  msg.textContent = wj.message_hi || dict.loginDefaultMsg;

  const actions = document.createElement("div");
  actions.className = "modal-actions";

  const openBtn = document.createElement("button");
  openBtn.type = "button";
  openBtn.className = "btn btn-primary";
  openBtn.textContent = dict.loginOpenBtn;
  openBtn.addEventListener("click", async () => {
    const res = await fetchJson("/api/login_open", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ account: wj.account || "claude" }),
    });
    if (res.ok) {
      showToast(dict.loginOpenedToast);
    } else {
      showToast(dict.errorMsg);
    }
  });

  const recheckBtn = document.createElement("button");
  recheckBtn.type = "button";
  recheckBtn.className = "btn btn-green";
  recheckBtn.textContent = dict.loginRecheckBtn;
  recheckBtn.addEventListener("click", async () => {
    const res = await fetchJson("/api/login_recheck", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({}),
    });
    if (res.ok && Array.isArray(res.data.resumed) && res.data.resumed.length > 0) {
      showToast(dict.loginResumed);
    } else {
      showToast(dict.loginStillOut);
    }
    await refreshData();
  });

  actions.appendChild(openBtn);
  actions.appendChild(recheckBtn);

  const helpRow = document.createElement("div");
  helpRow.className = "login-help-row";

  const helpText = document.createElement("p");
  helpText.className = "login-help-text";
  helpText.textContent = dict.loginHelpLine;

  const tellBtn = document.createElement("button");
  tellBtn.type = "button";
  tellBtn.className = "btn btn-help";
  tellBtn.textContent = dict.tellSatvik;
  tellBtn.addEventListener("click", copyHelpReport);

  helpRow.appendChild(helpText);
  helpRow.appendChild(tellBtn);

  card.appendChild(msg);
  card.appendChild(actions);
  card.appendChild(helpRow);
  overlay.classList.remove("hidden");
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

  if (state.wizard) {
    homeBtn.classList.remove("hidden");
    titleBar.textContent = dict.newReel;
    pillsWrap.classList.remove("hidden");
    pillsWrap.querySelectorAll(".pill").forEach((pill) => {
      const key = pill.dataset.step;
      pill.textContent = dict.steps[key];
      pill.classList.toggle("active", key === "kahani");
    });
  } else if (state.currentReel) {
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

async function openNewReelWizard() {
  const dict = t();
  const [tplRes, libRes] = await Promise.all([
    fetchJson("/api/templates"),
    fetchJson("/api/library"),
  ]);
  if (!tplRes.ok || !libRes.ok) {
    showToast(dict.errorMsg);
    return;
  }
  state.templates = tplRes.data.templates || [];
  state.moods = tplRes.data.moods || [];
  state.library = libRes.data || [];
  state.currentReel = null;
  state.wizard = {
    screen: 1,
    template: "",
    text: "",
    characters: [],
    music_mood: state.moods.length > 0 ? state.moods[0].key : "",
  };
  renderAll();
}

function renderWizard(main) {
  const dict = t();
  const wiz = state.wizard;
  const card = document.createElement("section");
  card.className = "step-card";

  if (wiz.screen === 1) {
    const h = document.createElement("h1");
    h.textContent = dict.wizardTitle1;
    card.appendChild(h);

    const grid = document.createElement("div");
    grid.className = "template-grid";
    for (const tpl of state.templates) {
      const b = document.createElement("button");
      b.type = "button";
      b.className = "template-card" + (wiz.template === tpl.key ? " selected" : "");
      b.textContent = tpl.label_hi;
      b.addEventListener("click", () => {
        wiz.template = tpl.key;
        if (!wiz.text.trim()) {
          wiz.text = tpl.seed_text || "";
        }
        renderAll();
      });
      grid.appendChild(b);
    }
    card.appendChild(grid);

    const ta = document.createElement("textarea");
    ta.className = "story-textarea";
    ta.placeholder = dict.wizardWritePlaceholder;
    ta.value = wiz.text;
    ta.addEventListener("input", () => {
      wiz.text = ta.value;
    });
    card.appendChild(ta);

    const acts = document.createElement("div");
    acts.className = "step-actions";
    const nextBtn = document.createElement("button");
    nextBtn.type = "button";
    nextBtn.className = "btn btn-primary";
    nextBtn.textContent = dict.next;
    nextBtn.addEventListener("click", () => {
      if (!wiz.template && !wiz.text.trim()) {
        showToast(dict.wizardNeedStory);
        return;
      }
      wiz.screen = 2;
      renderAll();
    });
    acts.appendChild(nextBtn);
    card.appendChild(acts);
  } else if (wiz.screen === 2) {
    const h = document.createElement("h1");
    h.textContent = dict.wizardTitle2;
    card.appendChild(h);

    const grid = document.createElement("div");
    grid.className = "char-grid";
    for (const ch of state.library) {
      const isSelected = wiz.characters.includes(ch.key);
      const tile = document.createElement("button");
      tile.type = "button";
      tile.className = "char-tile" + (isSelected ? " selected" : "");
      tile.addEventListener("click", () => {
        if (wiz.characters.includes(ch.key)) {
          wiz.characters = wiz.characters.filter((k) => k !== ch.key);
        } else {
          wiz.characters.push(ch.key);
        }
        renderAll();
      });

      const img = document.createElement("img");
      img.src = ch.picture;
      img.alt = ch.label_hi;
      tile.appendChild(img);

      if (isSelected) {
        const tick = document.createElement("span");
        tick.className = "char-tick";
        tick.textContent = "✓";
        tile.appendChild(tick);
      }

      const lbl = document.createElement("div");
      lbl.className = "char-tile-label";
      lbl.textContent = ch.label_hi;
      tile.appendChild(lbl);

      grid.appendChild(tile);
    }
    card.appendChild(grid);

    const acts = document.createElement("div");
    acts.className = "step-actions";

    const backBtn = document.createElement("button");
    backBtn.type = "button";
    backBtn.className = "btn btn-soft";
    backBtn.textContent = dict.back;
    backBtn.addEventListener("click", () => {
      wiz.screen = 1;
      renderAll();
    });

    const nextBtn = document.createElement("button");
    nextBtn.type = "button";
    nextBtn.className = "btn btn-primary";
    nextBtn.textContent = dict.next;
    nextBtn.addEventListener("click", () => {
      if (wiz.characters.length === 0) {
        showToast(dict.wizardNeedChars);
        return;
      }
      wiz.screen = 3;
      renderAll();
    });

    acts.appendChild(backBtn);
    acts.appendChild(nextBtn);
    card.appendChild(acts);
  } else {
    const h = document.createElement("h1");
    h.textContent = dict.wizardTitle3;
    card.appendChild(h);

    const grid = document.createElement("div");
    grid.className = "mood-grid";
    for (const m of state.moods) {
      const b = document.createElement("button");
      b.type = "button";
      b.className = "mood-btn" + (wiz.music_mood === m.key ? " selected" : "");
      b.textContent = m.label_hi;
      b.addEventListener("click", () => {
        wiz.music_mood = m.key;
        renderAll();
      });
      grid.appendChild(b);
    }
    card.appendChild(grid);

    const acts = document.createElement("div");
    acts.className = "step-actions";

    const backBtn = document.createElement("button");
    backBtn.type = "button";
    backBtn.className = "btn btn-soft";
    backBtn.textContent = dict.back;
    backBtn.addEventListener("click", () => {
      wiz.screen = 2;
      renderAll();
    });

    const createBtn = document.createElement("button");
    createBtn.type = "button";
    createBtn.className = "btn btn-green";
    createBtn.textContent = dict.wizardCreateBtn;
    createBtn.addEventListener("click", async () => {
      if (!wiz.music_mood) {
        showToast(dict.wizardNeedMood);
        return;
      }
      const res = await fetchJson("/api/new_reel", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          template: wiz.template,
          text: wiz.text,
          characters: wiz.characters,
          music_mood: wiz.music_mood,
        }),
      });
      if (res.ok && res.data.ok) {
        const newName = res.data.reel;
        state.wizard = null;
        showToast(dict.queuedMsg);
        await refreshData();
        state.currentReel = state.reels.find((r) => r.name === newName) || null;
        await refreshData();
      } else {
        showToast(res.data.reason_hi || dict.errorMsg);
      }
    });

    acts.appendChild(backBtn);
    acts.appendChild(createBtn);
    card.appendChild(acts);
  }

  main.appendChild(card);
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
      state.wizard = null;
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
  newCard.addEventListener("click", openNewReelWizard);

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

function closeChangeModal() {
  document.getElementById("changeModal").classList.add("hidden");
  document.getElementById("changeCard").innerHTML = "";
}

function renderNeedsOwnerInModal(reelName, clipId, redoStage) {
  const dict = t();
  const card = document.getElementById("changeCard");
  card.innerHTML = "";

  const line = document.createElement("div");
  line.className = "owner-line";
  line.textContent = dict.needsOwner;

  const pinBox = document.createElement("div");
  pinBox.className = "pin-box hidden";

  const pinInput = document.createElement("input");
  pinInput.type = "password";
  pinInput.className = "pin-input";
  pinInput.placeholder = dict.ownerPinLabel;

  const pinBtn = document.createElement("button");
  pinBtn.type = "button";
  pinBtn.className = "btn btn-primary";
  pinBtn.textContent = dict.ownerPinOk;
  pinBtn.addEventListener("click", async () => {
    const res = await fetchJson("/api/owner_ok", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        reel: reelName,
        clip: clipId,
        stage: redoStage || "draft",
        pin: pinInput.value,
      }),
    });
    if (res.ok && res.data.ok) {
      showToast(dict.pinGranted);
      closeChangeModal();
      refreshData();
    } else {
      showToast(res.data.reason_hi || dict.errorMsg);
    }
  });

  pinBox.appendChild(pinInput);
  pinBox.appendChild(pinBtn);

  let pressTimer = null;
  const startPress = () => {
    pressTimer = setTimeout(() => {
      pinBox.classList.remove("hidden");
      pinInput.focus();
    }, 2000);
  };
  const cancelPress = () => {
    if (pressTimer) {
      clearTimeout(pressTimer);
      pressTimer = null;
    }
  };
  line.addEventListener("pointerdown", startPress);
  line.addEventListener("pointerup", cancelPress);
  line.addEventListener("pointerleave", cancelPress);
  line.addEventListener("pointercancel", cancelPress);

  const actions = document.createElement("div");
  actions.className = "modal-actions";

  const tellBtn = document.createElement("button");
  tellBtn.type = "button";
  tellBtn.className = "btn btn-help";
  tellBtn.textContent = dict.tellSatvik;
  tellBtn.addEventListener("click", copyHelpReport);

  const closeBtn = document.createElement("button");
  closeBtn.type = "button";
  closeBtn.className = "btn btn-soft";
  closeBtn.textContent = dict.close;
  closeBtn.addEventListener("click", closeChangeModal);

  actions.appendChild(tellBtn);
  actions.appendChild(closeBtn);

  card.appendChild(line);
  card.appendChild(actions);
  card.appendChild(pinBox);
}

function renderThinkingInModal() {
  const dict = t();
  const card = document.getElementById("changeCard");
  card.innerHTML = "";
  const title = document.createElement("div");
  title.className = "progress-title";
  title.textContent = dict.thinking;
  const track = document.createElement("div");
  track.className = "progress-track";
  const bar = document.createElement("div");
  bar.className = "progress-bar";
  track.appendChild(bar);
  card.appendChild(title);
  card.appendChild(track);
}

function openChangeSheet(reelName, artefactId, clipId, redoStage) {
  const dict = t();
  const modal = document.getElementById("changeModal");
  const card = document.getElementById("changeCard");
  card.innerHTML = "";

  const heading = document.createElement("p");
  heading.className = "modal-text";
  heading.textContent = dict.changeTitle;
  card.appendChild(heading);

  let selectedChip = "other";
  const grid = document.createElement("div");
  grid.className = "chip-grid";
  const buttons = [];

  for (const ch of dict.chips) {
    const b = document.createElement("button");
    b.type = "button";
    b.className = "chip-btn";
    b.textContent = ch.label;
    b.addEventListener("click", () => {
      selectedChip = ch.key;
      buttons.forEach((btn) => btn.classList.remove("selected"));
      b.classList.add("selected");
    });
    buttons.push(b);
    grid.appendChild(b);
  }
  card.appendChild(grid);

  const input = document.createElement("input");
  input.type = "text";
  input.className = "words-input";
  input.placeholder = dict.wordsPlaceholder;
  card.appendChild(input);

  const actions = document.createElement("div");
  actions.className = "modal-actions";

  const goBtn = document.createElement("button");
  goBtn.type = "button";
  goBtn.className = "btn btn-primary";
  goBtn.textContent = dict.sendChange;
  goBtn.addEventListener("click", async () => {
    renderThinkingInModal();
    const res = await fetchJson("/api/change", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        reel: reelName,
        artefact: artefactId,
        chip: selectedChip,
        words: input.value,
      }),
    });
    if (!res.ok || !res.data.proposal) {
      renderNeedsOwnerInModal(reelName, clipId, redoStage);
      return;
    }
    const prop = res.data.proposal;
    if (prop.state === "needs_owner" || !prop.result) {
      renderNeedsOwnerInModal(reelName, clipId, redoStage);
      return;
    }

    card.innerHTML = "";
    const msg = document.createElement("p");
    msg.className = "modal-text";
    msg.textContent = prop.result.sentence_hi;

    const costEl = document.createElement("p");
    costEl.className = "modal-sub";
    costEl.textContent = prop.cost_hi || "";

    const propActs = document.createElement("div");
    propActs.className = "modal-actions";

    const yesBtn = document.createElement("button");
    yesBtn.type = "button";
    yesBtn.className = "btn btn-green";
    yesBtn.textContent = dict.yes;
    yesBtn.addEventListener("click", async () => {
      await fetchJson("/api/proposal_decision", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ id: prop.id, choice: "yes" }),
      });
      closeChangeModal();
      showToast(dict.savedMsg);
      refreshData();
    });

    const noBtn = document.createElement("button");
    noBtn.type = "button";
    noBtn.className = "btn btn-soft";
    noBtn.textContent = dict.no;
    noBtn.addEventListener("click", async () => {
      await fetchJson("/api/proposal_decision", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ id: prop.id, choice: "no" }),
      });
      closeChangeModal();
      refreshData();
    });

    propActs.appendChild(yesBtn);
    propActs.appendChild(noBtn);
    card.appendChild(msg);
    card.appendChild(costEl);
    card.appendChild(propActs);
  });

  const cancelBtn = document.createElement("button");
  cancelBtn.type = "button";
  cancelBtn.className = "btn btn-soft";
  cancelBtn.textContent = dict.close;
  cancelBtn.addEventListener("click", closeChangeModal);

  actions.appendChild(goBtn);
  actions.appendChild(cancelBtn);
  card.appendChild(actions);
  modal.classList.remove("hidden");
}

async function openCropSheet(reelName, clipId) {
  const dict = t();
  const modal = document.getElementById("changeModal");
  const card = document.getElementById("changeCard");
  modal.classList.remove("hidden");
  renderThinkingInModal();

  const res = await fetchJson("/api/crop_propose", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ reel: reelName, clip: clipId }),
  });
  if (!res.ok || !res.data.proposal || res.data.proposal.state === "needs_owner") {
    renderNeedsOwnerInModal(reelName, clipId, "draft");
    return;
  }

  const prop = res.data.proposal;
  card.innerHTML = "";

  const heading = document.createElement("p");
  heading.className = "modal-text";
  heading.textContent = dict.cropTitle;
  card.appendChild(heading);

  const row = document.createElement("div");
  row.className = "crop-preview-row";
  for (let i = 0; i < 3; i++) {
    const img = document.createElement("img");
    img.className = "crop-preview-img";
    img.src = `/api/crop_preview?reel=${encodeURIComponent(reelName)}&clip=${encodeURIComponent(clipId)}&i=${i}&t=${Date.now()}`;
    img.alt = `${clipId} ${i + 1}`;
    row.appendChild(img);
  }
  card.appendChild(row);

  const actions = document.createElement("div");
  actions.className = "modal-actions";

  const okBtn = document.createElement("button");
  okBtn.type = "button";
  okBtn.className = "btn btn-green";
  okBtn.textContent = dict.cropGood;
  okBtn.addEventListener("click", async () => {
    await fetchJson("/api/proposal_decision", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ id: prop.id, choice: "yes" }),
    });
    closeChangeModal();
    showToast(dict.savedMsg);
    refreshData();
  });

  const rejBtn = document.createElement("button");
  rejBtn.type = "button";
  rejBtn.className = "btn btn-soft";
  rejBtn.textContent = dict.cropChange;
  rejBtn.addEventListener("click", async () => {
    const dRes = await fetchJson("/api/proposal_decision", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ id: prop.id, choice: "no" }),
    });
    if (dRes.ok && dRes.data.proposal && dRes.data.proposal.state === "needs_owner") {
      renderNeedsOwnerInModal(reelName, clipId, "draft");
    } else {
      closeChangeModal();
      refreshData();
    }
  });

  actions.appendChild(okBtn);
  actions.appendChild(rejBtn);
  card.appendChild(actions);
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

function renderStoryStepBody(card, reel, activeJob) {
  const dict = t();
  const sv = reel.story_view || {};

  if (activeJob) {
    return;
  }

  if (sv.script_text) {
    const sbox = document.createElement("div");
    sbox.className = "script-box";
    sbox.textContent = sv.script_text;
    card.appendChild(sbox);
  }

  const clipLines = sv.clip_lines_hi || [];
  const stillsMap = sv.stills || {};
  const list = document.createElement("div");
  list.className = "clip-list";

  (reel.clips || []).forEach((cid, idx) => {
    const lineText = clipLines[idx] || "";
    const stills = stillsMap[cid] || [];
    if (!lineText && stills.length === 0) return;

    const box = document.createElement("div");
    box.className = "clip-box";

    const lbl = document.createElement("div");
    lbl.className = "clip-label";
    lbl.textContent = dict.clipTitle(cid);
    box.appendChild(lbl);

    if (lineText) {
      const p = document.createElement("p");
      p.className = "story-clip-line";
      p.textContent = lineText;
      box.appendChild(p);
    }

    if (stills.length > 0) {
      const row = document.createElement("div");
      row.className = "still-row";
      for (const i of stills) {
        const img = document.createElement("img");
        img.className = "still-img";
        img.src = `/api/still?reel=${encodeURIComponent(reel.name)}&clip=${encodeURIComponent(cid)}&i=${i}`;
        img.alt = `${dict.clipTitle(cid)} ${i + 1}`;
        row.appendChild(img);
      }
      box.appendChild(row);
    }
    list.appendChild(box);
  });

  if (list.children.length > 0) {
    card.appendChild(list);
  }

  const btns = document.createElement("div");
  btns.className = "step-actions";

  const goodBtn = document.createElement("button");
  goodBtn.type = "button";
  goodBtn.className = "btn btn-green";
  goodBtn.textContent = dict.btnGood;
  goodBtn.addEventListener("click", () => sendDecision(reel.name, "script", "good"));

  const changeBtn = document.createElement("button");
  changeBtn.type = "button";
  changeBtn.className = "btn btn-soft";
  changeBtn.textContent = dict.btnChange;
  changeBtn.addEventListener("click", () =>
    openChangeSheet(reel.name, "draft_A", "A", "draft")
  );

  btns.appendChild(goodBtn);
  btns.appendChild(changeBtn);
  card.appendChild(btns);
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
    const checksData = isDraft ? item.draft_checks : item.finish_checks;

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

    if (checksData && checksData.status === "warn" && Array.isArray(checksData.items) && checksData.items.length > 0) {
      const warnLine = document.createElement("div");
      warnLine.className = "check-warn-line";
      warnLine.textContent = checksData.items.map((x) => x.msg_hi).join(" • ");
      box.appendChild(warnLine);
    }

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
    changeBtn.addEventListener("click", () =>
      openChangeSheet(reel.name, artefactId, item.id, isDraft ? "draft" : "finish")
    );
    btns.appendChild(changeBtn);

    if (isDraft) {
      const cropBtn = document.createElement("button");
      cropBtn.type = "button";
      cropBtn.className = "btn btn-primary";
      cropBtn.textContent = dict.btnCropLater;
      cropBtn.addEventListener("click", async () => {
        await sendDecision(reel.name, artefactId, "crop_later");
        openCropSheet(reel.name, item.id);
      });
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

  const activeJob = activeJobForCurrentReel();
  if (activeJob) {
    const pbox = document.createElement("div");
    pbox.className = "progress-box";

    const ptitle = document.createElement("div");
    ptitle.className = "progress-title";
    const baseMsg = activeJob.kind === "story" ? dict.storyWorking : dict.workingNow;
    ptitle.textContent = `${baseMsg} ${dict.aboutMinutes(activeJob.expected_minutes || 2)}`;

    const track = document.createElement("div");
    track.className = "progress-track";
    const bar = document.createElement("div");
    bar.className = "progress-bar";
    track.appendChild(bar);

    pbox.appendChild(ptitle);
    pbox.appendChild(track);
    card.appendChild(pbox);
  }

  if (reel.step === "kahani") {
    renderStoryStepBody(card, reel, activeJob);
  } else if (reel.final_phone_ready) {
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
  if (state.wizard) {
    renderWizard(main);
  } else if (state.currentReel) {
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
  const wj = waitingLoginJob();
  const report = [
    `Easy Studio report`,
    `Reel: ${reelName}`,
    `Step: ${stepName}`,
    `Left today: Rs ${Math.round(state.status.left_today_rupees)}`,
    `Disk free: ${state.status.disk_free_gb} GB`,
    `Busy: ${state.status.busy ? "yes" : "no"}`,
    `Login wait: ${wj ? wj.account : "none"}`,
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
  state.wizard = null;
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
  renderLoginOverlay();
});

document.getElementById("helpBtn").addEventListener("click", copyHelpReport);

refreshData();
