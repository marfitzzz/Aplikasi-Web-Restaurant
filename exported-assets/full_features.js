// full_features.js
(function () {
    function ready(fn) {
        if (document.readyState !== "loading") fn();
        else document.addEventListener("DOMContentLoaded", fn);
    }

    ready(function () {
        // Global App Object
        window.posApp = window.posApp || {};
        posApp.orders = {}; // order per table
        posApp.sales = [];  // riwayat penjualan
        posApp.currentTable = null;

        // ---------------------------
        // 1. START ORDER
        // ---------------------------
        posApp.startOrder = function (tableId, isTakeaway = false) {
            posApp.currentTable = tableId;
            if (!posApp.orders[tableId]) {
                posApp.orders[tableId] = [];
            }
            document.getElementById("current-table").textContent = isTakeaway ? "Takeaway" : `Table ${tableId}`;
            posApp.updateOrderDisplay();
            posApp.showToast(`Started order for ${isTakeaway ? "Takeaway" : "Table " + tableId}`, "success");
        };

        // ---------------------------
        // 2. ADD TO ORDER
        // ---------------------------
        posApp.addToOrder = function (item) {
            if (!posApp.currentTable) {
                posApp.showToast("Please select a table or takeaway first!", "error");
                return;
            }
            const order = posApp.orders[posApp.currentTable];
            const existing = order.find(o => o.id === item.id);
            if (existing) {
                existing.quantity++;
            } else {
                order.push({ ...item, quantity: 1 });
            }
            posApp.updateOrderDisplay();
        };

        // ---------------------------
        // 3. UPDATE ORDER DISPLAY
        // ---------------------------
        posApp.updateOrderDisplay = function () {
            const container = document.getElementById("order-items");
            if (!container || !posApp.currentTable) return;
            container.innerHTML = "";
            const order = posApp.orders[posApp.currentTable] || [];
            let total = 0;
            order.forEach((item, idx) => {
                total += item.price * item.quantity;
                const row = document.createElement("div");
                row.className = "flex justify-between items-center border-b py-2";
                row.innerHTML = `
                    <div>
                        <div class="font-medium">${item.name}</div>
                        <div class="text-sm">Rp ${item.price} x ${item.quantity}</div>
                    </div>
                    <div>
                        <button class="decrease px-2 bg-gray-300 rounded">-</button>
                        <button class="increase px-2 bg-gray-300 rounded">+</button>
                        <button class="remove px-2 bg-red-500 text-white rounded">x</button>
                    </div>
                `;
                // Events
                row.querySelector(".increase").addEventListener("click", () => {
                    item.quantity++;
                    posApp.updateOrderDisplay();
                });
                row.querySelector(".decrease").addEventListener("click", () => {
                    if (item.quantity > 1) item.quantity--;
                    else order.splice(idx, 1);
                    posApp.updateOrderDisplay();
                });
                row.querySelector(".remove").addEventListener("click", () => {
                    order.splice(idx, 1);
                    posApp.updateOrderDisplay();
                });
                container.appendChild(row);
            });
            document.getElementById("order-total").textContent = "Rp " + total;
        };

        // ---------------------------
        // 4. CHECKOUT
        // ---------------------------
        posApp.checkout = function () {
            if (!posApp.currentTable) {
                posApp.showToast("No active order!", "error");
                return;
            }
            const order = posApp.orders[posApp.currentTable];
            if (!order || order.length === 0) {
                posApp.showToast("Order is empty!", "error");
                return;
            }
            const total = order.reduce((s, i) => s + i.price * i.quantity, 0);
            posApp.sales.push({
                table: posApp.currentTable,
                items: [...order],
                total,
                time: new Date().toLocaleString(),
            });
            posApp.orders[posApp.currentTable] = [];
            posApp.updateOrderDisplay();
            posApp.showToast(`Checkout successful! Total Rp ${total}`, "success");
            posApp.updateReports();
        };

        // ---------------------------
        // 5. REPORTS
        // ---------------------------
        posApp.updateReports = function () {
            const container = document.getElementById("sales-report");
            if (!container) return;
            container.innerHTML = "";
            let grandTotal = 0;
            posApp.sales.forEach(sale => {
                grandTotal += sale.total;
                const div = document.createElement("div");
                div.className = "border p-2 mb-2 rounded";
                div.innerHTML = `
                    <div><strong>${sale.table}</strong> - ${sale.time}</div>
                    <div>Total: Rp ${sale.total}</div>
                `;
                container.appendChild(div);
            });
            const totalDiv = document.createElement("div");
            totalDiv.className = "font-bold mt-4";
            totalDiv.textContent = "Grand Total: Rp " + grandTotal;
            container.appendChild(totalDiv);
        };

        // ---------------------------
        // 6. TOAST
        // ---------------------------
        posApp.showToast = function (msg, type = "info") {
            const toast = document.createElement("div");
            toast.className = `fixed bottom-4 right-4 px-4 py-2 rounded shadow text-white 
                ${type === "success" ? "bg-green-500" : type === "error" ? "bg-red-500" : "bg-blue-500"}`;
            toast.textContent = msg;
            document.body.appendChild(toast);
            setTimeout(() => toast.remove(), 3000);
        };
    });
})();
