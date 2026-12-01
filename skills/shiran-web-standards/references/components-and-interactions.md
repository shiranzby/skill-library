# 网页交互与通用组件开发规范

以下组件模式均经过多站点线上验证，代码可直接复制到任意 Vanilla JS / TypeScript / React / Vue 项目中复用。

---

## 1. 侧边栏：Logo 点击折叠 + 弹簧滑块导航

- **交互约定**：桌面端移除多余的 `<` 独立折叠按钮，**直接点击左上角品牌 Logo 区域**即可在「标准宽栏」与「66px 窄轨图标栏」之间平滑切换，状态写入 `localStorage`。
- **弹簧指示条**：激活项背景由绝对定位的 `.nav-slider` 承接，点击任意菜单时用 `offsetTop` + `offsetHeight` 丝滑过渡。

```css
.sidebar {
  position: fixed; inset: 0 auto 0 0; width: var(--sidebar-w); z-index: var(--z-sidebar);
  background: var(--sidebar-bg); border-right: 1px solid var(--line);
  display: flex; flex-direction: column;
  transition: width .24s var(--ease-rail), transform .22s ease;
}
.app-shell.rail-collapsed .sidebar { width: var(--sidebar-rail-w); }
.app-shell.rail-collapsed .main-wrap { margin-left: var(--sidebar-rail-w); }
.app-shell.rail-collapsed .sb-brand { justify-content: center; padding: 14px 12px; }
.app-shell.rail-collapsed .sb-brand-txt,
.app-shell.rail-collapsed .sb-item-label,
.app-shell.rail-collapsed .sb-count { display: none !important; }

.sb-brand {
  display: flex; align-items: center; gap: 10px; padding: 14px;
  border-bottom: 1px solid var(--line); cursor: pointer; user-select: none;
  transition: background .16s ease;
}
.sb-brand:hover { background: var(--soft); }
.sb-brand:active .sb-logo { transform: scale(.94); }

.nav-slider {
  position: absolute; left: 0; right: 0; top: 0; height: 36px; border-radius: 9px;
  background: var(--brand-soft); border: 1px solid var(--brand-line);
  pointer-events: none; z-index: 0;
  transition: transform .34s var(--ease-spring), height .24s ease, opacity .2s ease;
}
```

```js
// 水平分段滑块（用于 seg-switch / 卡片内部多栏 Tab）
function syncHorizontalSlider(container, slider, activeSel, instant = false) {
  if (!container || !slider) return;
  const active = container.querySelector(activeSel);
  if (!active || active.offsetWidth === 0) { slider.style.opacity = '0'; return; }
  if (instant) slider.style.transition = 'none';
  slider.style.opacity = '1';
  slider.style.width = active.offsetWidth + 'px';
  slider.style.transform = `translateX(${active.offsetLeft}px)`;
  if (instant) { void slider.offsetWidth; slider.style.transition = ''; }
}
```

---

## 2. 统一自定义美化选择框（严禁使用原生 `<select>` 展开样式）

浏览器原生 `<select>` 展开菜单在 Windows/macOS 上风格割裂，无法适配暗黑/多配色主题与设计圆角/阴影规范，**所有页面与弹窗中的下拉选择框严禁直接使用原生 `<select>` 样式**。统一用轻量无依赖的 `.cselect` 渐进增强所有 `<select>`，使其完全符合当前设计风格，同时保留原生 `value` 与 `change` 事件兼容：

```css
.cselect-native { position: absolute !important; opacity: 0 !important; pointer-events: none !important; width: 0 !important; height: 0 !important; }
.cselect { position: relative; display: inline-flex; align-items: center; min-width: 120px; }
.cselect.hidden { display: none !important; }
.cselect-btn {
  width: 100%; display: inline-flex; align-items: center; justify-content: space-between; gap: 8px;
  padding: 6px 10px 6px 12px; border-radius: 9px; border: 1px solid var(--line-strong);
  background: var(--input-bg); color: var(--ink); font-size: 13px; cursor: pointer;
  transition: border-color .15s, box-shadow .15s, background .15s;
}
.cselect.open .cselect-btn { border-color: var(--brand); box-shadow: 0 0 0 3px rgba(37, 99, 235, .12); }
.cselect-arrow { width: 14px; height: 14px; color: var(--muted); transition: transform .2s var(--ease-spring); }
.cselect.open .cselect-arrow { transform: rotate(180deg); color: var(--brand); }
.cselect-menu {
  position: absolute; left: 0; top: calc(100% + 6px); min-width: 100%; max-height: 260px; overflow-y: auto;
  z-index: var(--z-select-menu); padding: 5px; border-radius: 11px;
  background: var(--surface); border: 1px solid var(--line-strong); box-shadow: var(--shadow-lg);
  display: none; flex-direction: column; gap: 2px; scrollbar-width: none;
}
.cselect-menu::-webkit-scrollbar { display: none; }
.cselect.open .cselect-menu { display: flex; animation: cselect-in .18s var(--ease-out); }
@keyframes cselect-in { from { opacity: 0; transform: translateY(-4px) scale(.97); } to { opacity: 1; transform: none; } }
.cselect-opt {
  border: none; background: transparent; color: var(--ink-2); padding: 7px 10px; border-radius: 8px;
  font-size: 12.5px; text-align: left; cursor: pointer; display: flex; justify-content: space-between; gap: 8px;
}
.cselect-opt:hover { background: var(--soft); color: var(--ink); }
.cselect-opt.active { background: var(--brand-soft); color: var(--brand); font-weight: 600; }
```

```js
function enhanceSelect(sel) {
  if (!sel || sel._cselectWrap) return;
  const wrap = document.createElement('div');
  wrap.className = 'cselect';
  wrap.innerHTML =
    '<button type="button" class="cselect-btn"><span class="cselect-label"></span>' +
    '<svg class="cselect-arrow" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><polyline points="6 9 12 15 18 9"/></svg></button>' +
    '<div class="cselect-menu" role="listbox"></div>';
  sel.parentNode.insertBefore(wrap, sel);
  wrap.appendChild(sel);
  sel.classList.add('cselect-native');
  sel._cselectWrap = wrap;

  const sync = () => {
    wrap.classList.toggle('hidden', sel.classList.contains('hidden'));
    const opts = [...sel.options];
    const cur = opts.find(o => o.value === sel.value) || opts[0];
    wrap.querySelector('.cselect-label').textContent = cur ? cur.textContent : '请选择';
    wrap.querySelector('.cselect-menu').innerHTML = opts.map(o =>
      `<button type="button" class="cselect-opt${o.value === sel.value ? ' active' : ''}" data-v="${o.value}">` +
      `<span>${o.textContent}</span><span>${o.value === sel.value ? '✓' : ''}</span></button>`
    ).join('');
  };
  sel._syncCustomSelect = sync;

  wrap.querySelector('.cselect-btn').addEventListener('click', (e) => {
    e.stopPropagation();
    const open = !wrap.classList.contains('open');
    document.querySelectorAll('.cselect.open').forEach(w => w.classList.remove('open'));
    wrap.classList.toggle('open', open);
  });
  wrap.querySelector('.cselect-menu').addEventListener('click', (e) => {
    const btn = e.target.closest('[data-v]');
    if (!btn) return;
    const changed = sel.value !== btn.dataset.v;
    sel.value = btn.dataset.v;
    sync();
    wrap.classList.remove('open');
    if (changed) sel.dispatchEvent(new Event('change', { bubbles: true }));
  });
  sync();
}
// 全局点击空白或 ESC 关闭
document.addEventListener('click', (e) => { if (!e.target.closest('.cselect')) document.querySelectorAll('.cselect.open').forEach(w => w.classList.remove('open')); });
document.addEventListener('keydown', (e) => { if (e.key === 'Escape') document.querySelectorAll('.cselect.open').forEach(w => w.classList.remove('open')); });
```

---

## 3. 弹窗四大铁律（防选字误关 + ESC + 从哪来回哪去 + 隐形滚动）

```js
// 1. 记录触发点坐标（用于“从哪来回哪去”缩放原点）
let LAST_TRIGGER_POS = { x: window.innerWidth / 2, y: window.innerHeight / 2 };
document.addEventListener('pointerdown', (e) => {
  if (!e.target.closest('.modal-mask.open')) LAST_TRIGGER_POS = { x: e.clientX, y: e.clientY };
}, true);

// 2. 防拖动选字越界误关闭：仅当 down 和 up 均落在遮罩自身才关闭
document.querySelectorAll('.modal-mask').forEach((mask) => {
  let downOnMask = false;
  mask.addEventListener('pointerdown', (e) => { downOnMask = (e.target === mask); });
  mask.addEventListener('pointerup', (e) => {
    if (downOnMask && e.target === mask) closeModal(mask);
    downOnMask = false;
  });
});

// 3. ESC 关闭最顶层已打开弹窗
document.addEventListener('keydown', (e) => {
  if (e.key !== 'Escape') return;
  const openMasks = [...document.querySelectorAll('.modal-mask.open')];
  if (openMasks.length) closeModal(openMasks[openMasks.length - 1]);
});

// 4. 从哪来回哪去（基于触发坐标计算 transform-origin）
function openModal(mask) {
  const card = mask.querySelector('.modal-card');
  mask.classList.add('open');
  if (card) {
    const r = card.getBoundingClientRect();
    card.style.transformOrigin = `${LAST_TRIGGER_POS.x - r.left}px ${LAST_TRIGGER_POS.y - r.top}px`;
  }
}
function closeModal(mask) { mask.classList.remove('open'); }
```

---

## 4. 自适应等高网格与多视图切换

- **内容区不设死板 `max-width`**：在 50% 缩放与超宽屏下通过 `repeat(auto-fill, minmax(360px, 1fr))` 自动增加列数。
- **内部撑满消除空白**：卡片 `display: flex; flex-direction: column; height: 100%`，主内容区与内嵌表格/面板均设置 `flex: 1; display: flex; flex-direction: column;`，底部合计/操作栏使用 `margin-top: auto` 锚定。
- **拖拽排序防闪烁**：仅在指针跨过目标卡片中线且与上次交换目标不同（或加 120ms 冷却）时才重排 DOM，避免卡片停在中间位置时来回抖动。

---

## 5. 数据可视化交互规范

- **增量差值**：按日统计消耗类指标时，优先计算真实日增量（`day[i] - day[i-1]`），首日建档明确标为基线，并在图下展示当月/周期累计与剩余汇总条。
- **交互式 3D-XYZ 全景图**：默认展示清晰 2D 平面（或多维对比时默认微斜 3D 展示 Z 轴分层），支持鼠标/触屏 **360° 自由拖动旋转**，松手（`pointerup`/`pointercancel`）平滑弹性回正。
- **图例复选框显隐**：多序列图表顶部提供可勾选复选框，默认全选，取消勾选即时重绘并动态重算坐标轴范围与悬浮提示。
- **悬浮提示**：一行一项数据（`名称：数值`），避免挤成一团。
