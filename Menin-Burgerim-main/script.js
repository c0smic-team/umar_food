/**
 * УМАР FOOD — JavaScript
 * Фильтрация меню, выбор опций, корзина, заказ в WhatsApp
 */

// ===== HEADER SCROLL =====
const header = document.getElementById('header');
window.addEventListener('scroll', () => {
  header.classList.toggle('scrolled', window.scrollY > 50);
});

// ===== МОБИЛЬНОЕ МЕНЮ =====
const burgerMenu = document.getElementById('burgerMenu');
const navLinks = document.getElementById('navLinks');

burgerMenu.addEventListener('click', () => {
  burgerMenu.classList.toggle('active');
  navLinks.classList.toggle('active');
});

navLinks.querySelectorAll('a').forEach(link => {
  link.addEventListener('click', () => {
    burgerMenu.classList.remove('active');
    navLinks.classList.remove('active');
  });
});

// ===== ФИЛЬТРАЦИЯ МЕНЮ ПО КАТЕГОРИЯМ =====
const tabs = document.querySelectorAll('.tab');
const cards = document.querySelectorAll('.menu-card');

cards.forEach(card => {
  card.style.transition = 'opacity .3s ease, transform .3s ease, border-color .3s ease, box-shadow .3s ease';
});

tabs.forEach(tab => {
  tab.addEventListener('click', () => {
    tabs.forEach(t => t.classList.remove('active'));
    tab.classList.add('active');

    const cat = tab.dataset.cat;
    let visibleIdx = 0;

    cards.forEach(card => {
      if (card._hideTimer) {
        clearTimeout(card._hideTimer);
        card._hideTimer = null;
      }
      if (card._showTimer) {
        clearTimeout(card._showTimer);
        card._showTimer = null;
      }

      const show = cat === 'all' || card.dataset.cat === cat;

      if (show) {
        const delay = Math.min(visibleIdx * 25, 250);
        visibleIdx += 1;
        card.style.display = 'flex';
        card.style.opacity = '0';
        card.style.transform = 'translateY(15px)';
        card._showTimer = setTimeout(() => {
          card.style.opacity = '1';
          card.style.transform = 'translateY(0)';
        }, delay);
      } else {
        card.style.opacity = '0';
        card.style.transform = 'translateY(15px)';
        card._hideTimer = setTimeout(() => {
          card.style.display = 'none';
        }, 200);
      }
    });
  });
});

// ===== КОРЗИНА И ЛОГИКА =====
function loadCart() {
  try {
    const parsed = JSON.parse(localStorage.getItem('umar_food_cart'));
    if (!Array.isArray(parsed)) return [];
    return parsed.filter(
      item =>
        item &&
        typeof item.name === 'string' &&
        typeof item.price === 'number' &&
        Number.isFinite(item.price) &&
        typeof item.qty === 'number' &&
        item.qty > 0
    );
  } catch {
    return [];
  }
}

let cart = loadCart();

const cartOverlay = document.getElementById('cartOverlay');
const cartSidebar = document.getElementById('cartSidebar');
const cartFloatingBtn = document.getElementById('cartFloatingBtn');
const cartClose = document.getElementById('cartClose');
const cartItemsContainer = document.getElementById('cartItems');
const cartBadge = document.getElementById('cartBadge');
const cartTotalPrice = document.getElementById('cartTotalPrice');
const btnOrderWhatsapp = document.getElementById('btnOrderWhatsapp');

renderCart();

function toggleCart() {
  cartOverlay.classList.toggle('active');
  cartSidebar.classList.toggle('active');
}
cartFloatingBtn.addEventListener('click', toggleCart);
cartClose.addEventListener('click', toggleCart);
cartOverlay.addEventListener('click', toggleCart);

function renderCart() {
  try {
    localStorage.setItem('umar_food_cart', JSON.stringify(cart));
  } catch {
    // Игнорируем ошибки квоты localStorage
  }

  cartItemsContainer.innerHTML = '';
  let total = 0;
  let count = 0;

  if (cart.length === 0) {
    cartItemsContainer.innerHTML =
      '<div class="cart-empty" style="display:flex;align-items:center;justify-content:center;gap:8px;">Корзина пуста <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="9" cy="21" r="1"></circle><circle cx="20" cy="21" r="1"></circle><path d="M1 1h4l2.68 13.39a2 2 0 0 0 2 1.61h9.72a2 2 0 0 0 2-1.61L23 6H6"></path></svg></div>';
    cartBadge.textContent = '0';
    cartTotalPrice.textContent = '0 сом';
    return;
  }

  cart.forEach((item, index) => {
    total += item.price * item.qty;
    count += item.qty;

    const div = document.createElement('div');
    div.className = 'cart-item';

    const info = document.createElement('div');
    info.className = 'cart-item-info';

    const title = document.createElement('h4');
    title.textContent = item.name;

    const priceEl = document.createElement('div');
    priceEl.className = 'cart-item-price';
    priceEl.textContent = `${item.price} сом`;

    info.appendChild(title);
    info.appendChild(priceEl);

    const controls = document.createElement('div');
    controls.className = 'cart-item-controls';

    const minusBtn = document.createElement('button');
    minusBtn.className = 'cart-qty-btn';
    minusBtn.textContent = '-';
    minusBtn.addEventListener('click', () => updateQty(index, -1));

    const qtySpan = document.createElement('span');
    qtySpan.className = 'cart-qty';
    qtySpan.textContent = String(item.qty);

    const plusBtn = document.createElement('button');
    plusBtn.className = 'cart-qty-btn';
    plusBtn.textContent = '+';
    plusBtn.addEventListener('click', () => updateQty(index, 1));

    controls.appendChild(minusBtn);
    controls.appendChild(qtySpan);
    controls.appendChild(plusBtn);

    div.appendChild(info);
    div.appendChild(controls);
    cartItemsContainer.appendChild(div);
  });

  cartBadge.textContent = String(count);
  cartTotalPrice.textContent = `${total} сом`;
}

document.getElementById('btnClearCart').addEventListener('click', () => {
  if (cart.length === 0) return;
  if (confirm('Очистить корзину?')) {
    cart = [];
    renderCart();
  }
});

function updateQty(index, delta) {
  if (!cart[index]) return;
  cart[index].qty += delta;
  if (cart[index].qty <= 0) {
    cart.splice(index, 1);
  }
  renderCart();
}
window.updateQty = updateQty;

// ===== ВЫБОР РАЗМЕРА (ПИЦЦА) =====
document.querySelectorAll('.size-pill').forEach(pill => {
  pill.addEventListener('click', function (e) {
    e.stopPropagation();
    const card = this.closest('.menu-card');
    if (!card || !card.dataset.prices) return;

    let prices;
    try {
      prices = JSON.parse(card.dataset.prices);
    } catch {
      return;
    }

    const size = this.dataset.size;
    if (!(size in prices)) return;

    card.querySelectorAll('.size-pill').forEach(p => p.classList.remove('active'));
    this.classList.add('active');

    const priceDisplay = card.querySelector('.price');
    priceDisplay.innerHTML = `${prices[size]} <span class="unit">сом</span>`;
  });
});

// ===== ВЫБОР ОПЦИЙ (ОСТРОТА, ВКУС, СОУС, НАПИТОК) =====
document.querySelectorAll('.opt-pill').forEach(pill => {
  pill.addEventListener('click', function (e) {
    e.stopPropagation();
    const group = this.closest('.sizes');
    if (!group) return;
    group.querySelectorAll('.opt-pill').forEach(p => p.classList.remove('active'));
    this.classList.add('active');
  });
});

// ===== ДОБАВЛЕНИЕ В КОРЗИНУ =====
document.querySelectorAll('.btn-cart').forEach(btn => {
  btn.addEventListener('click', function () {
    const card = this.closest('.menu-card');
    let name = card.querySelector('h3').textContent.trim();

    const selectedOptions = [];
    const activeSize = card.querySelector('.size-pill.active');
    if (activeSize && activeSize.dataset.size) {
      selectedOptions.push(activeSize.dataset.size);
    }
    card.querySelectorAll('.opt-pill.active').forEach(opt => {
      if (opt.dataset.opt) {
        selectedOptions.push(opt.dataset.opt);
      }
    });

    if (selectedOptions.length > 0) {
      name += ` (${selectedOptions.join(', ')})`;
    }

    const priceEl = card.querySelector('.price').cloneNode(true);
    const oldPrice = priceEl.querySelector('.old');
    if (oldPrice) oldPrice.remove();
    const price = parseInt(priceEl.textContent.replace(/\D/g, ''), 10);
    if (!Number.isFinite(price)) return;

    const existing = cart.find(i => i.name === name);
    if (existing) {
      existing.qty += 1;
    } else {
      cart.push({ name, price, qty: 1 });
    }

    renderCart();

    if (this._resetTimer) {
      clearTimeout(this._resetTimer);
    }
    this.textContent = '✓';
    this.style.background = '#2ecc71';
    this.style.borderColor = '#2ecc71';
    this.style.color = '#fff';
    this.style.transform = 'rotate(0) scale(1.2)';

    this._resetTimer = setTimeout(() => {
      this.textContent = '+';
      this.style.background = '';
      this.style.borderColor = '';
      this.style.color = '';
      this.style.transform = '';
    }, 800);
  });
});

// ===== ЗАКАЗ ЧЕРЕЗ WHATSAPP =====
btnOrderWhatsapp.addEventListener('click', () => {
  if (cart.length === 0) {
    alert('Корзина пуста! Сначала выберите блюда из меню.');
    return;
  }

  const addressInput = document.getElementById('cartAddress');
  const address = addressInput.value.trim();

  if (!address) {
    alert('Пожалуйста, введите адрес доставки!');
    addressInput.focus();
    return;
  }

  let message = 'Здравствуйте! Заказ в УМАР FOOD:\n\n';
  let total = 0;

  cart.forEach((item, i) => {
    message += `${i + 1}. ${item.name} — ${item.qty} шт × ${item.price} сом\n`;
    total += item.price * item.qty;
  });

  message += `\n*Итого: ${total} сом*\n`;
  message += `*Адрес доставки:* ${address}`;

  const phone = '996707700572';
  window.open(`https://wa.me/${phone}?text=${encodeURIComponent(message)}`, '_blank');
});

// ===== SCROLL REVEAL =====
const revealElements = document.querySelectorAll('.reveal');

const observer = new IntersectionObserver(
  entries => {
    entries.forEach((entry, idx) => {
      if (entry.isIntersecting) {
        setTimeout(() => entry.target.classList.add('visible'), idx * 60);
        observer.unobserve(entry.target);
      }
    });
  },
  { threshold: 0.1, rootMargin: '0px 0px -30px 0px' }
);

revealElements.forEach(el => observer.observe(el));
