index_html = '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="theme-color" content="#4f46e5">
    <title>Restaurant POS System</title>
    <link rel="manifest" href="manifest.json">
    <link rel="icon" href="icons/icon-192.png">
    <link href="https://cdn.jsdelivr.net/npm/tailwindcss@2.2.19/dist/tailwind.min.css" rel="stylesheet">
    <link href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css" rel="stylesheet">
    <link href="css/styles.css" rel="stylesheet">
</head>
<body class="bg-gray-100 dark:bg-gray-900">
    <!-- Header -->
    <header class="bg-white dark:bg-gray-800 shadow-md">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <div class="flex justify-between items-center py-4">
                <div class="flex items-center">
                    <h1 class="text-2xl font-bold text-gray-900 dark:text-white">RestaurantPOS</h1>
                    <span class="ml-4 px-3 py-1 bg-green-100 text-green-800 text-sm rounded-full" id="connection-status">
                        <i class="fas fa-wifi mr-1"></i>Online
                    </span>
                </div>
                <div class="flex items-center space-x-4">
                    <select id="branch-selector" class="px-3 py-2 border rounded-md dark:bg-gray-700 dark:text-white">
                        <option value="main">Main Branch</option>
                        <option value="branch2">Branch 2</option>
                        <option value="branch3">Branch 3</option>
                    </select>
                    <button id="dark-mode-toggle" class="p-2 rounded-md hover:bg-gray-200 dark:hover:bg-gray-700">
                        <i class="fas fa-moon dark:hidden"></i>
                        <i class="fas fa-sun hidden dark:block"></i>
                    </button>
                    <div class="relative">
                        <button id="user-menu-button" class="flex items-center space-x-2 px-3 py-2 rounded-md hover:bg-gray-200 dark:hover:bg-gray-700">
                            <i class="fas fa-user"></i>
                            <span id="current-user">Admin</span>
                        </button>
                    </div>
                </div>
            </div>
        </div>
    </header>

    <!-- Navigation Tabs -->
    <nav class="bg-white dark:bg-gray-800 border-b border-gray-200 dark:border-gray-700">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <div class="flex space-x-8">
                <button class="tab-button active px-4 py-3 text-sm font-medium border-b-2 border-blue-500" data-tab="pos">
                    <i class="fas fa-cash-register mr-2"></i>POS
                </button>
                <button class="tab-button px-4 py-3 text-sm font-medium" data-tab="kitchen">
                    <i class="fas fa-utensils mr-2"></i>Kitchen
                </button>
                <button class="tab-button px-4 py-3 text-sm font-medium" data-tab="menu">
                    <i class="fas fa-list mr-2"></i>Menu
                </button>
                <button class="tab-button px-4 py-3 text-sm font-medium" data-tab="inventory">
                    <i class="fas fa-boxes mr-2"></i>Inventory
                </button>
                <button class="tab-button px-4 py-3 text-sm font-medium" data-tab="reports">
                    <i class="fas fa-chart-bar mr-2"></i>Reports
                </button>
                <button class="tab-button px-4 py-3 text-sm font-medium" data-tab="customers">
                    <i class="fas fa-users mr-2"></i>Customers
                </button>
            </div>
        </div>
    </nav>

    <main class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-6">
        
        <!-- POS Tab -->
        <div id="pos-tab" class="tab-content">
            <div class="grid grid-cols-1 lg:grid-cols-4 gap-6">
                <!-- Tables Layout -->
                <div class="lg:col-span-1 bg-white dark:bg-gray-800 rounded-lg shadow p-6">
                    <h2 class="text-lg font-semibold mb-4 text-gray-900 dark:text-white">Tables</h2>
                    <div class="grid grid-cols-2 gap-3" id="tables-grid">
                        <!-- Tables will be populated by JavaScript -->
                    </div>
                    <button class="w-full mt-4 bg-green-500 text-white py-2 rounded-md hover:bg-green-600" onclick="addTakeawayOrder()">
                        <i class="fas fa-plus mr-2"></i>Takeaway Order
                    </button>
                </div>

                <!-- Menu -->
                <div class="lg:col-span-2 bg-white dark:bg-gray-800 rounded-lg shadow p-6">
                    <div class="flex justify-between items-center mb-4">
                        <h2 class="text-lg font-semibold text-gray-900 dark:text-white">Menu</h2>
                        <div class="flex space-x-2">
                            <button class="category-btn active px-4 py-2 text-sm bg-blue-500 text-white rounded-md" data-category="all">All</button>
                            <button class="category-btn px-4 py-2 text-sm bg-gray-200 text-gray-700 rounded-md hover:bg-gray-300" data-category="appetizers">Appetizers</button>
                            <button class="category-btn px-4 py-2 text-sm bg-gray-200 text-gray-700 rounded-md hover:bg-gray-300" data-category="mains">Main Course</button>
                            <button class="category-btn px-4 py-2 text-sm bg-gray-200 text-gray-700 rounded-md hover:bg-gray-300" data-category="beverages">Beverages</button>
                        </div>
                    </div>
                    <div class="grid grid-cols-2 md:grid-cols-3 gap-4" id="menu-items">
                        <!-- Menu items will be populated by JavaScript -->
                    </div>
                </div>

                <!-- Order Cart -->
                <div class="lg:col-span-1 bg-white dark:bg-gray-800 rounded-lg shadow p-6">
                    <h2 class="text-lg font-semibold mb-4 text-gray-900 dark:text-white">Current Order</h2>
                    <div class="mb-4">
                        <p class="text-sm text-gray-600 dark:text-gray-400">Table: <span id="current-table">None</span></p>
                        <p class="text-sm text-gray-600 dark:text-gray-400">Order Type: <span id="order-type">Dine-in</span></p>
                    </div>
                    <div id="order-items" class="space-y-3 mb-6 max-h-64 overflow-y-auto">
                        <!-- Order items will be populated by JavaScript -->
                    </div>
                    <div class="border-t pt-4">
                        <div class="flex justify-between mb-2">
                            <span class="text-gray-600 dark:text-gray-400">Subtotal:</span>
                            <span id="subtotal">Rp 0</span>
                        </div>
                        <div class="flex justify-between mb-2">
                            <span class="text-gray-600 dark:text-gray-400">Tax (10%):</span>
                            <span id="tax">Rp 0</span>
                        </div>
                        <div class="flex justify-between mb-4 font-semibold text-lg">
                            <span>Total:</span>
                            <span id="total">Rp 0</span>
                        </div>
                        <div class="space-y-2">
                            <button class="w-full bg-blue-500 text-white py-2 rounded-md hover:bg-blue-600" onclick="processPayment()">
                                <i class="fas fa-credit-card mr-2"></i>Process Payment
                            </button>
                            <button class="w-full bg-gray-500 text-white py-2 rounded-md hover:bg-gray-600" onclick="clearOrder()">
                                <i class="fas fa-times mr-2"></i>Clear Order
                            </button>
                        </div>
                    </div>
                </div>
            </div>
        </div>

        <!-- Kitchen Tab -->
        <div id="kitchen-tab" class="tab-content hidden">
            <div class="bg-white dark:bg-gray-800 rounded-lg shadow p-6">
                <div class="flex justify-between items-center mb-6">
                    <h2 class="text-2xl font-semibold text-gray-900 dark:text-white">Kitchen Display System</h2>
                    <div class="flex items-center space-x-4">
                        <span class="text-sm text-gray-600 dark:text-gray-400">Last Updated: <span id="kitchen-last-update">--:--</span></span>
                        <button class="bg-green-500 text-white px-4 py-2 rounded-md hover:bg-green-600" onclick="refreshKitchenOrders()">
                            <i class="fas fa-sync-alt mr-2"></i>Refresh
                        </button>
                    </div>
                </div>
                <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6" id="kitchen-orders">
                    <!-- Kitchen orders will be populated by JavaScript -->
                </div>
            </div>
        </div>

        <!-- Menu Management Tab -->
        <div id="menu-tab" class="tab-content hidden">
            <div class="bg-white dark:bg-gray-800 rounded-lg shadow p-6">
                <div class="flex justify-between items-center mb-6">
                    <h2 class="text-2xl font-semibold text-gray-900 dark:text-white">Menu Management</h2>
                    <button class="bg-blue-500 text-white px-4 py-2 rounded-md hover:bg-blue-600" onclick="showAddMenuItemModal()">
                        <i class="fas fa-plus mr-2"></i>Add Item
                    </button>
                </div>
                <div class="overflow-x-auto">
                    <table class="min-w-full divide-y divide-gray-200 dark:divide-gray-700" id="menu-management-table">
                        <thead class="bg-gray-50 dark:bg-gray-700">
                            <tr>
                                <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-300 uppercase tracking-wider">Item</th>
                                <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-300 uppercase tracking-wider">Category</th>
                                <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-300 uppercase tracking-wider">Price</th>
                                <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-300 uppercase tracking-wider">Status</th>
                                <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-300 uppercase tracking-wider">Actions</th>
                            </tr>
                        </thead>
                        <tbody class="bg-white dark:bg-gray-800 divide-y divide-gray-200 dark:divide-gray-700">
                            <!-- Menu management items will be populated by JavaScript -->
                        </tbody>
                    </table>
                </div>
            </div>
        </div>

        <!-- Inventory Tab -->
        <div id="inventory-tab" class="tab-content hidden">
            <div class="bg-white dark:bg-gray-800 rounded-lg shadow p-6">
                <div class="flex justify-between items-center mb-6">
                    <h2 class="text-2xl font-semibold text-gray-900 dark:text-white">Inventory Management</h2>
                    <button class="bg-blue-500 text-white px-4 py-2 rounded-md hover:bg-blue-600" onclick="showStockAdjustmentModal()">
                        <i class="fas fa-edit mr-2"></i>Stock Adjustment
                    </button>
                </div>
                <div class="grid grid-cols-1 md:grid-cols-4 gap-4 mb-6">
                    <div class="bg-red-100 dark:bg-red-900 p-4 rounded-lg">
                        <h3 class="text-lg font-medium text-red-800 dark:text-red-200">Low Stock Items</h3>
                        <p class="text-2xl font-bold text-red-600 dark:text-red-300" id="low-stock-count">0</p>
                    </div>
                    <div class="bg-yellow-100 dark:bg-yellow-900 p-4 rounded-lg">
                        <h3 class="text-lg font-medium text-yellow-800 dark:text-yellow-200">Out of Stock</h3>
                        <p class="text-2xl font-bold text-yellow-600 dark:text-yellow-300" id="out-of-stock-count">0</p>
                    </div>
                    <div class="bg-green-100 dark:bg-green-900 p-4 rounded-lg">
                        <h3 class="text-lg font-medium text-green-800 dark:text-green-200">Total Items</h3>
                        <p class="text-2xl font-bold text-green-600 dark:text-green-300" id="total-items-count">0</p>
                    </div>
                    <div class="bg-blue-100 dark:bg-blue-900 p-4 rounded-lg">
                        <h3 class="text-lg font-medium text-blue-800 dark:text-blue-200">Inventory Value</h3>
                        <p class="text-2xl font-bold text-blue-600 dark:text-blue-300" id="inventory-value">Rp 0</p>
                    </div>
                </div>
                <div class="overflow-x-auto">
                    <table class="min-w-full divide-y divide-gray-200 dark:divide-gray-700" id="inventory-table">
                        <thead class="bg-gray-50 dark:bg-gray-700">
                            <tr>
                                <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-300 uppercase tracking-wider">Item</th>
                                <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-300 uppercase tracking-wider">Current Stock</th>
                                <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-300 uppercase tracking-wider">Min Stock</th>
                                <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-300 uppercase tracking-wider">Status</th>
                                <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-300 uppercase tracking-wider">Last Updated</th>
                            </tr>
                        </thead>
                        <tbody class="bg-white dark:bg-gray-800 divide-y divide-gray-200 dark:divide-gray-700">
                            <!-- Inventory items will be populated by JavaScript -->
                        </tbody>
                    </table>
                </div>
            </div>
        </div>

        <!-- Reports Tab -->
        <div id="reports-tab" class="tab-content hidden">
            <div class="grid grid-cols-1 lg:grid-cols-2 gap-6">
                <div class="bg-white dark:bg-gray-800 rounded-lg shadow p-6">
                    <h2 class="text-xl font-semibold mb-4 text-gray-900 dark:text-white">Sales Overview</h2>
                    <canvas id="sales-chart" width="400" height="200"></canvas>
                </div>
                <div class="bg-white dark:bg-gray-800 rounded-lg shadow p-6">
                    <h2 class="text-xl font-semibold mb-4 text-gray-900 dark:text-white">Top Selling Items</h2>
                    <canvas id="top-items-chart" width="400" height="200"></canvas>
                </div>
                <div class="bg-white dark:bg-gray-800 rounded-lg shadow p-6">
                    <h2 class="text-xl font-semibold mb-4 text-gray-900 dark:text-white">Daily Summary</h2>
                    <div class="space-y-4">
                        <div class="flex justify-between">
                            <span class="text-gray-600 dark:text-gray-400">Total Orders:</span>
                            <span class="font-semibold" id="daily-orders">0</span>
                        </div>
                        <div class="flex justify-between">
                            <span class="text-gray-600 dark:text-gray-400">Total Revenue:</span>
                            <span class="font-semibold" id="daily-revenue">Rp 0</span>
                        </div>
                        <div class="flex justify-between">
                            <span class="text-gray-600 dark:text-gray-400">Average Order:</span>
                            <span class="font-semibold" id="average-order">Rp 0</span>
                        </div>
                    </div>
                </div>
                <div class="bg-white dark:bg-gray-800 rounded-lg shadow p-6">
                    <h2 class="text-xl font-semibold mb-4 text-gray-900 dark:text-white">Export Reports</h2>
                    <div class="space-y-3">
                        <button class="w-full bg-green-500 text-white py-2 rounded-md hover:bg-green-600" onclick="exportToPDF()">
                            <i class="fas fa-file-pdf mr-2"></i>Export to PDF
                        </button>
                        <button class="w-full bg-blue-500 text-white py-2 rounded-md hover:bg-blue-600" onclick="exportToExcel()">
                            <i class="fas fa-file-excel mr-2"></i>Export to Excel
                        </button>
                        <button class="w-full bg-gray-500 text-white py-2 rounded-md hover:bg-gray-600" onclick="exportToCSV()">
                            <i class="fas fa-file-csv mr-2"></i>Export to CSV
                        </button>
                    </div>
                </div>
            </div>
        </div>

        <!-- Customers Tab -->
        <div id="customers-tab" class="tab-content hidden">
            <div class="bg-white dark:bg-gray-800 rounded-lg shadow p-6">
                <div class="flex justify-between items-center mb-6">
                    <h2 class="text-2xl font-semibold text-gray-900 dark:text-white">Customer Management</h2>
                    <button class="bg-blue-500 text-white px-4 py-2 rounded-md hover:bg-blue-600" onclick="showAddCustomerModal()">
                        <i class="fas fa-plus mr-2"></i>Add Customer
                    </button>
                </div>
                <div class="mb-4">
                    <input type="text" id="customer-search" placeholder="Search customers..." 
                           class="w-full px-4 py-2 border rounded-md dark:bg-gray-700 dark:border-gray-600 dark:text-white">
                </div>
                <div class="overflow-x-auto">
                    <table class="min-w-full divide-y divide-gray-200 dark:divide-gray-700" id="customers-table">
                        <thead class="bg-gray-50 dark:bg-gray-700">
                            <tr>
                                <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-300 uppercase tracking-wider">Name</th>
                                <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-300 uppercase tracking-wider">Phone</th>
                                <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-300 uppercase tracking-wider">Loyalty Points</th>
                                <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-300 uppercase tracking-wider">Total Orders</th>
                                <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-300 uppercase tracking-wider">Actions</th>
                            </tr>
                        </thead>
                        <tbody class="bg-white dark:bg-gray-800 divide-y divide-gray-200 dark:divide-gray-700">
                            <!-- Customer data will be populated by JavaScript -->
                        </tbody>
                    </table>
                </div>
            </div>
        </div>

    </main>

    <!-- Payment Modal -->
    <div id="payment-modal" class="fixed inset-0 bg-black bg-opacity-50 hidden items-center justify-center z-50">
        <div class="bg-white dark:bg-gray-800 rounded-lg p-6 max-w-md w-full mx-4">
            <h3 class="text-lg font-semibold mb-4 text-gray-900 dark:text-white">Process Payment</h3>
            <div class="mb-4">
                <p class="text-gray-600 dark:text-gray-400">Total Amount: <span class="font-semibold" id="payment-total">Rp 0</span></p>
            </div>
            <div class="space-y-4">
                <button class="w-full bg-green-500 text-white py-3 rounded-md hover:bg-green-600" onclick="processPaymentMethod('cash')">
                    <i class="fas fa-money-bill mr-2"></i>Cash Payment
                </button>
                <button class="w-full bg-blue-500 text-white py-3 rounded-md hover:bg-blue-600" onclick="processPaymentMethod('qris')">
                    <i class="fas fa-qrcode mr-2"></i>QRIS Payment
                </button>
                <button class="w-full bg-purple-500 text-white py-3 rounded-md hover:bg-purple-600" onclick="processPaymentMethod('card')">
                    <i class="fas fa-credit-card mr-2"></i>Card Payment
                </button>
                <button class="w-full bg-orange-500 text-white py-3 rounded-md hover:bg-orange-600" onclick="processPaymentMethod('ewallet')">
                    <i class="fas fa-wallet mr-2"></i>E-Wallet
                </button>
            </div>
            <div class="mt-6 flex space-x-3">
                <button class="flex-1 bg-gray-500 text-white py-2 rounded-md hover:bg-gray-600" onclick="closePaymentModal()">Cancel</button>
            </div>
        </div>
    </div>

    <!-- Toast Notifications -->
    <div id="toast-container" class="fixed bottom-4 right-4 space-y-2 z-50">
        <!-- Toast notifications will be added here -->
    </div>

    <!-- Scripts -->
    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
    <script src="js/app.js"></script>
    <script src="js/pos.js"></script>
    <script src="js/kitchen.js"></script>
    <script src="js/inventory.js"></script>
    <script src="js/reports.js"></script>
    <script src="js/offline.js"></script>
    <script>
        // Register Service Worker
        if ('serviceWorker' in navigator) {
            window.addEventListener('load', () => {
                navigator.serviceWorker.register('/sw.js')
                    .then(registration => {
                        console.log('SW registered: ', registration);
                    })
                    .catch(registrationError => {
                        console.log('SW registration failed: ', registrationError);
                    });
            });
        }
    </script>
</body>
</html>'''

with open('restaurant-pos-app/index.html', 'w', encoding='utf-8') as f:
    f.write(index_html)

print("Created main index.html with comprehensive POS interface")