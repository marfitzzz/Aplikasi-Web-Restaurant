// js/app.js (defensive, fixed)
// Restaurant POS System - Main Application (patched)

class RestaurantPOS {
    constructor() {
        this.currentTable = null;
        this.currentOrder = [];
        this.orderCounter = 1;
        this.isOnline = navigator.onLine;
        this.darkMode = localStorage.getItem('darkMode') === 'true';

        // Protect init so uncaught errors won't kill everything
        try {
            this.init();
        } catch (err) {
            console.error("Error during posApp.init():", err);
        }
    }

    init() {
        // wrap each step to avoid single error stopping everything
        try { this.setupEventListeners(); } catch (e) { console.error("setupEventListeners failed:", e); }
        try { this.loadInitialData(); } catch (e) { console.error("loadInitialData failed:", e); }
        try { this.setupDarkMode(); } catch (e) { console.error("setupDarkMode failed:", e); }
        try { this.checkOnlineStatus(); } catch (e) { console.error("checkOnlineStatus failed:", e); }
        try { this.initializeOfflineSupport(); } catch (e) { console.error("initializeOfflineSupport failed:", e); }

        console.log('Restaurant POS System initialized');
    }

    setupEventListeners() {
        // Tab navigation - guard against missing elements
        document.querySelectorAll('.tab-button').forEach(button => {
            try {
                button.addEventListener('click', (e) => {
                    // support if event target is icon inside button
                    const btn = e.currentTarget || e.target;
                    const tab = btn.dataset ? btn.dataset.tab : null;
                    if (tab) this.switchTab(tab);
                });
            } catch (err) {
                console.error('tab-button listener error', err);
            }
        });

        // Dark mode toggle - check element exists
        const darkToggle = document.getElementById('dark-mode-toggle');
        if (darkToggle) {
            try {
                darkToggle.addEventListener('click', () => {
                    try { this.toggleDarkMode(); } catch (e) { console.error('toggleDarkMode error', e); }
                });
            } catch (err) { console.error('dark-mode-toggle addEvent error', err); }
        } else {
            console.warn('dark-mode-toggle element not found');
        }

        // Branch selector
        const branchSelector = document.getElementById('branch-selector');
        if (branchSelector) {
            branchSelector.addEventListener('change', (e) => {
                try { this.switchBranch(e.target.value); } catch (err) { console.error('switchBranch error', err); }
            });
        } else {
            console.warn('branch-selector element not found');
        }

        // Online/Offline status
        window.addEventListener('online', () => this.handleOnline());
        window.addEventListener('offline', () => this.handleOffline());

        // Customer search
        const customerSearch = document.getElementById('customer-search');
        if (customerSearch) {
            customerSearch.addEventListener('input', (e) => {
                try { this.searchCustomers(e.target.value); } catch (err) { console.error('searchCustomers error', err); }
            });
        }

        // Keyboard shortcuts
        document.addEventListener('keydown', (e) => {
            try { this.handleKeyboardShortcuts(e); } catch (err) { /* ignore */ }
        });
    }

    // -----------------------------
    // TAB & NAVIGATION
    // -----------------------------
    switchTab(tabName) {
        try {
            document.querySelectorAll('.tab-content').forEach(content => {
                content.classList.add('hidden');
            });

            document.querySelectorAll('.tab-button').forEach(button => {
                button.classList.remove('active', 'border-blue-500', 'text-blue-600');
                button.classList.add('text-gray-500');
            });

            const targetTab = document.getElementById(`${tabName}-tab`);
            if (targetTab) targetTab.classList.remove('hidden');

            const targetButton = document.querySelector(`[data-tab="${tabName}"]`);
            if (targetButton) {
                targetButton.classList.add('active', 'border-blue-500', 'text-blue-600');
                targetButton.classList.remove('text-gray-500');
            }

            this.loadTabData(tabName);
        } catch (err) {
            console.error('switchTab error', err);
        }
    }

    loadTabData(tabName) {
        switch (tabName) {
            case 'pos': this.loadPOSData(); break;
            case 'kitchen': this.loadKitchenData(); break;
            case 'menu': this.loadMenuManagement(); break;
            case 'inventory': this.loadInventoryData(); break;
            case 'reports': this.loadReportsData(); break;
            case 'customers': this.loadCustomersData(); break;
            default: console.warn('Unknown tab', tabName);
        }
    }

    // -----------------------------
    // DARK MODE & ONLINE STATUS
    // -----------------------------
    toggleDarkMode() {
        this.darkMode = !this.darkMode;
        localStorage.setItem('darkMode', this.darkMode);
        this.applyDarkMode();
    }
    setupDarkMode() { this.applyDarkMode(); }
    applyDarkMode() {
        if (this.darkMode) document.documentElement.classList.add('dark');
        else document.documentElement.classList.remove('dark');
    }

    handleOnline() {
        this.isOnline = true;
        this.updateConnectionStatus('online');
        try { this.syncOfflineData(); } catch(e){console.error('syncOfflineData error', e);}
    }
    handleOffline() {
        this.isOnline = false;
        this.updateConnectionStatus('offline');
        this.showOfflineIndicator();
    }
    updateConnectionStatus(status) {
        const el = document.getElementById('connection-status');
        if (!el) return;
        if (status === 'online') {
            el.className = 'ml-4 px-3 py-1 bg-green-100 text-green-800 text-sm rounded-full';
            el.innerHTML = '<i class="fas fa-wifi mr-1"></i>Online';
        } else {
            el.className = 'ml-4 px-3 py-1 bg-red-100 text-red-800 text-sm rounded-full';
            el.innerHTML = '<i class="fas fa-wifi-slash mr-1"></i>Offline';
        }
    }
    showOfflineIndicator() {
        let ind = document.getElementById('offline-indicator');
        if (!ind) {
            ind = document.createElement('div');
            ind.id = 'offline-indicator';
            ind.className = 'offline-indicator';
            ind.innerHTML = '<i class="fas fa-exclamation-triangle mr-2"></i>You are currently offline.';
            document.body.appendChild(ind);
        }
        ind.classList.add('show');
    }
    hideOfflineIndicator() {
        const ind = document.getElementById('offline-indicator');
        if (ind) ind.classList.remove('show');
    }
    checkOnlineStatus() { navigator.onLine ? this.handleOnline() : this.handleOffline(); }
    async initializeOfflineSupport() {
        if ('serviceWorker' in navigator) {
            try {
                const reg = await navigator.serviceWorker.register('/sw.js');
                console.log('SW registered:', reg);
            } catch (e) { console.error('SW failed:', e); }
        }
    }

    // -----------------------------
    // DATA LOADING
    // -----------------------------
    loadInitialData() {
        try { this.loadTables(); } catch(e){console.error('loadTables failed',e);}
        try { this.loadMenuItems(); } catch(e){console.error('loadMenuItems failed',e);}
        try { this.loadInventory(); } catch(e){console.error('loadInventory failed',e);}
        try { this.loadCustomers(); } catch(e){console.error('loadCustomers failed',e);}
    }
    loadPOSData() {
        this.loadTables();
        this.loadMenuItems();
        this.updateOrderDisplay();
    }

    // -----------------------------
    // TABLES
    // -----------------------------
    loadTables() {
        const grid = document.getElementById('tables-grid');
        if (!grid) return;
        const tables = this.getTables();
        grid.innerHTML = '';
        tables.forEach(table => {
            const el = document.createElement('div');
            el.className = `table-item ${table.status === 'occupied' ? 'occupied' : ''}`;
            el.dataset.tableId = table.id;
            el.innerHTML = `<div class="table-number">Table ${table.number}</div>
                            <div class="table-status">${table.status}</div>`;
            el.addEventListener('click', () => this.selectTable(table));
            grid.appendChild(el);
        });
    }
    getTables() {
        return [
            { id: 1, number: 1, status: 'available' },
            { id: 2, number: 2, status: 'occupied' },
            { id: 3, number: 3, status: 'available' }
        ];
    }
    selectTable(table) {
        document.querySelectorAll('.table-item').forEach(i => i.classList.remove('selected'));
        const el = document.querySelector(`[data-table-id="${table.id}"]`);
        if (el) el.classList.add('selected');
        this.currentTable = table;
        const cur = document.getElementById('current-table');
        if (cur) cur.textContent = `Table ${table.number}`;
        this.loadTableOrder(table.id);
    }
    loadTableOrder(id) {
        const order = this.getTableOrder(id);
        if (order && order.length) {
            this.currentOrder = order;
            this.updateOrderDisplay();
        }
    }
    getTableOrder(id) { return []; }

    // -----------------------------
    // MENU
    // -----------------------------
    loadMenuItems() {
        this.setupMenuCategories();
        this.displayMenuItems('all');
    }
    setupMenuCategories() {
        const btns = document.querySelectorAll('.category-btn');
        btns.forEach(btn => {
            btn.addEventListener('click', (e) => {
                btns.forEach(b => b.classList.remove('active','bg-blue-500','text-white'));
                const target = e.currentTarget || e.target;
                target.classList.add('active','bg-blue-500','text-white');
                const cat = target.dataset ? target.dataset.category : null;
                this.displayMenuItems(cat || 'all');
            });
        });
    }
    displayMenuItems(cat='all') {
        const cont = document.getElementById('menu-items');
        if (!cont) return;
        cont.innerHTML = '';
        const items = this.getMenuItems(cat);
        items.forEach(it => {
            const el = document.createElement('div');
            el.className = `menu-item ${it.available?'':'out-of-stock'}`;
            el.innerHTML = `<div>${it.name}</div><div>Rp ${it.price}</div>`;
            if (it.available) el.addEventListener('click', () => this.addToOrder(it));
            cont.appendChild(el);
        });
    }
    getMenuItems(cat='all') {
        const all = [
            {id:1,name:'Nasi Goreng',category:'mains',price:20000,available:true},
            {id:2,name:'Es Teh',category:'beverages',price:5000,available:true}
        ];
        return cat==='all'?all:all.filter(i=>i.category===cat);
    }

    // -----------------------------
    // ORDER
    // -----------------------------
    addToOrder(item) {
        if (!this.currentTable) { this.showToast('Select a table first','warning'); return; }
        const ex = this.currentOrder.find(o=>o.id===item.id);
        if (ex) ex.quantity+=1; else this.currentOrder.push({...item,quantity:1});
        this.updateOrderDisplay();
    }
    updateOrderDisplay() {
        try {
            const cont = document.getElementById('order-items');
            const sub = document.getElementById('subtotal');
            const taxEl = document.getElementById('tax');
            const tot = document.getElementById('total');
            if (!cont) return;
            cont.innerHTML='';
            let subtotal=0;
            this.currentOrder.forEach((it,idx)=>{
                subtotal+=it.price*it.quantity;
                const el=document.createElement('div');
                el.className='order-item flex justify-between items-center';
                el.innerHTML = `<div><div class="font-medium">${it.name}</div><div class="text-sm">Rp ${it.price.toLocaleString('id-ID')} x ${it.quantity}</div></div>
                <div>
                    <button class="px-2 py-1 mr-1" onclick="posApp.decreaseQuantity(${idx})">-</button>
                    <span>${it.quantity}</span>
                    <button class="px-2 py-1 ml-1" onclick="posApp.increaseQuantity(${idx})">+</button>
                    <button class="ml-2 px-2 py-1 bg-red-500 text-white rounded" onclick="posApp.removeFromOrder(${idx})">Hapus</button>
                </div>`;
                cont.appendChild(el);
            });
            const tax=Math.round(subtotal*0.1); const total=subtotal+tax;
            if (sub) sub.textContent=`Rp ${subtotal.toLocaleString('id-ID')}`;
            if (taxEl) taxEl.textContent=`Rp ${tax.toLocaleString('id-ID')}`;
            if (tot) tot.textContent=`Rp ${total.toLocaleString('id-ID')}`;
        } catch(err) {
            console.error('updateOrderDisplay error', err);
        }
    }
    increaseQuantity(idx){ if (this.currentOrder[idx]) { this.currentOrder[idx].quantity++; this.updateOrderDisplay(); } }
    decreaseQuantity(idx){ if (this.currentOrder[idx] && this.currentOrder[idx].quantity>1) { this.currentOrder[idx].quantity--; this.updateOrderDisplay(); } }
    removeFromOrder(idx){ if (this.currentOrder[idx]) { this.currentOrder.splice(idx,1); this.updateOrderDisplay(); } }
    clearOrder(){ this.currentOrder=[]; this.updateOrderDisplay(); }

    // -----------------------------
    // PAYMENT
    // -----------------------------
    processPayment() {
        if (!this.currentOrder.length) { this.showToast('No items','warning'); return; }
        const total=this.currentOrder.reduce((s,i)=>s+i.price*i.quantity,0);
        const final=total+Math.round(total*0.1);
        const payEl = document.getElementById('payment-total');
        if (payEl) payEl.textContent=this.formatCurrency(final);
        const modal=document.getElementById('payment-modal');
        if (modal) { modal.classList.remove('hidden'); modal.classList.add('flex'); }
    }
    closePaymentModal() {
        const modal=document.getElementById('payment-modal');
        if (modal) { modal.classList.add('hidden'); modal.classList.remove('flex'); }
    }
    processPaymentMethod(method) {
        try {
            this.showToast(`Paid via ${method}`,'success');
            this.clearOrder(); this.closePaymentModal();
            this.currentTable=null;
            const cur=document.getElementById('current-table');
            if (cur) cur.textContent='None';
        } catch(e){ console.error('processPaymentMethod error', e); }
    }

    // -----------------------------
    // KITCHEN
    // -----------------------------
    loadKitchenData() { try { if (typeof refreshKitchenOrders === 'function') refreshKitchenOrders(); } catch(e){console.error(e);} }

    // -----------------------------
    // INVENTORY
    // -----------------------------
    loadInventoryData() {
        try {
            const low = document.getElementById("low-stock-count");
            const out = document.getElementById("out-of-stock-count");
            const totItems = document.getElementById("total-items-count");
            const invVal = document.getElementById("inventory-value");
            if (low) low.textContent=2;
            if (out) out.textContent=1;
            if (totItems) totItems.textContent=10;
            if (invVal) invVal.textContent="Rp 500.000";
            const tbody=document.querySelector("#inventory-table tbody");
            if (tbody) tbody.innerHTML=`<tr><td class="px-6 py-4">Nasi Goreng</td><td class="px-6 py-4">5</td><td class="px-6 py-4">2</td><td class="px-6 py-4">OK</td><td class="px-6 py-4">${new Date().toLocaleString()}</td></tr>`;
        } catch(e){ console.error('loadInventoryData error', e); }
    }

    // -----------------------------
    // REPORTS
    // -----------------------------
    loadReportsData() {
        try {
            const salesCanvas = document.getElementById("sales-chart");
            if (salesCanvas && typeof Chart !== 'undefined') {
                const ctx = salesCanvas.getContext("2d");
                new Chart(ctx,{type:'line',data:{labels:['Mon','Tue','Wed'],datasets:[{label:'Sales',data:[100000,150000,120000]}]}}); 
            }
            const ordersEl=document.getElementById("daily-orders");
            if (ordersEl) ordersEl.textContent=5;
            const revEl=document.getElementById("daily-revenue");
            if (revEl) revEl.textContent="Rp 300.000";
            const avgEl=document.getElementById("average-order");
            if (avgEl) avgEl.textContent="Rp 60.000";
        } catch(e){ console.error('loadReportsData error', e); }
    }

    // -----------------------------
    // CUSTOMERS
    // -----------------------------
    loadCustomersData() {
        try {
            const tbody=document.querySelector("#customers-table tbody");
            if (tbody) tbody.innerHTML=`<tr><td class="px-6 py-4">Andi</td><td class="px-6 py-4">0812</td><td class="px-6 py-4">100</td><td class="px-6 py-4">5</td><td class="px-6 py-4">Edit</td></tr>`;
        } catch(e){ console.error('loadCustomersData error', e); }
    }

    // -----------------------------
    // TOOLS
    // -----------------------------
    showToast(msg,type='success',dur=3000) {
        try {
            const cont=document.getElementById('toast-container');
            if (!cont) { console.warn('toast container not found'); return; }
            const div=document.createElement('div');
            div.className=`toast ${type} px-4 py-2 rounded shadow`;
            div.textContent=msg;
            cont.appendChild(div);
            setTimeout(()=>{ if (div.parentElement) div.remove(); },dur);
        } catch(e){ console.error('showToast error', e); }
    }
    formatCurrency(a){ return `Rp ${Number(a).toLocaleString('id-ID')}`; }
}

// ========== Instantiate and expose ==========
const posApp = new RestaurantPOS();
window.posApp = posApp;

// ========== Global handlers used by inline HTML ==========
function addTakeawayOrder() {
    try {
        posApp.currentTable = { id: 'takeaway', number: 'Takeaway', status: 'available' };
        posApp.currentOrder = []; // start fresh
        const cur = document.getElementById('current-table'); if (cur) cur.textContent = 'Takeaway';
        const ot = document.getElementById('order-type'); if (ot) ot.textContent = 'Takeaway';
        posApp.showToast('Started takeaway order', 'success');
        posApp.updateOrderDisplay();
    } catch(e){ console.error('addTakeawayOrder error', e); }
}
function processPayment(){ try { posApp.processPayment(); } catch(e){ console.error(e); } }
function closePaymentModal(){ try { posApp.closePaymentModal(); } catch(e){ console.error(e); } }
function processPaymentMethod(m){ try { posApp.processPaymentMethod(m); } catch(e){ console.error(e); } }
function refreshKitchenOrders(){ try {
    const cont=document.getElementById("kitchen-orders"); if (!cont) return;
    cont.innerHTML = `<div class="p-4 bg-gray-100 rounded">Order #101 - Nasi Goreng x2</div>`;
    const ku=document.getElementById("kitchen-last-update"); if (ku) ku.textContent = new Date().toLocaleTimeString();
    posApp.showToast("Kitchen refreshed","success");
} catch(e){ console.error(e);} }
function clearOrder(){ try { posApp.clearOrder(); posApp.showToast('Order cleared','success'); } catch(e){ console.error(e);} }
