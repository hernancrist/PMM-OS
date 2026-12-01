// PMM OS setup illustrations. Each scene draws a Claude-like screen (an illustration, not a
// screenshot) and puts one numbered callout on the thing to click. No real user data: the
// account is "You", there are no real chats, names or emails.
// Wording follows README.md (Quick Start, Path A and Path B), claude-ai/README.md and
// .claude/skills/guided-workflow.md (Start question 1 and 2).

var Q1 = 'What are you working on?';
var Q2 = 'In one or two sentences: what is the product, who is it for, and why now?';
var CHOICES = [
  ['Launch a New B2B SaaS Product', true],
  ['Reposition Against a New Competitor', false],
  ['Improve Sales Enablement', false],
  ['Something else', false],
  ["I don't know yet", false]
];

function el(html) { var d = document.createElement('div'); d.innerHTML = html.trim(); return d.firstChild; }

function sidebar(on) {
  function nav(label, cls, id) {
    return '<div class="nav ' + (cls || '') + (on === label ? ' on' : '') + '"' + (id ? ' data-t="' + id + '"' : '') + '><span class="ic"></span>' + label + '</div>';
  }
  return '<div class="side"><div class="brand">Claude</div>' +
    nav('New chat', 'new', 'newchat') + nav('Chats') + nav('Projects') + nav('Plugins', '', 'plugins') + nav('Customize', '', 'customize') +
    '<div class="sec">Recents</div><div class="ph" style="width:70%"></div><div class="ph" style="width:55%"></div><div class="ph" style="width:62%"></div>' +
    '<div class="grow"></div><div class="you"><span class="av">Y</span>You</div></div>';
}

function windowWith(on, main) {
  return '<div class="window"><div class="bar"><i></i><i></i><i></i><span class="url">claude.ai</span></div>' +
    '<div class="app">' + sidebar(on) + '<div class="main">' + main + '</div></div></div>';
}

function composer(text, sendId) {
  return '<div class="composer"><div class="ta' + (text ? ' typed' : '') + '">' + (text || 'How can I help you today?') + '</div>' +
    '<div class="row"><span class="plus"></span><span class="send' + (text ? '' : ' dim') + '"' + (sendId ? ' data-t="' + sendId + '"' : '') + '></span></div></div>';
}

function pluginsPage(extra) {
  return '<div class="page"><h1>Plugins</h1><div class="sub">Add plugins to give Claude new skills and tools.</div>' +
    '<div class="toolbar"><div class="search">Search plugins</div><span class="btn dark" data-t="add">+ Add</span></div>' + (extra || '') + '</div>';
}

function chips(picked) {
  return '<div class="chips">' + CHOICES.map(function (c, i) {
    var cls = 'chip' + (c[1] ? ' rec' : '') + (picked === i + 1 ? ' picked' : '');
    return '<div class="' + cls + '"' + (i === 0 ? ' data-t="choice1"' : '') + '><span class="n">' + (i + 1) + '</span>' + c[0] +
      (c[1] ? '<span class="r">Recommended</span>' : '') + '</div>';
  }).join('') + '</div>';
}

function chatQ1(picked) {
  return '<div class="um">Start PMM OS</div>' +
    '<div class="cm" data-t="q1"><div class="meta">Task 0 · Start · Question 1 of 6</div>' +
    '<div class="q">' + Q1 + '</div>' + chips(picked) +
    '<div class="note">Tap a choice, or type your own words.</div></div>';
}

function boardQ2() {
  return '<div class="board"><div class="bh"><span class="lg"></span>PMM OS <span class="k">BOARD</span></div>' +
    '<div class="card" data-t="board2"><div class="eye"><span>Task 0 · Start · PMM Orchestrator</span>' +
    '<span class="qn">Question 2 of 6<span class="dots"><i class="on"></i><i class="on"></i><i></i><i></i><i></i><i></i></span></span></div>' +
    '<div class="bq">' + Q2 + '</div>' +
    '<div class="ans">Your answer goes here, in your own words.</div>' +
    '<div class="hint">Answer in your Claude chat. This board follows along.</div>' +
    '<div class="done"><span class="ck"></span>Question 1 · What are you working on? · Launch a New B2B SaaS Product</div>' +
    '</div></div>';
}

function panel(inner, title) {
  return '<div class="panel"><div class="ph-bar"><span class="dot"></span>' + (title || 'PMM OS Board') + '<span class="kind">Artifact</span></div>' + inner + '</div>';
}

function term(lines) {
  return '<div class="term"><div class="bar"><i></i><i></i><i></i><span class="tt">Terminal · claude · your-initiatives-folder</span></div>' +
    '<div class="tbody">' + lines + '</div></div>';
}

var SCENES = {
  'step-1-open-plugins': {
    no: 'Step 1', cap: 'Open <b>Plugins</b> in the left sidebar',
    html: windowWith('', '<div class="hello"><h2>How can I help you today?</h2>' + composer('') + '</div>'),
    call: { t: 'plugins', n: 1, at: 'r', tip: 'Not in the sidebar? Look under Settings or Customize', tipAt: 'right' }
  },
  'step-2-add-marketplace': {
    no: 'Step 2', cap: 'Choose <b>Add</b>, then <b>Add marketplace</b>',
    html: windowWith('Plugins', pluginsPage('<div class="empty">Your plugins show here</div>') +
      '<div class="menu"><div class="hi" data-t="addmk">Add marketplace</div><div>Upload plugin</div></div>'),
    call: { t: 'addmk', n: 2, at: 'l' }
  },
  'step-3-add-from-repo': {
    no: 'Step 3', cap: 'Choose <b>Add from a repository</b>',
    html: windowWith('Plugins', pluginsPage('<div class="empty"></div>') + '<div class="shade"></div>' +
      '<div class="dialog"><h3>Add marketplace</h3><p>Add a marketplace to browse its plugins.</p>' +
      '<div class="opt" data-t="fromrepo"><span class="oi"></span><div><b>Add from a repository</b><span>A GitHub repository, for example owner/name</span></div></div>' +
      '<div class="actions"><span class="btn small">Cancel</span></div></div>'),
    call: { t: 'fromrepo', n: 3, at: 'l' }
  },
  'step-4-paste-repo-sync': {
    no: 'Step 4', cap: 'Paste <code>hernancrist/PMM-OS</code> and choose <b>Sync</b>',
    html: windowWith('Plugins', pluginsPage('<div class="empty"></div>') + '<div class="shade"></div>' +
      '<div class="dialog"><h3>Add from a repository</h3><p>Claude pulls the marketplace in from GitHub.</p>' +
      '<div class="label">Repository</div><div class="input" data-t="repo">hernancrist/PMM-OS<span class="cur"></span></div>' +
      '<div class="actions"><span class="btn small">Cancel</span><span class="btn small dark" data-t="sync">Sync</span></div></div>'),
    call: { t: 'sync', n: 4, at: 'r', tip: 'Paste here first', tipFor: 'repo' }
  },
  'step-5-add-pmm-os': {
    no: 'Step 5', cap: 'Click <b>Add</b> on <b>PMM OS</b>',
    html: windowWith('Plugins', pluginsPage(
      '<div class="mk"><span class="ok"></span>Marketplace synced: hernancrist/PMM-OS</div>' +
      '<div class="plug"><span class="logo"></span><div class="txt"><b>PMM OS</b><div>The AI-powered operating system for product marketing.</div></div>' +
      '<span class="pill">Plugin</span><span class="btn dark small" data-t="addpmm">Add</span></div>')),
    call: { t: 'addpmm', n: 5, at: 'l' }
  },
  'step-6-start-pmm-os': {
    no: 'Step 6', cap: 'Open a <b>new chat</b> and type <b>"Start PMM OS"</b>',
    html: windowWith('New chat', '<div class="hello"><h2>How can I help you today?</h2>' + composer('Start PMM OS', 'send') + '</div>'),
    call: { t: 'send', n: 6, at: 'r', tip: 'First: New chat', tipFor: 'newchat' }
  },
  'step-7-board-beside-chat': {
    no: 'Step 7', cap: 'The <b>PMM OS Board</b> opens beside the chat on Question 1 of 6',
    html: windowWith('', '<div class="app" style="height:100%"><div class="chat"><div class="title">Start PMM OS</div><div class="msgs">' + chatQ1(0) + '</div>' +
      '<div class="mini">Reply to Claude…<span class="send dim"></span></div></div>' +
      panel('<div class="shot" data-t="board"><img src="../../docs/images/pmm-os-board.png" alt=""></div>') + '</div>'),
    call: { t: 'board', n: 7, at: 'tl' }
  },
  'step-8-answer': {
    no: 'Step 8', cap: 'Tap a choice (or reply with its number). The board moves to Question 2',
    html: windowWith('', '<div class="app" style="height:100%"><div class="chat"><div class="title">Start PMM OS</div><div class="msgs">' +
      '<div class="um" data-t="reply">1</div>' +
      '<div class="cm"><div class="meta">Task 0 · Start · Question 2 of 6</div>' +
      '<div style="color:#6f6b63;margin-bottom:6px">Got it: launching a new B2B SaaS product.</div>' +
      '<div class="q">' + Q2 + '</div><div class="note">Type your answer, or "I don\'t know yet".</div></div></div>' +
      '<div class="mini">Reply to Claude…<span class="send dim"></span></div></div>' +
      panel(boardQ2()) + '</div>'),
    call: { t: 'reply', n: 8, at: 'l', tip: 'Board updates by itself', tipFor: 'board2', tipAt: 'below' }
  },
  'cc-1-marketplace-add': {
    no: 'Claude Code 1', cap: 'Add the marketplace',
    html: term('<div class="dim">Open Claude Code in the folder where your initiatives will live, then type:</div><br>' +
      '<div class="box"><span class="pr">&gt;</span> <span class="cmd" data-t="cmd">/plugin marketplace add hernancrist/PMM-OS</span><span class="curs"></span></div>' +
      '<div class="dim">Press Enter.</div>'),
    call: { t: 'cmd', n: 1, at: 'tl' }
  },
  'cc-2-install': {
    no: 'Claude Code 2', cap: 'Install the plugin',
    html: term('<div class="dim">Then type:</div><br>' +
      '<div class="box"><span class="pr">&gt;</span> <span class="cmd" data-t="cmd">/plugin install pmm-os@pmm-os</span><span class="curs"></span></div>' +
      '<div class="dim">Press Enter. All 48 agents and 36 commands are now /pmm-os:&lt;command&gt;.</div>'),
    call: { t: 'cmd', n: 2, at: 'tl' }
  },
  'cc-3-guide': {
    no: 'Claude Code 3', cap: 'Start guided mode. Reply with a number',
    html: term('<div class="box" style="min-width:0"><span class="pr">&gt;</span> <span class="cmd" data-t="cmd">/pmm-os:guide</span></div>' +
      '<div data-t="q"><div class="acc">Task 0 · Start · question 1 of 6</div>' +
      '<div class="q">' + Q1 + '</div><br>' +
      CHOICES.map(function (c, i) { return '<div>' + (i + 1) + '. ' + c[0] + (c[1] ? ' <span class="rec">(recommended)</span>' : '') + '</div>'; }).join('') +
      '</div><br><div><span class="pr">&gt;</span> <span class="curs"></span></div>'),
    call: { t: 'q', n: 3, at: 'tl' }
  }
};

var OVERVIEW = [
  ['step-1-open-plugins', 'Open Plugins'],
  ['step-2-add-marketplace', 'Add, then Add marketplace'],
  ['step-3-add-from-repo', 'Add from a repository'],
  ['step-4-paste-repo-sync', 'Paste hernancrist/PMM-OS, Sync'],
  ['step-5-add-pmm-os', 'Click Add on PMM OS'],
  ['step-6-start-pmm-os', 'New chat: "Start PMM OS"'],
  ['step-7-board-beside-chat', 'The board opens beside the chat'],
  ['step-8-answer', 'Tap a choice to answer']
];

function place(call) {
  var frame = document.getElementById('frame').getBoundingClientRect();
  var box = document.getElementById('callouts');
  function rect(id) {
    var r = document.querySelector('[data-t="' + id + '"]').getBoundingClientRect();
    return { x: r.left - frame.left, y: r.top - frame.top, w: r.width, h: r.height };
  }
  var r = rect(call.t), pad = 7;
  var ring = el('<div class="ring"></div>');
  ring.style.left = (r.x - pad) + 'px'; ring.style.top = (r.y - pad) + 'px';
  ring.style.width = (r.w + pad * 2) + 'px'; ring.style.height = (r.h + pad * 2) + 'px';
  box.appendChild(ring);
  var b = el('<div class="badge">' + call.n + '</div>'), s = 48, bx, by;
  if (call.at === 'r') { bx = r.x + r.w + pad + 14; by = r.y + r.h / 2 - s / 2; }
  else if (call.at === 'l') { bx = r.x - pad - 14 - s; by = r.y + r.h / 2 - s / 2; }
  else { bx = r.x - pad - s / 2; by = r.y - pad - s / 2; }
  b.style.left = bx + 'px'; b.style.top = by + 'px';
  box.appendChild(b);
  if (call.tip) {
    var tr = call.tipFor ? rect(call.tipFor) : r;
    var tip = el('<div class="note-tip">' + call.tip + '</div>');
    box.appendChild(tip);
    if (call.tipAt === 'right') {
      tip.style.left = bx + 'px'; tip.style.top = (by - 46) + 'px';
    } else if (call.tipFor && !call.tipAt) {
      tip.style.left = (tr.x + tr.w + 12) + 'px'; tip.style.top = (tr.y + tr.h / 2 - 15) + 'px';
      if (tr.x + tr.w + 12 + tip.offsetWidth > frame.width - 10) { tip.style.left = (tr.x) + 'px'; tip.style.top = (tr.y - 40) + 'px'; }
    } else {
      tip.style.left = Math.max(10, tr.x) + 'px'; tip.style.top = (tr.y + tr.h + pad + 12) + 'px';
    }
  }
}

function render() {
  var name = new URLSearchParams(location.search).get('s') || 'step-1-open-plugins';
  var frame = document.getElementById('frame'), stage = document.getElementById('stage');
  if (name === 'setup-overview') {
    frame.className = 'frame wide';
    document.getElementById('stepno').textContent = '8 steps';
    document.getElementById('cap').innerHTML = 'Add PMM OS to Claude, then say <b>"Start PMM OS"</b>';
    stage.innerHTML = '<div class="ov">' + OVERVIEW.map(function (o, i) {
      return '<div class="cell"><img class="thumb" src="../../docs/images/setup/' + o[0] + '.png" alt="">' +
        '<div class="lbl"><span class="n">' + (i + 1) + '</span>' + o[1] + '</div>' +
        (i % 4 !== 3 ? '<div class="arrow">→</div>' : '') + '</div>';
    }).join('') + '</div>';
    return;
  }
  var sc = SCENES[name];
  document.getElementById('stepno').textContent = sc.no;
  document.getElementById('cap').innerHTML = sc.cap;
  stage.innerHTML = sc.html;
  var imgs = Array.prototype.slice.call(document.images);
  Promise.all(imgs.map(function (i) { return i.complete ? 0 : new Promise(function (ok) { i.onload = i.onerror = ok; }); }))
    .then(function () { place(sc.call); document.body.setAttribute('data-ready', '1'); });
}

window.SCENE_NAMES = Object.keys(SCENES);
render();
if (!document.body.hasAttribute('data-ready')) {
  // overview and scenes without images
  setTimeout(function () { document.body.setAttribute('data-ready', '1'); }, 0);
}
