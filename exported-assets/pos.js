function addTakeawayOrder() {
    posApp.currentTable = { id: "takeaway", number: "Takeaway", status: "available" };
    document.getElementById("current-table").textContent = "Takeaway";
    document.getElementById("order-type").textContent = "Takeaway";
    posApp.showToast("Started takeaway order", "success");
}

function clearOrder() {
    posApp.currentOrder = [];
    posApp.updateOrderDisplay();
    posApp.showToast("Order cleared", "success");
}
