# Create main app.js file
app_js = '''// Restaurant POS System - Main Application
class RestaurantPOS {
    constructor() {
        this.currentTable = null;
        this.currentOrder = [];
        this.orderCounter = 1;
        this.isOnline = navigator.onLine;
        this.darkMode = localStorage.getItem('darkMode') === 'true';
        
        this.init();
    }

    init() {
        this.setupEventListeners();
        this.loadInitialData();
        this.setupDarkMode();
        this.checkOnlineStatus();
        this.initializeOfflineSupport();
        
        console.log('Restaurant POS System initialized');
    }

    setupEventListeners() {
        // Tab navigation
        document.querySelectorAll('.tab-button').forEach(button => {
            button.addEventListener('click', (e) => {
                this.switchTab(e.target.dataset.tab);
            });
        });

        // Dark mode toggle
        document.getElementById('dark-mode-toggle').addEventListener('click', () => {
            this.toggleDarkMode();
        });

        // Branch selector
        document.getElementById('branch-selector').addEventListener('change', (e) => {
            this.switchBranch(e.target.value);
        });

        // Online/Offline status
        window.addEventListener('online', () => this.handleOnline());
        window.addEventListener('offline', () => this.handleOffline());

        // Customer search
        const customerSearch = document.getElementById('customer-search');
        if (customerSearch) {
            customerSearch.addEventListener('input', (e) => {
                this.searchCustomers(e.target.value);
            });
        }

        // Keyboard shortcuts
        document.addEventListener('keydown', (e) => {
            this.handleKeyboardShortcuts(e);
        });
    }

    switchTab(tabName) {
        // Hide all tab contents
        document.querySelectorAll('.tab-content').forEach(content => {
            content.classList.add('hidden');
        });

        // Remove active class from all buttons
        document.querySelectorAll('.tab-button').forEach(button => {
            button.classList.remove('active');
            button.classList.remove('border-blue-500', 'text-blue-600');
            button.classList.add('text-gray-500');
        });

        // Show selected tab
        const targetTab = document.getElementById(`${tabName}-tab`);
        if (targetTab) {
            targetTab.classList.remove('hidden');
        }

        // Activate button
        const targetButton = document.querySelector(`[data-tab="${tabName}"]`);
        if (targetButton) {
            targetButton.classList.add('active', 'border-blue-500', 'text-blue-600');
            targetButton.classList.remove('text-gray-500');
        }

        // Load tab-specific data
        this.loadTabData(tabName);
    }

    loadTabData(tabName) {
        switch (tabName) {
            case 'pos':
                this.loadPOSData();
                break;
            case 'kitchen':
                this.loadKitchenData();
                break;
            case 'menu':
                this.loadMenuManagement();
                break;
            case 'inventory':
                this.loadInventoryData();
                break;
            case 'reports':
                this.loadReportsData();
                break;
            case 'customers':
                this.loadCustomersData();
                break;
        }
    }

    toggleDarkMode() {
        this.darkMode = !this.darkMode;
        localStorage.setItem('darkMode', this.darkMode);
        this.applyDarkMode();
    }

    setupDarkMode() {
        this.applyDarkMode();
    }

    applyDarkMode() {
        if (this.darkMode) {
            document.documentElement.classList.add('dark');
        } else {
            document.documentElement.classList.remove('dark');
        }
    }

    handleOnline() {
        this.isOnline = true;
        this.updateConnectionStatus('online');
        this.syncOfflineData();
    }

    handleOffline() {
        this.isOnline = false;
        this.updateConnectionStatus('offline');
        this.showOfflineIndicator();
    }

    updateConnectionStatus(status) {
        const statusElement = document.getElementById('connection-status');
        if (statusElement) {
            if (status === 'online') {
                statusElement.className = 'ml-4 px-3 py-1 bg-green-100 text-green-800 text-sm rounded-full';
                statusElement.innerHTML = '<i class="fas fa-wifi mr-1"></i>Online';
            } else {
                statusElement.className = 'ml-4 px-3 py-1 bg-red-100 text-red-800 text-sm rounded-full';
                statusElement.innerHTML = '<i class="fas fa-wifi-slash mr-1"></i>Offline';
            }
        }
    }

    showOfflineIndicator() {
        let indicator = document.getElementById('offline-indicator');
        if (!indicator) {
            indicator = document.createElement('div');
            indicator.id = 'offline-indicator';
            indicator.className = 'offline-indicator';
            indicator.innerHTML = '<i class="fas fa-exclamation-triangle mr-2"></i>You are currently offline. Data will sync when connection is restored.';
            document.body.appendChild(indicator);
        }
        indicator.classList.add('show');
    }

    hideOfflineIndicator() {
        const indicator = document.getElementById('offline-indicator');
        if (indicator) {
            indicator.classList.remove('show');
        }
    }

    checkOnlineStatus() {
        if (navigator.onLine) {
            this.handleOnline();
        } else {
            this.handleOffline();
        }
    }

    async initializeOfflineSupport() {
        if ('serviceWorker' in navigator) {
            try {
                const registration = await navigator.serviceWorker.register('/sw.js');
                console.log('Service Worker registered:', registration);
            } catch (error) {
                console.error('Service Worker registration failed:', error);
            }
        }
    }

    switchBranch(branchId) {
        this.currentBranch = branchId;
        this.showToast(`Switched to ${branchId}`, 'success');
        this.loadInitialData();
    }

    handleKeyboardShortcuts(e) {
        // Ctrl/Cmd + shortcuts
        if (e.ctrlKey || e.metaKey) {
            switch (e.key) {
                case '1':
                    e.preventDefault();
                    this.switchTab('pos');
                    break;
                case '2':
                    e.preventDefault();
                    this.switchTab('kitchen');
                    break;
                case '3':
                    e.preventDefault();
                    this.switchTab('menu');
                    break;
                case 'p':
                    e.preventDefault();
                    if (this.currentOrder.length > 0) {
                        this.processPayment();
                    }
                    break;
            }
        }
    }

    loadInitialData() {
        this.loadTables();
        this.loadMenuItems();
        this.loadInventory();
        this.loadCustomers();
    }

    loadPOSData() {
        this.loadTables();
        this.loadMenuItems();
        this.updateOrderDisplay();
    }

    loadTables() {
        const tablesGrid = document.getElementById('tables-grid');
        if (!tablesGrid) return;

        const tables = this.getTables();
        tablesGrid.innerHTML = '';

        tables.forEach(table => {
            const tableElement = document.createElement('div');
            tableElement.className = `table-item ${table.status === 'occupied' ? 'occupied' : ''}`;
            tableElement.dataset.tableId = table.id;
            tableElement.innerHTML = `
                <div class="table-number">Table ${table.number}</div>
                <div class="table-status">${table.status}</div>
            `;
            tableElement.addEventListener('click', () => this.selectTable(table));
            tablesGrid.appendChild(tableElement);
        });
    }

    getTables() {
        return [
            { id: 1, number: 1, status: 'available', capacity: 4 },
            { id: 2, number: 2, status: 'occupied', capacity: 2 },
            { id: 3, number: 3, status: 'available', capacity: 6 },
            { id: 4, number: 4, status: 'available', capacity: 4 },
            { id: 5, number: 5, status: 'occupied', capacity: 8 },
            { id: 6, number: 6, status: 'available', capacity: 2 },
            { id: 7, number: 7, status: 'available', capacity: 4 },
            { id: 8, number: 8, status: 'available', capacity: 6 }
        ];
    }

    selectTable(table) {
        // Remove selection from all tables
        document.querySelectorAll('.table-item').forEach(item => {
            item.classList.remove('selected');
        });

        // Select current table
        document.querySelector(`[data-table-id="${table.id}"]`).classList.add('selected');
        
        this.currentTable = table;
        document.getElementById('current-table').textContent = `Table ${table.number}`;
        
        // Load existing order for this table if any
        this.loadTableOrder(table.id);
    }

    loadTableOrder(tableId) {
        // In a real app, this would load from database
        const existingOrder = this.getTableOrder(tableId);
        if (existingOrder && existingOrder.length > 0) {
            this.currentOrder = existingOrder;
            this.updateOrderDisplay();
        }
    }

    getTableOrder(tableId) {
        // Mock data - in real app, load from database
        if (tableId === 2) {
            return [
                { id: 1, name: 'Nasi Goreng Special', price: 35000, quantity: 2, modifiers: [] },
                { id: 2, name: 'Es Teh Manis', price: 8000, quantity: 2, modifiers: [] }
            ];
        }
        return [];
    }

    loadMenuItems() {
        this.setupMenuCategories();
        this.displayMenuItems('all');
    }

    setupMenuCategories() {
        const categoryButtons = document.querySelectorAll('.category-btn');
        categoryButtons.forEach(btn => {
            btn.addEventListener('click', (e) => {
                // Remove active class from all buttons
                categoryButtons.forEach(b => {
                    b.classList.remove('active', 'bg-blue-500', 'text-white');
                    b.classList.add('bg-gray-200', 'text-gray-700');
                });
                
                // Add active class to clicked button
                e.target.classList.add('active', 'bg-blue-500', 'text-white');
                e.target.classList.remove('bg-gray-200', 'text-gray-700');
                
                this.displayMenuItems(e.target.dataset.category);
            });
        });
    }

    displayMenuItems(category = 'all') {
        const menuItemsContainer = document.getElementById('menu-items');
        if (!menuItemsContainer) return;

        const menuItems = this.getMenuItems(category);
        menuItemsContainer.innerHTML = '';

        menuItems.forEach(item => {
            const itemElement = document.createElement('div');
            itemElement.className = `menu-item ${item.available ? '' : 'out-of-stock'}`;
            itemElement.innerHTML = `
                <div class="menu-item-name">${item.name}</div>
                <div class="menu-item-price">Rp ${item.price.toLocaleString('id-ID')}</div>
                ${!item.available ? '<div class="text-xs text-red-500 mt-1">Out of Stock</div>' : ''}
            `;
            
            if (item.available) {
                itemElement.addEventListener('click', () => this.addToOrder(item));
            }
            
            menuItemsContainer.appendChild(itemElement);
        });
    }

    getMenuItems(category = 'all') {
        const allItems = [
            { id: 1, name: 'Nasi Goreng Special', category: 'mains', price: 35000, available: true },
            { id: 2, name: 'Mie Ayam', category: 'mains', price: 25000, available: true },
            { id: 3, name: 'Gado-gado', category: 'mains', price: 28000, available: true },
            { id: 4, name: 'Soto Ayam', category: 'mains', price: 30000, available: false },
            { id: 5, name: 'Lumpia Goreng', category: 'appetizers', price: 18000, available: true },
            { id: 6, name: 'Tahu Isi', category: 'appetizers', price: 15000, available: true },
            { id: 7, name: 'Kerupuk Udang', category: 'appetizers', price: 12000, available: true },
            { id: 8, name: 'Es Teh Manis', category: 'beverages', price: 8000, available: true },
            { id: 9, name: 'Jus Jeruk', category: 'beverages', price: 15000, available: true },
            { id: 10, name: 'Kopi Tubruk', category: 'beverages', price: 10000, available: true },
            { id: 11, name: 'Es Campur', category: 'beverages', price: 18000, available: true },
            { id: 12, name: 'Ayam Bakar', category: 'mains', price: 45000, available: true }
        ];

        return category === 'all' ? allItems : allItems.filter(item => item.category === category);
    }

    addToOrder(item) {
        if (!this.currentTable) {
            this.showToast('Please select a table first', 'warning');
            return;
        }

        const existingItem = this.currentOrder.find(orderItem => orderItem.id === item.id);
        
        if (existingItem) {
            existingItem.quantity += 1;
        } else {
            this.currentOrder.push({
                ...item,
                quantity: 1,
                modifiers: []
            });
        }

        this.updateOrderDisplay();
        this.showToast(`Added ${item.name} to order`, 'success');
    }

    updateOrderDisplay() {
        const orderItemsContainer = document.getElementById('order-items');
        const subtotalElement = document.getElementById('subtotal');
        const taxElement = document.getElementById('tax');
        const totalElement = document.getElementById('total');

        if (!orderItemsContainer) return;

        // Clear existing items
        orderItemsContainer.innerHTML = '';

        if (this.currentOrder.length === 0) {
            orderItemsContainer.innerHTML = '<p class="text-gray-500 text-center py-4">No items in order</p>';
            subtotalElement.textContent = 'Rp 0';
            taxElement.textContent = 'Rp 0';
            totalElement.textContent = 'Rp 0';
            return;
        }

        // Calculate totals
        let subtotal = 0;
        
        this.currentOrder.forEach((item, index) => {
            const itemTotal = item.price * item.quantity;
            subtotal += itemTotal;

            const itemElement = document.createElement('div');
            itemElement.className = 'order-item';
            itemElement.innerHTML = `
                <div class="order-item-name">${item.name}</div>
                <div class="text-sm text-gray-600">Rp ${item.price.toLocaleString('id-ID')} each</div>
                <div class="order-item-controls">
                    <button class="quantity-btn" onclick="posApp.decreaseQuantity(${index})">-</button>
                    <span class="quantity-display">${item.quantity}</span>
                    <button class="quantity-btn" onclick="posApp.increaseQuantity(${index})">+</button>
                    <button class="text-red-500 hover:text-red-700 ml-2" onclick="posApp.removeFromOrder(${index})">
                        <i class="fas fa-trash text-sm"></i>
                    </button>
                </div>
                <div class="text-right text-sm font-semibold mt-2">Rp ${itemTotal.toLocaleString('id-ID')}</div>
            `;
            orderItemsContainer.appendChild(itemElement);
        });

        const tax = Math.round(subtotal * 0.1);
        const total = subtotal + tax;

        subtotalElement.textContent = `Rp ${subtotal.toLocaleString('id-ID')}`;
        taxElement.textContent = `Rp ${tax.toLocaleString('id-ID')}`;
        totalElement.textContent = `Rp ${total.toLocaleString('id-ID')}`;
    }

    increaseQuantity(index) {
        if (this.currentOrder[index]) {
            this.currentOrder[index].quantity += 1;
            this.updateOrderDisplay();
        }
    }

    decreaseQuantity(index) {
        if (this.currentOrder[index] && this.currentOrder[index].quantity > 1) {
            this.currentOrder[index].quantity -= 1;
            this.updateOrderDisplay();
        }
    }

    removeFromOrder(index) {
        if (this.currentOrder[index]) {
            const item = this.currentOrder[index];
            this.currentOrder.splice(index, 1);
            this.updateOrderDisplay();
            this.showToast(`Removed ${item.name} from order`, 'success');
        }
    }

    clearOrder() {
        this.currentOrder = [];
        this.updateOrderDisplay();
        this.showToast('Order cleared', 'success');
    }

    // Toast notification system
    showToast(message, type = 'success', duration = 3000) {
        const toastContainer = document.getElementById('toast-container');
        if (!toastContainer) return;

        const toast = document.createElement('div');
        toast.className = `toast ${type}`;
        toast.innerHTML = `
            <div class="flex items-center">
                <i class="fas fa-${type === 'success' ? 'check-circle' : type === 'error' ? 'exclamation-circle' : 'exclamation-triangle'} mr-2"></i>
                <span>${message}</span>
                <button class="ml-auto text-white hover:text-gray-200" onclick="this.parentElement.parentElement.remove()">
                    <i class="fas fa-times"></i>
                </button>
            </div>
        `;

        toastContainer.appendChild(toast);

        // Auto remove after duration
        setTimeout(() => {
            if (toast.parentElement) {
                toast.remove();
            }
        }, duration);
    }

    // Utility functions
    formatCurrency(amount) {
        return `Rp ${amount.toLocaleString('id-ID')}`;
    }

    formatDate(date) {
        return new Intl.DateTimeFormat('id-ID', {
            year: 'numeric',
            month: 'short',
            day: 'numeric',
            hour: '2-digit',
            minute: '2-digit'
        }).format(date);
    }

    generateOrderNumber() {
        return `ORD-${Date.now()}-${Math.random().toString(36).substr(2, 5).toUpperCase()}`;
    }

    // Placeholder methods for other modules
    loadKitchenData() { console.log('Loading kitchen data...'); }
    loadMenuManagement() { console.log('Loading menu management...'); }
    loadInventoryData() { console.log('Loading inventory data...'); }
    loadReportsData() { console.log('Loading reports data...'); }
    loadCustomersData() { console.log('Loading customers data...'); }
    loadInventory() { console.log('Loading inventory...'); }
    loadCustomers() { console.log('Loading customers...'); }
    searchCustomers(query) { console.log('Searching customers:', query); }
    syncOfflineData() { console.log('Syncing offline data...'); }
}

// Initialize the application
const posApp = new RestaurantPOS();

// Global functions for HTML onclick handlers
function addTakeawayOrder() {
    posApp.currentTable = { id: 'takeaway', number: 'Takeaway', status: 'available' };
    document.getElementById('current-table').textContent = 'Takeaway';
    document.getElementById('order-type').textContent = 'Takeaway';
    posApp.showToast('Started takeaway order', 'success');
}

function processPayment() {
    if (posApp.currentOrder.length === 0) {
        posApp.showToast('No items in order', 'warning');
        return;
    }
    
    const total = posApp.currentOrder.reduce((sum, item) => sum + (item.price * item.quantity), 0);
    const tax = Math.round(total * 0.1);
    const finalTotal = total + tax;
    
    document.getElementById('payment-total').textContent = posApp.formatCurrency(finalTotal);
    document.getElementById('payment-modal').classList.remove('hidden');
    document.getElementById('payment-modal').classList.add('flex');
}

function closePaymentModal() {
    document.getElementById('payment-modal').classList.add('hidden');
    document.getElementById('payment-modal').classList.remove('flex');
}

function processPaymentMethod(method) {
    // Process payment logic here
    const methodNames = {
        'cash': 'Cash',
        'qris': 'QRIS',
        'card': 'Credit Card',
        'ewallet': 'E-Wallet'
    };
    
    posApp.showToast(`Payment processed via ${methodNames[method]}`, 'success');
    
    // Clear order and close modal
    posApp.clearOrder();
    closePaymentModal();
    
    // Reset table selection
    posApp.currentTable = null;
    document.getElementById('current-table').textContent = 'None';
    document.getElementById('order-type').textContent = 'Dine-in';
    
    // Update table status if it was a table order
    const selectedTable = document.querySelector('.table-item.selected');
    if (selectedTable) {
        selectedTable.classList.remove('selected');
    }
}

// Export functions for other modules
window.posApp = posApp;
window.addTakeawayOrder = addTakeawayOrder;
window.processPayment = processPayment;
window.closePaymentModal = closePaymentModal;
window.processPaymentMethod = processPaymentMethod;'''

with open('restaurant-pos-app/js/app.js', 'w', encoding='utf-8') as f:
    f.write(app_js)

print("Created main app.js with core POS functionality and event handling")