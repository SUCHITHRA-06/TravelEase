console.log('script.js loaded and executing...');

document.addEventListener('DOMContentLoaded', () => {
    console.log('DOMContentLoaded fired');

    setupScrollProgress();
    setupEventListeners();

    // Set min date for date inputs
    const today = new Date().toISOString().split('T')[0];
    document.querySelectorAll('input[type="date"]').forEach(input => {
        input.setAttribute('min', today);
    });

    // Start reveal and image handling
    initReveal();
    handleImageLoad();
    handleDjangoMessages();

    // FORCE REVEAL after 3 seconds in case of catastrophic JS failure or image blocker
    setTimeout(() => {
        console.log('Safety reveal triggered');
        document.querySelectorAll('.reveal, .stat').forEach(el => {
            el.classList.add('visible');
            el.style.opacity = '1';
            el.style.transform = 'translateY(0)';
            if (el.classList.contains('stat')) {
                el.querySelectorAll('.counter').forEach(c => runCountersInElement(c));
            }
        });
    }, 3000);
});

// Image Reliability & Fallback
function handleImageLoad() {
    console.log('Initializing handleImageLoad');
    const fallbackImage = 'https://images.unsplash.com/photo-1501785888041-af3ef285b470?q=80&w=800&auto=format&fit=crop';

    const processImg = (img) => {
        if (img.dataset.handled) return;
        img.dataset.handled = 'true';

        const setVisible = () => {
            img.classList.add('loaded');
            const card = img.closest('.card');
            if (card) {
                card.classList.add('loaded', 'visible');
            }
        };

        const errorFunc = () => {
            console.log('Image error, applying fallback:', img.src);
            if (img.src !== fallbackImage) {
                img.src = fallbackImage;
                img.onload = setVisible;
                img.onerror = setVisible;
            } else {
                setVisible();
            }
        };

        if (img.complete) {
            if (img.naturalWidth > 0) setVisible();
            else errorFunc();
        } else {
            img.onload = setVisible;
            img.onerror = errorFunc;
        }

        // Timeout fallback
        setTimeout(() => {
            if (!img.classList.contains('loaded')) {
                console.log('Image timeout, forcing fallback');
                errorFunc();
            }
        }, 5000);
    };

    document.querySelectorAll('img').forEach(processImg);

    // Observer for lazy-loaded images or dynamic content
    const observer = new MutationObserver((mutations) => {
        mutations.forEach(mu => {
            mu.addedNodes.forEach(node => {
                if (node.tagName === 'IMG') processImg(node);
                if (node.querySelectorAll) node.querySelectorAll('img').forEach(processImg);
            });
        });
    });
    observer.observe(document.body, { childList: true, subtree: true });
}

// Scroll Reveal Logic
function initReveal() {
    console.log('Initializing initReveal');
    const reveals = document.querySelectorAll('.reveal, .stat');

    const checkVisibility = () => {
        const trigger = window.innerHeight * 0.95;
        reveals.forEach(el => {
            if (el.classList.contains('visible')) return;
            const top = el.getBoundingClientRect().top;
            if (top < trigger) {
                el.classList.add('visible');
                if (el.classList.contains('stat')) {
                    el.querySelectorAll('.counter').forEach(c => runCountersInElement(c));
                }
            }
        });
    };

    if ('IntersectionObserver' in window) {
        const observer = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    entry.target.classList.add('visible');
                    if (entry.target.classList.contains('stat')) {
                        entry.target.querySelectorAll('.counter').forEach(c => runCountersInElement(c));
                    }
                    observer.unobserve(entry.target);
                }
            });
        }, { threshold: 0.05, rootMargin: '0px 0px 100px 0px' });
        reveals.forEach(r => observer.observe(r));
    }

    window.addEventListener('scroll', checkVisibility);
    checkVisibility(); // Initial check
    setTimeout(checkVisibility, 500);
    setTimeout(checkVisibility, 2000);
}

// Counters
function runCountersInElement(counter) {
    if (!counter || counter.dataset.started) return;
    counter.dataset.started = 'true';
    console.log('Starting counter for:', counter.dataset.target);

    const targetString = counter.getAttribute('data-target') || "0";
    const target = parseInt(targetString.replace(/,/g, '')) || 0;
    const duration = 2000;
    const step = target / (duration / 16);
    let current = 0;

    const update = () => {
        current += step;
        if (current < target) {
            counter.innerText = Math.floor(current).toLocaleString();
            requestAnimationFrame(update);
        } else {
            counter.innerText = target.toLocaleString() + (targetString.includes('+') ? '+' : '');
        }
    };
    requestAnimationFrame(update);
}

// Modal handling
function toggleModal(id) {
    const modal = document.getElementById(id);
    if (!modal) return;
    modal.classList.toggle('active');
    document.body.style.overflow = modal.classList.contains('active') ? 'hidden' : '';
}

window.addEventListener('click', (e) => {
    if (e.target.classList.contains('modal')) {
        e.target.classList.remove('active');
        document.body.style.overflow = '';
    }
});

// Booking Modal Logic
var currentBookingBasePrice = 0;
function openBooking(destId) {
    console.log('Opening booking for ID:', destId);
    if (typeof window.USER_LOGGED_IN !== 'undefined' && !window.USER_LOGGED_IN) {
        toggleModal('login-modal');
        showToast('Please login first to book a trip.', 'warning');
        return;
    }

    const source = (typeof destinations !== 'undefined' && destinations.length > 0) ? destinations : (typeof destinationsData !== 'undefined' ? destinationsData : []);
    const dest = source.find(d => d.id === destId);

    if (!dest) {
        console.warn('Destination not found in initial arrays, searching DOM data...');
        const dataEl = document.getElementById(`dest-data-${destId}`);
        if (dataEl) {
            currentBookingBasePrice = parseFloat(dataEl.dataset.price) || 0;
            document.getElementById('book-dest').value = dataEl.dataset.name;
        } else {
            console.error('Destination totally not found');
            return;
        }
    } else {
        currentBookingBasePrice = parseFloat(dest.price) || 0;
        document.getElementById('book-dest').value = dest.name;
    }

    document.getElementById('book-dest-id').value = destId;
    document.getElementById('totalAmount').value = currentBookingBasePrice.toLocaleString('en-IN');

    const passengers = document.getElementById('modalPassengers');
    if (passengers) passengers.value = 1;

    toggleModal('booking-modal');
}

// Global Event Listeners
function setupEventListeners() {
    const passengers = document.getElementById('modalPassengers');
    const totalAmount = document.getElementById('totalAmount');
    if (passengers && totalAmount) {
        passengers.addEventListener('input', () => {
            const pax = parseInt(passengers.value) || 1;
            totalAmount.value = (currentBookingBasePrice * pax).toLocaleString('en-IN');
        });
    }

    const paymentForm = document.getElementById('payment-form');
    if (paymentForm) {
        paymentForm.addEventListener('submit', (e) => {
            e.preventDefault();
            const mainForm = document.getElementById('global-booking-form');
            if (mainForm) mainForm.submit();
        });
    }

    const openPayment = document.getElementById('open-payment-modal');
    if (openPayment) {
        openPayment.addEventListener('click', () => {
            toggleModal('booking-modal');
            toggleModal('payment-modal');
        });
    }
}

function handleDjangoMessages() {
    document.querySelectorAll('.django-message').forEach(el => {
        showToast(el.dataset.text, el.dataset.tags);
    });
}

function showToast(message, type = 'info') {
    const container = document.getElementById('toastContainer');
    if (!container) return;
    const toast = document.createElement('div');
    toast.className = `toast ${type}`;
    const icons = { success: '✅', error: '❌', info: 'ℹ️', warning: '⚠️' };
    toast.innerHTML = `<span>${icons[type] || '✨'}</span> ${message}`;
    container.appendChild(toast);
    setTimeout(() => toast.classList.add('show'), 100);
    setTimeout(() => {
        toast.classList.remove('show');
        setTimeout(() => toast.remove(), 600);
    }, 5000);
}

function setupScrollProgress() {
    const bar = document.getElementById('progressBar');
    if (!bar) return;
    window.addEventListener('scroll', () => {
        const winScroll = document.documentElement.scrollTop;
        const height = document.documentElement.scrollHeight - document.documentElement.clientHeight;
        const scrolled = (winScroll / height) * 100;
        bar.style.width = scrolled + "%";
    });
}
