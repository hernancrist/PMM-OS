// PMM OS setup illustrations. Each scene draws a Claude-like screen (an illustration, not a
// screenshot) and puts one numbered callout on the thing to click. No real user data: the
// account is "You", there are no real chats, names or emails.
// The gpt-* scenes draw a ChatGPT-like screen the same way, for Path D (the ChatGPT plugin).
// Wording follows README.md (Quick Start, Path A, Path B and Path D), chatgpt/README.md, claude-ai/README.md and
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

function boardQ2(host) {
  return '<div class="board"><div class="bh"><span class="lg"></span>PMM OS <span class="k">BOARD</span></div>' +
    '<div class="card" data-t="board2"><div class="eye"><span>Task 0 · Start · PMM Orchestrator</span>' +
    '<span class="qn">Question 2 of 6<span class="dots"><i class="on"></i><i class="on"></i><i></i><i></i><i></i><i></i></span></span></div>' +
    '<div class="bq">' + Q2 + '</div>' +
    '<div class="ans">Your answer goes here, in your own words.</div>' +
    '<div class="hint">Answer in your ' + (host || 'Claude') + ' chat. This board follows along.</div>' +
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

function gptSide(on) {
  function nav(label, id) {
    return '<div class="nav' + (on === label ? ' on' : '') + '"' + (id ? ' data-t="' + id + '"' : '') + '><span class="ic"></span>' + label + '</div>';
  }
  return '<div class="side"><div class="brand">ChatGPT</div>' +
    nav('New chat', 'newchat') + nav('Search chats') + nav('Library') + nav('Plugins', 'plugins') + nav('Projects') +
    '<div class="sec">Chats</div><div class="ph" style="width:70%"></div><div class="ph" style="width:55%"></div><div class="ph" style="width:62%"></div>' +
    '<div class="grow"></div><div class="you"><span class="av">Y</span>You</div></div>';
}

function gptWindow(on, main, url) {
  return '<div class="window gpt"><div class="bar"><i></i><i></i><i></i><span class="url">' + (url || 'chatgpt.com') + '</span></div>' +
    '<div class="app">' + gptSide(on) + '<div class="main">' + main + '</div></div></div>';
}

function gptComposer(text, sendId) {
  return '<div class="composer"><div class="ta' + (text ? ' typed' : '') + '">' + (text || 'Ask anything') + '</div>' +
    '<div class="row"><span class="plus"></span><span class="send' + (text ? '' : ' dim') + '"' + (sendId ? ' data-t="' + sendId + '"' : '') + '></span></div></div>';
}

function gptPlugins(extra) {
  return '<div class="page"><h1>Plugins</h1><div class="sub">Plugins add skills, apps and tools to ChatGPT.</div>' +
    '<div class="tabs"><span class="on">Plugins</span><span>Skills</span></div>' +
    '<div class="toolbar"><div class="search">Search plugins</div><span class="btn dark" data-t="add">+ Add</span></div>' + (extra || '') + '</div>';
}

function numbered() {
  return '<ol class="nums">' + CHOICES.map(function (c) {
    return '<li>' + c[0] + (c[1] ? ' <span class="r">Recommended</span>' : '') + '</li>';
  }).join('') + '</ol>';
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
    no: 'Step 4', cap: 'Paste <code>johnedelatorre/pmm-os</code> and choose <b>Sync</b>',
    html: windowWith('Plugins', pluginsPage('<div class="empty"></div>') + '<div class="shade"></div>' +
      '<div class="dialog"><h3>Add from a repository</h3><p>Claude pulls the marketplace in from GitHub.</p>' +
      '<div class="label">Repository</div><div class="input" data-t="repo">johnedelatorre/pmm-os<span class="cur"></span></div>' +
      '<div class="actions"><span class="btn small">Cancel</span><span class="btn small dark" data-t="sync">Sync</span></div></div>'),
    call: { t: 'sync', n: 4, at: 'r', tip: 'Paste here first', tipFor: 'repo' }
  },
  'step-5-add-pmm-os': {
    no: 'Step 5', cap: 'Click <b>Add</b> on <b>PMM OS</b>',
    html: windowWith('Plugins', pluginsPage(
      '<div class="mk"><span class="ok"></span>Marketplace synced: johnedelatorre/pmm-os</div>' +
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
  'gpt-1-download-plugin': {
    no: 'Step 1', cap: 'Download <b>pmm-os-chatgpt-plugin.zip</b> from GitHub',
    html: '<div class="window gpt"><div class="bar"><i></i><i></i><i></i><span class="url">github.com/johnedelatorre/pmm-os</span></div>' +
      '<div class="gh"><div class="crumbs">pmm-os / chatgpt / <b>pmm-os-chatgpt-plugin.zip</b></div>' +
      '<div class="file"><div class="fh"><span>415 KB</span><span class="btn small" data-t="dl">Download raw file</span></div>' +
      '<div class="fb">View raw<br><span>This file is the PMM OS plugin for ChatGPT.</span></div></div></div></div>',
    call: { t: 'dl', n: 1, at: 'l', tip: 'Keep it as a .zip file', tipFor: 'dl', tipAt: 'below' }
  },
  'gpt-2-open-plugins': {
    no: 'Step 2', cap: 'In ChatGPT, open <b>Plugins</b> in the left sidebar',
    html: gptWindow('', '<div class="hello"><h2>What can I help with?</h2>' + gptComposer('') + '</div>'),
    call: { t: 'plugins', n: 2, at: 'r', tip: 'Not there? Open Settings, then Plugins', tipAt: 'right' }
  },
  'gpt-3-upload-archive': {
    no: 'Step 3', cap: 'Choose <b>Add</b>, then <b>Upload plugin archive</b>',
    html: gptWindow('Plugins', gptPlugins('<div class="empty">Your plugins show here</div>') +
      '<div class="menu"><div class="hi" data-t="upload">Upload plugin archive</div><div>Browse plugins</div></div>'),
    call: { t: 'upload', n: 3, at: 'l' }
  },
  'gpt-4-install': {
    no: 'Step 4', cap: 'Pick the file, then <b>Add plugin</b> and <b>Install plugin</b>',
    html: gptWindow('Plugins', gptPlugins('<div class="empty"></div>') + '<div class="shade"></div>' +
      '<div class="dialog"><h3>Upload plugin archive</h3><p>A ZIP file with a plugin inside.</p>' +
      '<div class="opt"><span class="oi zip"></span><div><b>pmm-os-chatgpt-plugin.zip</b><span>PMM OS · skills: pmm-os</span></div></div>' +
      '<div class="actions"><span class="btn small">Cancel</span><span class="btn small dark" data-t="addplug">Add plugin</span></div></div>'),
    call: { t: 'addplug', n: 4, at: 'r', tip: 'Then Install plugin', tipFor: 'addplug', tipAt: 'below' }
  },
  'gpt-5-start-pmm-os': {
    no: 'Step 5', cap: 'Open a <b>new chat</b> and type <b>"@PMM OS Start PMM OS"</b>',
    html: gptWindow('New chat', '<div class="hello"><h2>What can I help with?</h2>' + gptComposer('<b class="at" data-t="at">@PMM OS</b> Start PMM OS', 'send') + '</div>'),
    call: { t: 'send', n: 5, at: 'r', tip: 'Type @ and pick PMM OS first', tipFor: 'at', tipAt: 'below' }
  },
  'gpt-5b-try-in-chat': {
    no: 'Or', cap: 'Open <b>PMM OS</b> in Plugins and choose <b>Try in chat</b>',
    html: '<div class="window gpt"><div class="bar"><i></i><i></i><i></i><span class="url">chatgpt.com · Plugins · PMM OS</span></div>' +
      '<div class="realshot"><div class="rs"><img src="chatgpt-plugin-page.png" alt="">' +
      '<span class="hot" data-t="try" style="left:81.1%;top:7.3%;width:13.3%;height:5.6%"></span>' +
      '<span class="hot" data-t="prompt" style="left:39.4%;top:21.6%;width:27.4%;height:6.6%"></span></div></div></div>',
    tag: 'Screenshot',
    call: { t: 'try', n: 5, at: 'r', tip: 'Opens a chat with @PMM OS Start PMM OS ready to send', tipFor: 'prompt', tipAt: 'below' }
  },
  'gpt-6-question-and-board': {
    no: 'Step 6', cap: 'ChatGPT asks Question 1 of 6 and gives you the <b>board file</b>',
    html: gptWindow('', '<div class="chat"><div class="title">Start PMM OS</div><div class="msgs">' +
      '<div class="um"><b class="at">@PMM OS</b> Start PMM OS</div>' +
      '<div class="cm"><div class="filecard" data-t="boardfile"><span class="fi"></span><div><b>pmm-os-board.html</b><span>PMM OS Board · open it in a new browser tab</span></div></div>' +
      '<div class="meta">Task 0 · Start · Question 1 of 6</div>' +
      '<div class="q">' + Q1 + '</div>' + numbered() +
      '<div class="note" data-t="nums">Reply with a number, or type your own words.</div></div></div>' +
      '<div class="mini">Message ChatGPT<span class="send dim"></span></div></div>'),
    call: { t: 'boardfile', n: 6, at: 'l', tip: 'Reply with a number', tipFor: 'nums' }
  },
  'gpt-7-board-beside-chat': {
    no: 'Step 7', cap: 'Open the board beside ChatGPT. Reply <b>1</b>: you are on Question 2',
    html: gptWindow('', '<div class="app" style="height:100%"><div class="chat"><div class="title">Start PMM OS</div><div class="msgs">' +
      '<div class="um" data-t="reply">1</div>' +
      '<div class="cm"><div class="meta">Task 0 · Start · Question 2 of 6</div>' +
      '<div style="color:#6f6b63;margin-bottom:6px">Got it: launching a new B2B SaaS product.</div>' +
      '<div class="q">' + Q2 + '</div><div class="note">Type your answer, or "I don\'t know yet". Say <b>board</b> for a fresh board file.</div></div></div>' +
      '<div class="mini">Message ChatGPT<span class="send dim"></span></div></div>' +
      panel(boardQ2('ChatGPT'), 'pmm-os-board.html').replace('>Artifact<', '>Browser tab<') + '</div>'),
    call: { t: 'reply', n: 7, at: 'l', tip: 'Fresh copy at every step', tipFor: 'board2', tipAt: 'below' }
  },
  'cc-1-marketplace-add': {
    no: 'Claude Code 1', cap: 'Add the marketplace',
    html: term('<div class="dim">Open Claude Code in the folder where your initiatives will live, then type:</div><br>' +
      '<div class="box"><span class="pr">&gt;</span> <span class="cmd" data-t="cmd">/plugin marketplace add johnedelatorre/pmm-os</span><span class="curs"></span></div>' +
      '<div class="dim">Press Enter.</div>'),
    call: { t: 'cmd', n: 1, at: 'tl' }
  },
  'cc-2-install': {
    no: 'Claude Code 2', cap: 'Install the plugin',
    html: term('<div class="dim">Then type:</div><br>' +
      '<div class="box"><span class="pr">&gt;</span> <span class="cmd" data-t="cmd">/plugin install pmm-os@pmm-os</span><span class="curs"></span></div>' +
      '<div class="dim">Press Enter. All 49 agents and 40 commands are now /pmm-os:&lt;command&gt;.</div>'),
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

var OVERVIEWS = {};
var OVERVIEW = [
  ['step-1-open-plugins', 'Open Plugins'],
  ['step-2-add-marketplace', 'Add, then Add marketplace'],
  ['step-3-add-from-repo', 'Add from a repository'],
  ['step-4-paste-repo-sync', 'Paste johnedelatorre/pmm-os, Sync'],
  ['step-5-add-pmm-os', 'Click Add on PMM OS'],
  ['step-6-start-pmm-os', 'New chat: "Start PMM OS"'],
  ['step-7-board-beside-chat', 'The board opens beside the chat'],
  ['step-8-answer', 'Tap a choice to answer']
];
OVERVIEWS['setup-overview'] = { no: '8 steps', cap: 'Add PMM OS to Claude, then say <b>"Start PMM OS"</b>', list: OVERVIEW };
OVERVIEWS['setup-overview-chatgpt'] = { no: '7 steps', cap: 'Add PMM OS to ChatGPT, then type <b>"@PMM OS Start PMM OS"</b>', list: [
  ['gpt-1-download-plugin', 'Download the plugin file'],
  ['gpt-2-open-plugins', 'Open Plugins'],
  ['gpt-3-upload-archive', 'Add, then Upload plugin archive'],
  ['gpt-4-install', 'Add plugin, then Install'],
  ['gpt-5-start-pmm-os', 'New chat: "@PMM OS Start PMM OS"'],
  ['gpt-6-question-and-board', 'Question 1 and the board file'],
  ['gpt-7-board-beside-chat', 'Board beside the chat']
] };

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
  if (OVERVIEWS[name]) {
    var ov = OVERVIEWS[name];
    frame.className = 'frame wide';
    document.getElementById('stepno').textContent = ov.no;
    document.getElementById('cap').innerHTML = ov.cap;
    stage.innerHTML = '<div class="ov">' + ov.list.map(function (o, i) {
      return '<div class="cell"><img class="thumb" src="../../docs/images/setup/' + o[0] + '.png" alt="">' +
        '<div class="lbl"><span class="n">' + (i + 1) + '</span>' + o[1] + '</div>' +
        (i % 4 !== 3 && i < ov.list.length - 1 ? '<div class="arrow">→</div>' : '') + '</div>';
    }).join('') + '</div>';
    return;
  }
  var sc = SCENES[name];
  document.getElementById('stepno').textContent = sc.no;
  document.getElementById('cap').innerHTML = sc.cap;
  document.querySelector('.tag').textContent = sc.tag || 'Illustration';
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
