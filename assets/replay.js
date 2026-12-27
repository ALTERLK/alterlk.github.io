// These are the model's six recorded observations. B has no frames after its shot.
(() => {
  'use strict';
  const root = document.querySelector('.camera');
  if (!root) return;
  const buttons = [...root.querySelectorAll('[data-frame]')];
  const play = root.querySelector('#play');
  const status = root.querySelector('#status');
  const answer = document.getElementById('answer');
  const zh = document.documentElement.lang.startsWith('zh');
  const label = (en, cn) => zh ? cn : en;
  const el = id => document.getElementById(id);
  const info = [
    [label('Turn 10°', '右转 10°'), label('Turn 26.6°', '右转 26.6°')],
    [label('Turn 10°', '右转 10°'), label('Photo taken', '拍下照片')],
    [label('Turn 10°', '右转 10°'), label('Photo from move 2', '第 2 步的照片')],
    [label('Out of moves', '步数用完'), label('Photo from move 2', '第 2 步的照片')]
  ];
  const altA = zh ?
    ['右侧边缘的车。', '车位于右侧。', '车靠近画面中央。', '车在画面中间略偏左。'] :
    ['Car near the right edge.', 'Car on the right.', 'Car closer to the centre.', 'Car just left of centre.'];
  const altB = zh ? ['右侧边缘的车。','车靠近画面中心。'] : ['Car near the right edge.', 'Car near the centre.'];
  let timer;
  let position = 0;
  let playing = false;
  const setPlay = (active) => {
    playing = active;
    play.querySelector('span').textContent = active ? label('Pause','暂停') :
      position && position < 4 ? label('Resume','继续') : label('Replay','回放');
    play.querySelector('path').setAttribute('d', active ? 'M4 3h4v14H4ZM12 3h4v14h-4Z' : 'M5 3 16 10 5 17Z');
  };
  const stop = () => {
    clearTimeout(timer);
    setPlay(false);
  };
  const show = n => {
    position = n;
    const b = Math.min(2,n);
    el('frame-A').src = '/assets/viewtrace/a' + n + '.jpg';
    el('frame-B').src = '/assets/viewtrace/b' + b + '.jpg';
    el('frame-A').alt = altA[n-1];
    el('frame-B').alt = altB[b-1];
    el('info-A').textContent = info[n-1][0];
    el('info-B').textContent = info[n-1][1];
    status.textContent = label('Move '+n+' of 4','第 '+n+' / 4 步');
    status.setAttribute('aria-label', status.textContent + ', A ' + info[n-1][0] + ', B ' + info[n-1][1]);
    buttons.forEach((btn,i) => btn.setAttribute('aria-pressed',String(i+1 === n)));
  };
  const step = () => {
    show(position === 4 ? 1 : position + 1);
    if (position === 4) {
      stop();
      return;
    }
    timer = setTimeout(step,1800);
  };
  play.addEventListener('click', () => {
    if (playing) { stop(); return; }
    setPlay(true);
    step();
  });
  for (const btn of buttons) {
    btn.addEventListener('click', () => {
      show(Number(btn.dataset.frame));
      stop();
    });
    btn.addEventListener('keydown', ev => {
      if (ev.key !== 'ArrowRight' && ev.key !== 'ArrowLeft') return;
      ev.preventDefault();
      const next = (buttons.indexOf(btn) + (ev.key === 'ArrowRight' ? 1 : 3)) % 4;
      buttons[next].focus();
      buttons[next].click();
    });
  }
  answer.addEventListener('toggle', () => {
    if (answer.open) stop();
    answer.querySelector('summary').lastChild.textContent = answer.open ?
      label('Hide the answer','收起答案') : label('Show the answer','查看答案');
  });
  document.addEventListener('visibilitychange', () => { if (document.hidden) stop(); });
  const loadFrames = () => {
    for (const f of ['a1','a2','a3','b1']) {
      const photo = new Image();
      photo.src = '/assets/viewtrace/' + f + '.jpg';
    }
  };
  root.querySelector('.transport').hidden = false;
  if (!navigator.connection?.saveData) root.addEventListener('pointerenter', loadFrames, { once:true });
})();
