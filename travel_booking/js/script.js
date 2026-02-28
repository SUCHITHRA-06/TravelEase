// 1. Data and State
const destinations = [
    { id: 1, name: "Taj Mahal, Agra", price: 100000, category: "Heritage", rating: 4.9, desc: "A symbol of eternal love and breathtaking marble architecture.", img: "https://www.udantravel.com/upload/udan65410india-best-places-to-visit-agra.jpg" },
    { id: 2, name: "India Gate, Delhi", price: 90000, category: "Landmark", rating: 4.7, desc: "A majestic war memorial located in the heart of the capital.", img: "https://media-cdn.tripadvisor.com/media/attractions-splice-spp-674x446/0f/c5/e8/5c.jpg" },
    { id: 3, name: "Red Fort, Delhi", price: 100000, category: "Heritage", rating: 4.6, desc: "A historic fort made of red sandstone, reflecting Mughal grandeur.", img: "https://static.tripzilla.in/media/1496/conversions/960px-Delhi_Red_fort-w1024.webp" },
    { id: 4, name: "Qutab Minar, Delhi", price: 99000, category: "Heritage", rating: 4.5, desc: "The tallest brick minaret in the world, a masterpiece of Indo-Islamic art.", img: "https://dynamic-media-cdn.tripadvisor.com/media/photo-o/08/b7/1f/31/qutab-minar.jpg?w=1100&h=-1&s=1" },
    { id: 5, name: "Jatayu Earth's Center, Kerala", price: 20000, category: "Adventure", rating: 4.8, desc: "A massive bird sculpture offering stunning views and adventure activities.", img: "https://www.adameshandbook.com/wp-content/uploads/2020/01/jatayu-1.jpg" },
    { id: 6, name: "Munnar, Kerala", price: 14000, category: "Nature", rating: 4.9, desc: "Lush green tea plantations and misty mountains in God's Own Country.", img: "https://s7ap1.scene7.com/is/image/incredibleindia/tea%20gardens-munnar-kerala-hero?qlt=82&ts=1726672841418" },
    { id: 7, name: "Hampi, Goa", price: 40000, category: "Heritage", rating: 4.7, desc: "Explore the ancient ruins of the Vijayanagara Empire amidst boulders.", img: "https://dynamic-media.tacdn.com/media/photo-o/30/44/e7/24/caption.jpg?w=1100&h=800&s=1" },
    { id: 8, name: "Kullu Manali, Himachal Pradesh", price: 70000, category: "Adventure", rating: 4.8, desc: "Snow-capped peaks and river rafting in the lap of the Himalayas.", img: "https://www.gohimalayas.com/images/shimla-manali/shimla-kullu-manali-tour-1.jpg" },
    { id: 9, name: "Vagamon, Kerala", price: 10000, category: "Nature", rating: 4.6, desc: "A serene hill station known for its pine forests and glass bridge.", img: "https://www.treebo.com/blog/wp-content/uploads/2023/12/Vagamon-Glass-Bridge--1024x675.jpg" },
    { id: 10, name: "Golden Temple, Amritsar", price: 90000, category: "Spiritual", rating: 4.9, desc: "The holiest shrine of Sikhism, famous for its golden architecture and service.", img: "https://static.wixstatic.com/media/3417b6_9d136d18669d49d6ae8315c01402a94d~mv2.jpg" },
    { id: 11, name: "Pampore, Jammu Kashmir", price: 50000, category: "Nature", rating: 4.7, desc: "Known for its beautiful saffron fields and picturesque landscapes.", img: "https://wanderon-images.gumlet.io/blogs/new/2024/09/pampore-srinagar.jpg" },
    { id: 12, name: "Andaman Nicobar Island", price: 21000, category: "Island", rating: 4.8, desc: "Pristine white-sand beaches and world-class scuba diving spots.", img: "https://saishishirtours.in/wp-content/uploads/2024/08/Andaman-Islands.webp" },
    { id: 13, name: "Dandeli, Karnataka", price: 10000, category: "Adventure", rating: 4.5, desc: "A hub for river rafting, wildlife sightings, and jungle camping.", img: "https://tourdefarm.in/wp-content/uploads/2021/01/Dandeli-wildlife-sanctuary-1.jpg" },
    { id: 14, name: "Hawa Mahal, Rajasthan", price: 25000, category: "Heritage", rating: 4.7, desc: "The 'Palace of Winds' with its unique 953 small windows (jharokhas).", img: "https://c7.alamy.com/comp/J6326J/hawa-mahal-is-a-beautiful-palace-in-jaipur-pink-city-rajasthan-also-J6326J.jpg" },
    { id: 15, name: "Lotus Temple, New Delhi", price: 60000, category: "Spiritual", rating: 4.6, desc: "A Bahá'í House of Worship known for its flowerlike shape.", img: "https://file.bahai.media/b/b9/Lotus_temple.jpg" },
    { id: 16, name: "Isha Temple, Coimbatore", price: 9000, category: "Spiritual", rating: 4.8, desc: "A center for yoga and home to the majestic Adiyogi statue.", img: "https://reachcoimbatore.com/uploads/images/202508/image_870x_688dd73c86f51.jpg" }
];

let currentUser = JSON.parse(localStorage.getItem('currentUser')) || null;
// Normalize email if user exists
if (currentUser && currentUser.email) currentUser.email = currentUser.email.toLowerCase();

function getBookings() {
    const stored = localStorage.getItem('bookings');
    return stored ? JSON.parse(stored) : [];
}
let bookings = getBookings();
let tempBooking = null;
let editModeId = null;
let currentBasePrice = 0;

// 2. Initialization
document.addEventListener('DOMContentLoaded', () => {
    // Shared initializations
    updateUI();
    setupEventListeners();

    // Page-specific initializations
    const path = window.location.pathname;
    const page = path.split("/").pop() || 'index.html';

    if (page === 'index.html' || page === '') {
        displayDestinations(destinations.slice(0, 4)); // Show featured only on home
    } else if (page === 'destinations.html') {
        const savedSearch = sessionStorage.getItem('search_term');
        if (savedSearch) {
            const term = savedSearch.toLowerCase();
            const filtered = destinations.filter(d => d.name.toLowerCase().includes(term));
            displayDestinations(filtered);
            const searchInput = document.getElementById('destSearch');
            if (searchInput) searchInput.value = savedSearch;
            sessionStorage.removeItem('search_term');
        } else {
            displayDestinations(destinations);
        }
    } else if (page === 'trips.html') {
        renderTrips();
    }

    // Set min date for all date inputs to today
    const today = new Date().toISOString().split('T')[0];
    document.querySelectorAll('input[type="date"]').forEach(input => {
        input.setAttribute('min', today);
    });

    observeElements();
});

// Navigation highlighting is now handled by hardcoded active classes in HTML files.
function setupEventListeners() {
    const bForm = document.getElementById('modal-booking-form');
    if (bForm) bForm.addEventListener('submit', handleBookingSubmit);

    const pForm = document.getElementById('payment-form');
    if (pForm) pForm.addEventListener('submit', handlePaymentSubmit);

    const lForm = document.getElementById('login-form');
    if (lForm) lForm.addEventListener('submit', handleLogin);

    // Live price calculation for modal
    const passengerInput = document.getElementById('modalPassengers');
    if (passengerInput) {
        passengerInput.addEventListener('input', updateLivePrice);
    }
}

// 4. Booking Logic
function updateLivePrice() {
    const paxInput = document.getElementById('modalPassengers');
    const totalInput = document.getElementById('totalAmount');
    if (!paxInput || !totalInput) return;

    const passengers = parseInt(paxInput.value) || 1;
    const total = currentBasePrice * passengers;
    totalInput.value = total.toLocaleString('en-IN');
}

function directBook(tripData) {
    if (!currentUser) return;
    const currentBookings = getBookings();
    const newTrip = { id: Date.now(), userEmail: currentUser.email.toLowerCase(), ...tripData };
    currentBookings.push(newTrip);
    localStorage.setItem('bookings', JSON.stringify(currentBookings));
    bookings = currentBookings;

    if (window.location.pathname.includes('trips.html')) {
        renderTrips();
    }

    if (confirm("Trip successfully added! View your trips now?")) {
        window.location.href = 'trips.html';
    }
}

function validateTransport() {
    const from = document.getElementById('tFrom')?.value.trim();
    const to = document.getElementById('tTo')?.value.trim();
    const mode = document.getElementById('tMode')?.value;
    const date = document.getElementById('tDate')?.value;
    const passengers = document.getElementById('tPassengers')?.value;
    const errorDisplay = document.getElementById('tError');

    if (!from || !to || !mode || !date) {
        if (errorDisplay) errorDisplay.innerText = "Error: All transportation fields are required.";
        return;
    }
    if (from.toLowerCase() === to.toLowerCase()) {
        if (errorDisplay) errorDisplay.innerText = "Error: Origin and Destination cannot be the same.";
        return;
    }
    if (!currentUser) {
        alert("Please login first to add a trip.");
        toggleModal('login-modal');
        return;
    }

    directBook({
        destination: `${from} to ${to}`,
        transport: mode,
        accommodation: "Not selected",
        date: date,
        passengers: passengers,
        total: 5000 * passengers // Mock price for transport
    });
    if (errorDisplay) errorDisplay.innerText = "";
    toggleModal('transport-modal');
}

function validateAccommodation() {
    const loc = document.getElementById('aLoc')?.value.trim();
    const checkIn = document.getElementById('aIn')?.value;
    const checkOut = document.getElementById('aOut')?.value;
    const guests = document.getElementById('aGuests')?.value;
    const type = document.getElementById('aType')?.value;
    const errorDisplay = document.getElementById('aError');

    if (!loc || !checkIn || !checkOut || !guests) {
        if (errorDisplay) errorDisplay.innerText = "Error: Please specify location, check-in, check-out, and guests.";
        return;
    }
    if (new Date(checkOut) < new Date(checkIn)) {
        if (errorDisplay) errorDisplay.innerText = "Error: Check-out date must be on or after check-in.";
        return;
    }
    if (!currentUser) {
        alert("Please login first to book a stay.");
        toggleModal('login-modal');
        return;
    }

    directBook({
        destination: `Stay in ${loc}`,
        transport: "Not selected",
        accommodation: `${type} (${guests} Guests)`,
        date: checkIn,
        passengers: guests,
        total: 3000 * parseInt(guests, 10) // Mock price for stay
    });
    if (errorDisplay) errorDisplay.innerText = "";
    toggleModal('accommodation-modal');
}

// 5. UI Display & Search
function displayDestinations(data) {
    const grid = document.getElementById('dest-grid');
    if (!grid) return;
    grid.innerHTML = data.map(dest => `
        <div class="card reveal">
            <div class="card-image-wrap">
                <img src="${dest.img}" alt="${dest.name}">
                <span class="category-badge">${dest.category}</span>
            </div>
            <div class="card-body">
                <div class="card-header">
                    <h3>${dest.name}</h3>
                    <div class="rating">⭐ ${dest.rating}</div>
                </div>
                <p class="dest-desc">${dest.desc}</p>
                <div class="card-footer">
                    <span class="price">₹${dest.price.toLocaleString('en-IN')}</span>
                    <button onclick="openBooking(${dest.id})" class="btn-main-sm">Book</button>
                </div>
            </div>
        </div>
    `).join('');

    observeElements();
}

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
    const duration = 2000; // 2 seconds
    const frameRate = 1000 / 60; // 60 fps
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

function searchDestinations() {
    const searchInput = document.getElementById('destSearch');
    if (!searchInput) return;

    const term = searchInput.value.toLowerCase();
    const filtered = destinations.filter(d => d.name.toLowerCase().includes(term));

    if (window.location.pathname.includes('destinations.html')) {
        displayDestinations(filtered);
    } else {
        // If on home, redirect to destinations with search term
        sessionStorage.setItem('search_term', term);
        window.location.href = 'destinations.html';
    }
}

function updateUI() {
    const statusDiv = document.getElementById('user-status');
    if (currentUser && statusDiv) {
        statusDiv.innerHTML = `
            <div class="user-profile">
                <span class="user-email">User: ${currentUser.email}</span>
                <button onclick="logout()" class="btn-login logout">Logout</button>
            </div>
        `;
    } else if (statusDiv) {
        statusDiv.innerHTML = `<button onclick="toggleModal('login-modal')" class="btn-login">Login</button>`;
    }
}

// 6. Modals & Flow
function toggleModal(id) {
    const modal = document.getElementById(id);
    if (!modal) return;
    const isOpening = !modal.classList.contains('active');
    modal.classList.toggle('active');
    if (modal.classList.contains('active')) {
        document.body.style.overflow = 'hidden';
        const payErr = document.getElementById('payError');
        if (id === 'payment-modal' && payErr) payErr.textContent = '';
        if (isOpening) {
            modal.addEventListener('click', closeModalOnBackdrop);
        }
    } else {
        document.body.style.overflow = '';
        modal.removeEventListener('click', closeModalOnBackdrop);
    }
}

function closeModalOnBackdrop(e) {
    if (e.target.classList.contains('modal')) {
        e.target.classList.remove('active');
        document.body.style.overflow = '';
        e.target.removeEventListener('click', closeModalOnBackdrop);
    }
}

function openBooking(destId) {
    if (!currentUser) {
        alert("Please login first to book a trip!");
        toggleModal('login-modal');
        return;
    }

    const dest = destinations.find(d => d.id === destId);
    if (!dest) return;

    resetBookingModal();
    currentBasePrice = dest.price;
    const destInput = document.getElementById('book-dest');
    const totalInput = document.getElementById('totalAmount');

    if (destInput) destInput.value = dest.name;
    if (totalInput) totalInput.value = dest.price.toLocaleString('en-IN');

    toggleModal('booking-modal');
}

function handleBookingSubmit(e) {
    e.preventDefault();
    const passengers = parseInt(document.getElementById('modalPassengers').value, 10) || 1;
    const total = currentBasePrice * passengers;

    const tripData = {
        destination: document.getElementById('book-dest').value,
        transport: document.getElementById('transport-select').value,
        accommodation: document.getElementById('accommodation-select').value,
        date: document.getElementById('travel-date').value,
        passengers: passengers,
        total: total
    };

    if (!tripData.transport || !tripData.accommodation || !tripData.date) {
        alert("Please fill in all booking options.");
        return;
    }

    if (editModeId) {
        const currentBookings = getBookings();
        const index = currentBookings.findIndex(b => b.id === editModeId);
        if (index !== -1) {
            currentBookings[index] = { ...currentBookings[index], ...tripData, total };
            localStorage.setItem('bookings', JSON.stringify(currentBookings));
            bookings = currentBookings;
        }
        toggleModal('booking-modal');
        if (window.location.pathname.includes('trips.html')) renderTrips();
        resetBookingModal();
        alert("Trip updated successfully!");
    } else {
        if (!currentUser) return;
        tempBooking = { id: Date.now(), userEmail: currentUser.email.toLowerCase(), ...tripData };
        toggleModal('booking-modal');
        const paySummary = document.getElementById('pay-summary');
        if (paySummary) {
            paySummary.innerText = `Total Amount to Pay: ₹${total.toLocaleString('en-IN')} for ${tempBooking.destination}`;
        }
        toggleModal('payment-modal');
    }
}

function handlePaymentSubmit(e) {
    e.preventDefault();
    const cardNum = document.getElementById('cardNumber')?.value.replace(/\s/g, '');
    const cvv = document.getElementById('cvv')?.value;
    const expiry = document.getElementById('expDate')?.value;
    const error = document.getElementById('payError');

    if (cardNum.length !== 16 || isNaN(cardNum)) {
        if (error) error.innerText = "Error: Card number must be 16 digits.";
        return;
    }
    if (!/^\d{2}\/\d{2}$/.test(expiry)) {
        if (error) error.innerText = "Error: Expiry must be MM/YY.";
        return;
    }
    if (cvv.length !== 3 || isNaN(cvv)) {
        if (error) error.innerText = "Error: CVV must be 3 digits.";
        return;
    }

    const currentBookings = getBookings();
    currentBookings.push(tempBooking);
    localStorage.setItem('bookings', JSON.stringify(currentBookings));
    bookings = currentBookings;

    if (error) error.textContent = '';
    toggleModal('payment-modal');

    alert("Payment Successful! Trip confirmed.");
    tempBooking = null;
    document.getElementById('payment-form')?.reset();
    window.location.href = 'trips.html';
}

// 7. Manage Trips
function renderTrips() {
    const container = document.getElementById('trip-list');
    if (!container) return;

    if (!currentUser) {
        container.innerHTML = `
            <div class="empty-state reveal">
                <p>Please login to view your bookings.</p>
                <button onclick="toggleModal('login-modal')" class="btn-main">Login Now</button>
            </div>
        `;
        observeElements();
        return;
    }

    // Refresh bookings from storage
    bookings = getBookings();
    const userTrips = bookings.filter(b => b.userEmail === currentUser.email.toLowerCase());
    if (userTrips.length === 0) {
        container.innerHTML = `
            <div class="empty-state reveal">
                <div class="empty-icon">🎒</div>
                <h3>No adventures found!</h3>
                <p>Your journey list is empty. Explore our popular destinations to start your next chapter.</p>
                <div class="empty-actions">
                    <a href="destinations.html" class="btn-main">Explore All Destinations</a>
                    <a href="index.html" class="btn-login" style="border: 1px solid var(--primary-500); color: var(--primary-500); margin-top: 1rem; display: inline-block;">Go Back Home</a>
                </div>
            </div>
        `;
        observeElements();
        return;
    }

    container.innerHTML = userTrips.map(trip => {
        const isUpcoming = new Date(trip.date) > new Date();
        const status = isUpcoming ? 'Upcoming' : 'Completed';
        const statusClass = isUpcoming ? 'status-upcoming' : 'status-completed';

        return `
            <div class="trip-card-modern reveal">
                <div class="trip-card-header">
                    <div class="trip-main-info">
                        <span class="trip-id">#TRP-${trip.id.toString().slice(-6)}</span>
                        <h3>📍 ${trip.destination}</h3>
                    </div>
                    <span class="trip-status ${statusClass}">${status}</span>
                </div>
                
                <div class="trip-card-body">
                    <div class="detail-item">
                        <span class="label">📅 Date</span>
                        <span class="value">${trip.date}</span>
                    </div>
                    <div class="detail-item">
                        <span class="label">✈️ Transport</span>
                        <span class="value">${trip.transport}</span>
                    </div>
                    <div class="detail-item">
                        <span class="label">🏨 Stay</span>
                        <span class="value">${trip.accommodation}</span>
                    </div>
                    <div class="detail-item">
                        <span class="label">👥 Passengers</span>
                        <span class="value">${trip.passengers || 1}</span>
                    </div>
                </div>

                <div class="trip-card-footer">
                    <div class="trip-total">
                        Total: <span>₹${(trip.total || 0).toLocaleString('en-IN')}</span>
                    </div>
                    <div class="trip-actions">
                        <button class="btn-action edit" onclick="openEditTrip(${trip.id})">Edit</button>
                        <button class="btn-action cancel" onclick="deleteTrip(${trip.id})">Cancel</button>
                    </div>
                </div>
            </div>
        `;
    }).join('');

    observeElements();
}

function openEditTrip(id) {
    const trip = bookings.find(b => b.id === id);
    if (!trip) return;

    const dest = destinations.find(d => trip.destination.includes(d.name));
    currentBasePrice = dest ? dest.price : (trip.total / trip.passengers);

    editModeId = id;
    const destInp = document.getElementById('book-dest');
    const transInp = document.getElementById('transport-select');
    const accInp = document.getElementById('accommodation-select');
    const dateInp = document.getElementById('travel-date');
    const paxInp = document.getElementById('modalPassengers');
    const totInp = document.getElementById('totalAmount');

    if (destInp) destInp.value = trip.destination;
    if (transInp) transInp.value = trip.transport;
    if (accInp) accInp.value = trip.accommodation;
    if (dateInp) dateInp.value = trip.date;
    if (paxInp) paxInp.value = trip.passengers || 1;
    if (totInp) totInp.value = (trip.total || 0).toLocaleString('en-IN');

    toggleModal('booking-modal');
}

function deleteTrip(id) {
    if (confirm("Are you sure you want to cancel this trip?")) {
        const currentBookings = getBookings();
        const updated = currentBookings.filter(b => b.id !== id);
        localStorage.setItem('bookings', JSON.stringify(updated));
        bookings = updated;
        renderTrips();
    }
}

function resetBookingModal() {
    editModeId = null;
    document.getElementById('modal-booking-form')?.reset();
}

// 8. Auth & Extras
function handleLogin(e) {
    e.preventDefault();
    const emailInput = document.getElementById('login-email');
    if (!emailInput) return;

    const email = emailInput.value.trim().toLowerCase();
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

    if (!emailRegex.test(email)) {
        alert("Please enter a valid email address.");
        return;
    }

    currentUser = { email: email };
    localStorage.setItem('currentUser', JSON.stringify(currentUser));
    updateUI();
    toggleModal('login-modal');
    if (window.location.pathname.includes('trips.html')) renderTrips();
}

function logout() {
    localStorage.removeItem('currentUser');
    currentUser = null;
    window.location.href = 'index.html';
}

function submitFeedback() {
    const name = document.getElementById('fbName')?.value.trim();
    const msg = document.getElementById('fbMsg')?.value.trim();
    if (!name || !msg) {
        alert("Please fill out both name and feedback message.");
        return;
    }
    alert(`Thank you, ${name}! Your feedback has been received.`);
    document.getElementById('fbForm')?.reset();
}

