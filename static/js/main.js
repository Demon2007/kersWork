// ===============================
// Cafeteria Order System - MAIN JS
// ===============================

/* ========= CART (LocalStorage) ========= */

let cart = JSON.parse(localStorage.getItem("cafeteria_cart")) || [];

/* --- helpers --- */
function saveCart() {
  localStorage.setItem("cafeteria_cart", JSON.stringify(cart));
  cart = JSON.parse(localStorage.getItem("cafeteria_cart")) || [];
}

function getCartTotal() {
  return cart.reduce((sum, item) => sum + item.price * item.quantity, 0);
}

function getCartItemsCount() {
  return cart.reduce((sum, item) => sum + item.quantity, 0);
}

/* --- add / remove / update --- */
function addToCart(id, title, price, image) {
  id = Number(id);
  price = parseInt(price);

  const item = cart.find((i) => i.id === id);
  if (item) {
    item.quantity += 1;
  } else {
    cart.push({
      id,
      title,
      price,
      image,
      quantity: 1,
    });
  }

  saveCart();
  updateCartCount();
  showNotification(`${title} добавлен в корзину`, "success");
}

function removeFromCart(id) {
  id = Number(id);
  cart = cart.filter((item) => item.id !== id);
  saveCart();
  updateCartCount();
  updateCartDisplay();
}

function updateCartItemQuantity(id, newQuantity) {
  id = Number(id);

  const item = cart.find((i) => i.id === id);
  if (!item) return;

  if (newQuantity <= 0) {
    removeFromCart(id);
  } else {
    item.quantity = newQuantity;
    saveCart();
    updateCartCount();
    updateCartDisplay();
  }
}

/* ========= CART UI ========= */

function updateCartCount() {
  const el = document.getElementById("cart-count");
  if (!el) return;

  const count = getCartItemsCount();
  if (count > 0) {
    el.textContent = count;
    el.style.display = "block";
  } else {
    el.style.display = "none";
  }
}

function updateCartDisplay() {
  const container = document.getElementById("cart-items");
  const totalEl = document.getElementById("cart-total");
  const countEl = document.getElementById("cart-items-count");

  if (!container) return;

  if (cart.length === 0) {
    container.innerHTML = `
      <div class="text-center py-5">
        <i class="fas fa-shopping-cart fa-3x text-muted mb-3"></i>
        <p class="text-muted">Ваша корзина пуста</p>
        <a href="/menu/" class="btn btn-primary">Перейти к меню</a>
      </div>
    `;
    if (totalEl) totalEl.textContent = "0 сом";
    if (countEl) countEl.textContent = "0";
    updateCheckoutButton();
    return;
  }

  container.innerHTML = cart
    .map(
      (item) => `
    <div class="cart-item d-flex align-items-center border-bottom pb-3 mb-3">
      <img src="${item.image}" alt="${item.title}" class="cart-item-image me-3">

      <div class="flex-grow-1">
        <h6 class="mb-1">${item.title}</h6>
        <p class="text-muted mb-0">${item.price} сом</p>
      </div>

      <div class="quantity-control">
        <button class="quantity-btn" onclick="updateCartItemQuantity(${
          item.id
        }, ${item.quantity - 1})">
          <i class="fas fa-minus"></i>
        </button>

        <span class="mx-2 fw-bold">${item.quantity}</span>

        <button class="quantity-btn" onclick="updateCartItemQuantity(${
          item.id
        }, ${item.quantity + 1})">
          <i class="fas fa-plus"></i>
        </button>
      </div>

      <div class="ms-3 text-end">
        <strong>${(item.price * item.quantity).toFixed(2)} сом</strong><br>
        <button class="btn btn-sm btn-outline-danger mt-1" onclick="removeFromCart(${
          item.id
        })">
          <i class="fas fa-trash"></i>
        </button>
      </div>
    </div>
  `
    )
    .join("");

  if (totalEl) totalEl.textContent = `${getCartTotal().toFixed(2)} сом`;
  if (countEl) countEl.textContent = getCartItemsCount();

  updateCheckoutButton();
}

function updateCheckoutButton() {
  const btn = document.getElementById("checkout-btn");
  if (!btn) return;

  if (cart.length === 0) {
    btn.classList.add("disabled");
    btn.setAttribute("aria-disabled", "true");
  } else {
    btn.classList.remove("disabled");
    btn.removeAttribute("aria-disabled");
  }
}

/* ========= UI HELPERS ========= */

function showNotification(message, type = "info") {
  const toast = document.getElementById("notification-toast");
  const text = document.getElementById("toast-message");
  if (!toast || !text) return;

  text.textContent = message;

  toast.className = "toast";
  toast.classList.add(
    type === "success"
      ? "bg-success"
      : type === "error"
      ? "bg-danger"
      : "bg-info",
    "text-white"
  );

  new bootstrap.Toast(toast).show();
}

/* ========= EVENTS ========= */

document.addEventListener("DOMContentLoaded", () => {
  updateCartCount();

  if (window.location.pathname === "/cart/") {
    updateCartDisplay();
  }
});

/* --- Add to cart buttons --- */
document.addEventListener("click", (e) => {
  const btn = e.target.closest(".add-to-cart-btn");
  if (!btn) return;

  addToCart(
    btn.dataset.itemId,
    btn.dataset.itemTitle,
    btn.dataset.itemPrice,
    btn.dataset.itemImage
  );
});
