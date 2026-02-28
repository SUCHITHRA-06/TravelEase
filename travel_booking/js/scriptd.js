// ===============================
// TravelEase Destinations Script
// ===============================

// Sample destination data (one image each)



const destinations = [
    { id: 1, name: "Taj Mahal, Agra", price: 100000, category: "Heritage", rating: 4.9, desc: "A symbol of eternal love and breathtaking marble architecture.", img: "https://www.udantravel.com/upload/udan65410india-best-places-to-visit-agra.jpg" },
    { id: 2, name: "India Gate, Delhi", price: 90000, category: "Landmark", rating: 4.7, desc: "A majestic war memorial located in the heart of the capital.", img: "https://media-cdn.tripadvisor.com/media/attractions-splice-spp-674x446/0f/c5/e8/5c.jpg" },
   





];


let selectedDestination = null;

// ===============================
// Load Destinations
// ===============================
function loadDestinations(data = destinations) {
    const grid = document.getElementById("dest-grid");
    grid.innerHTML = "";

    data.forEach(dest => {
        grid.innerHTML += `
            <div class="card">
                <img src="${dest.image}" alt="${dest.name}">
                <div class="card-body">
                    <h3>${dest.name}</h3>
                    <p>Category: ${dest.category}</p>
                    <p>Starting from ₹${dest.price}</p>
                    <button class="btn-main" onclick="openBooking('${dest.name}', ${dest.price})">
                        Book Now
                    </button>
                </div>
            </div>
        `;
    });
}

// ===============================
// Search Function
// ===============================
function searchDestinations() {
    const keyword = document.getElementById("destSearch").value.toLowerCase();

    const filtered = destinations.filter(dest =>
        dest.name.toLowerCase().includes(keyword) ||
        dest.category.toLowerCase().includes(keyword)
    );

    loadDestinations(filtered);
}

// ===============================
// Open Booking Modal
// ===============================
function openBooking(name, price) {
    selectedDestination = { name, price };

    document.getElementById("book-dest").value = name;
    document.getElementById("modalPassengers").value = 1;
    document.getElementById("totalAmount").value = price;

    toggleModal("booking-modal");
}

// ===============================
// Calculate Total Price
// ===============================
document.getElementById("modalPassengers").addEventListener("input", function () {
    const passengers = parseInt(this.value) || 1;
    const total = passengers * selectedDestination.price;
    document.getElementById("totalAmount").value = total;
});

// ===============================
// Booking Form Submit
// ===============================
document.getElementById("modal-booking-form").addEventListener("submit", function (e) {
    e.preventDefault();

    const passengers = document.getElementById("modalPassengers").value;
    const total = document.getElementById("totalAmount").value;

    document.getElementById("pay-summary").innerText =
        `${selectedDestination.name} | Passengers: ${passengers} | Total: ₹${total}`;

    toggleModal("booking-modal");
    toggleModal("payment-modal");
});

// ===============================
// Payment Submit
// ===============================
document.getElementById("payment-form").addEventListener("submit", function (e) {
    e.preventDefault();

    alert("🎉 Payment Successful! Your trip is confirmed.");
    toggleModal("payment-modal");
});

// ===============================
// Login Submit
// ===============================
document.getElementById("login-form").addEventListener("submit", function (e) {
    e.preventDefault();

    document.getElementById("user-status").innerHTML =
        "<span>Welcome User 👋</span>";

    toggleModal("login-modal");
});

// ===============================
// Toggle Modal
// ===============================
function toggleModal(id) {
    const modal = document.getElementById(id);
    modal.style.display =
        modal.style.display === "flex" ? "none" : "flex";
}

// ===============================
// Initial Load
// ===============================
window.onload = function () {
    loadDestinations();
};