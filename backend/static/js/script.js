document.addEventListener('DOMContentLoaded', () => {
    // Shared initializations
    updateUI();
    setupEventListeners();
    setupScrollProgress();

    // Set min date for all date inputs to today
    const today = new Date().toISOString().split('T')[0];
    document.querySelectorAll('input[type="date"]').forEach(input => {
        input.setAttribute('min', today);
    });

    observeElements();
    handleImageLoad();
    handleDjangoMessages();
});

function handleDjangoMessages() {
    const messageElements = document.querySelectorAll('.django-message');
    if (messageElements.length > 0 && typeof showToast === 'function') {
        messageElements.forEach(el => {
            showToast(el.dataset.text, el.dataset.tags);
        });
    }
}

function handleImageLoad() {
    document.querySelectorAll('img').forEach(img => {
        if (img.complete) {
            img.classList.add('loaded');
        } else {
            img.addEventListener('load', () => img.classList.add('loaded'));
        }
    });
}

function showToast(message, type = 'info') {
    const container = document.getElementById('toastContainer');
    if (!container) return;

    const toast = document.createElement('div');
    toast.className = `toast ${type}`;

    // Icon mapping
    const icons = {
        'success': '✅',
        'error': '❌',
        'info': 'ℹ️',
        'warning': '⚠️'
    };

    toast.innerHTML = `<span>${icons[type] || '✨'}</span> ${message}`;
    container.appendChild(toast);

    // Animate in
    setTimeout(() => toast.classList.add('show'), 100);

    // Remove after 5 seconds
    setTimeout(() => {
        toast.classList.remove('show');
        setTimeout(() => toast.remove(), 600);
    }, 5000);
}

function setupScrollProgress() {
    const progressBar = document.getElementById('progressBar');
    window.addEventListener('scroll', () => {
        const winScroll = document.body.scrollTop || document.documentElement.scrollTop;
        const height = document.documentElement.scrollHeight - document.documentElement.clientHeight;
        const scrolled = (winScroll / height) * 100;
        if (progressBar) progressBar.style.width = scrolled + "%";
    });
}

function setupEventListeners() {
    // General event listeners can go here if needed
}

// Counter and Reveal Animations
function observeElements() {
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('visible');
                if (entry.target.classList.contains('stat')) {
                    entry.target.querySelectorAll('.counter').forEach(c => runCountersInElement(c));
                }
            }
        });
    }, { threshold: 0.1, rootMargin: '0px 0px -30px 0px' });

    document.querySelectorAll('.reveal').forEach(el => observer.observe(el));
    document.querySelectorAll('.stat').forEach(el => observer.observe(el));
}

function runCountersInElement(counter) {
    if (!counter || counter.dataset.started) return;
    counter.dataset.started = 'true';

    const target = +counter.getAttribute('data-target');
    const duration = 2000;
    const frameRate = 1000 / 60;
    const totalFrames = Math.round(duration / frameRate);
    let currentFrame = 0;

    const animate = () => {
        currentFrame++;
        const progress = currentFrame / totalFrames;
        const currentCount = Math.round(target * progress);

        if (currentFrame < totalFrames) {
            counter.innerText = currentCount.toLocaleString();
            requestAnimationFrame(animate);
        } else {
            counter.innerText = target.toLocaleString();
        }
    };

    requestAnimationFrame(animate);
}

// Modal handling (Basic logic) - Mostly moved to base.html inline for better control
function toggleModal(id) {
    const modal = document.getElementById(id);
    if (!modal) return;
    modal.classList.toggle('active');
    if (modal.classList.contains('active')) {
        document.body.style.overflow = 'hidden';
    } else {
        document.body.style.overflow = '';
    }
}

// User-defined search (Redirects to destinations page if on home)
function searchDestinations() {
    const searchInput = document.getElementById('destSearch');
    if (!searchInput) return;

    const term = searchInput.value.toLowerCase();
    if (!window.location.pathname.includes('destinations')) {
        window.location.href = '/destinations/?q=' + encodeURIComponent(term);
    } else {
        window.location.href = '/destinations/?q=' + encodeURIComponent(term);
    }
}

// Global booking modal: used on Home and Destinations
var currentBookingBasePrice = 0;

function openBooking(destId) {
    if (typeof window.USER_LOGGED_IN !== 'undefined' && !window.USER_LOGGED_IN) {
        if (typeof toggleModal === 'function') toggleModal('login-modal');
        if (typeof showToast === 'function') showToast('Please login first to book a trip.', 'warning');
        return;
    }
    var dests = typeof destinations !== 'undefined' ? destinations : [];
    var dest = dests.find(function (d) { return d.id === destId; });
    if (!dest) return;

    currentBookingBasePrice = typeof dest.price === 'number' ? dest.price : parseFloat(dest.price);
    var destIdEl = document.getElementById('book-dest-id');
    var destNameEl = document.getElementById('book-dest');
    var totalEl = document.getElementById('totalAmount');
    var dateEl = document.getElementById('travel-date');

    if (destIdEl) destIdEl.value = destId;
    if (destNameEl) destNameEl.value = dest.name || '';
    if (totalEl) totalEl.value = currentBookingBasePrice.toLocaleString('en-IN');

    if (dateEl) {
        var today = new Date().toISOString().split('T')[0];
        dateEl.setAttribute('min', today);
    }

    var passengersEl = document.getElementById('modalPassengers');
    if (passengersEl) passengersEl.value = 1;

    if (typeof toggleModal === 'function') toggleModal('booking-modal');
}

function updateUI() {
    // UI updates are now handled by Django templates
}

// Passenger count -> total amount (for global booking modal)
document.addEventListener('DOMContentLoaded', function () {
    var modalPassengers = document.getElementById('modalPassengers');
    var totalAmount = document.getElementById('totalAmount');
    if (modalPassengers && totalAmount) {
        modalPassengers.addEventListener('input', function () {
            var pax = parseInt(this.value, 10) || 1;
            var base = typeof currentBookingBasePrice !== 'undefined' ? currentBookingBasePrice : 0;
            totalAmount.value = (base * pax).toLocaleString('en-IN');
        });
    }
});

document.addEventListener('click', function (e) {
    const editBtn = e.target.closest('.edit-trip-btn');
    if (editBtn) {
        const data = editBtn.dataset;
        openEditModal(data.id, data.dest, data.date, data.transport, data.stay, data.passengers);
    }
});

function openEditModal(id, destName, date, transport, stay, passengers) {
    const form = document.getElementById('edit-booking-form');
    if (!form) return;

    form.action = `/bookings/edit/${id}/`;

    const destDisplay = document.getElementById('edit-dest-display');
    const dateInput = document.getElementById('edit-date');
    const passengerInput = document.getElementById('edit-passengers');
    const transportSelect = document.getElementById('edit-transport');
    const staySelect = document.getElementById('edit-stay');

    if (destDisplay) destDisplay.textContent = `📍 ${destName}`;
    if (dateInput) {
        dateInput.value = date;
        const today = new Date().toISOString().split('T')[0];
        dateInput.setAttribute('min', today);
    }
    if (passengerInput) passengerInput.value = passengers;
    if (transportSelect) transportSelect.value = transport;
    if (staySelect) staySelect.value = stay;

    if (typeof toggleModal === 'function') toggleModal('edit-booking-modal');
}
