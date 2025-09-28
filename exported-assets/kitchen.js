function refreshKitchenOrders() {
    const container = document.getElementById("kitchen-orders");
    if (!container) return;

    container.innerHTML = "";
    const sampleOrders = [
        { table: "Table 1", items: ["Nasi Goreng", "Es Teh"], status: "Cooking" },
        { table: "Table 2", items: ["Mie Ayam"], status: "Ready" }
    ];

    sampleOrders.forEach(order => {
        const card = document.createElement("div");
        card.className = "p-4 bg-gray-100 dark:bg-gray-700 rounded shadow";
        card.innerHTML = `
            <h3 class="font-bold">${order.table}</h3>
            <p>${order.items.join(", ")}</p>
            <span class="text-sm text-blue-500">${order.status}</span>
        `;
        container.appendChild(card);
    });

    document.getElementById("kitchen-last-update").textContent =
        new Date().toLocaleTimeString();
    posApp.showToast("Kitchen orders refreshed", "success");
}
