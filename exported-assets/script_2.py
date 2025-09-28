# Create main CSS file
css_content = '''/* Restaurant POS System Styles */
:root {
    --primary-color: #4f46e5;
    --secondary-color: #10b981;
    --success-color: #059669;
    --warning-color: #f59e0b;
    --error-color: #dc2626;
    --background-light: #f9fafb;
    --background-dark: #111827;
    --text-light: #374151;
    --text-dark: #f3f4f6;
}

/* Base Styles */
* {
    box-sizing: border-box;
}

body {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
    transition: background-color 0.3s ease, color 0.3s ease;
}

/* Dark mode styles */
.dark {
    color-scheme: dark;
}

/* Tab Navigation */
.tab-button {
    color: #6b7280;
    border-bottom: 2px solid transparent;
    transition: all 0.3s ease;
}

.tab-button.active {
    color: var(--primary-color);
    border-color: var(--primary-color);
}

.tab-button:hover:not(.active) {
    color: #374151;
    border-color: #d1d5db;
}

/* Tab Content */
.tab-content {
    animation: fadeIn 0.3s ease-in-out;
}

@keyframes fadeIn {
    from { opacity: 0; transform: translateY(10px); }
    to { opacity: 1; transform: translateY(0); }
}

/* Tables Grid */
.table-item {
    aspect-ratio: 1;
    border: 2px solid #e5e7eb;
    border-radius: 8px;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    cursor: pointer;
    transition: all 0.3s ease;
    min-height: 80px;
    padding: 8px;
}

.table-item:hover {
    border-color: var(--primary-color);
    transform: translateY(-2px);
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
}

.table-item.occupied {
    border-color: var(--error-color);
    background-color: #fef2f2;
}

.table-item.selected {
    border-color: var(--primary-color);
    background-color: #eff6ff;
}

.table-number {
    font-weight: 600;
    font-size: 0.875rem;
}

.table-status {
    font-size: 0.75rem;
    color: #6b7280;
    margin-top: 4px;
}

/* Menu Items */
.menu-item {
    border: 1px solid #e5e7eb;
    border-radius: 8px;
    padding: 12px;
    cursor: pointer;
    transition: all 0.3s ease;
    background: white;
}

.menu-item:hover {
    border-color: var(--primary-color);
    transform: translateY(-2px);
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
}

.menu-item.out-of-stock {
    opacity: 0.5;
    cursor: not-allowed;
}

.menu-item-name {
    font-weight: 600;
    margin-bottom: 4px;
    font-size: 0.875rem;
}

.menu-item-price {
    color: var(--success-color);
    font-weight: 700;
    font-size: 0.875rem;
}

/* Category Buttons */
.category-btn {
    transition: all 0.3s ease;
}

.category-btn.active {
    background-color: var(--primary-color) !important;
    color: white !important;
}

/* Order Items */
.order-item {
    border: 1px solid #e5e7eb;
    border-radius: 6px;
    padding: 8px;
    background: #f9fafb;
}

.order-item-name {
    font-weight: 600;
    font-size: 0.875rem;
    margin-bottom: 2px;
}

.order-item-controls {
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-top: 8px;
}

.quantity-btn {
    width: 28px;
    height: 28px;
    border-radius: 4px;
    border: 1px solid #d1d5db;
    background: white;
    display: flex;
    align-items: center;
    justify-content: center;
    cursor: pointer;
    font-size: 0.875rem;
    transition: all 0.2s ease;
}

.quantity-btn:hover {
    background: #f3f4f6;
    border-color: var(--primary-color);
}

.quantity-display {
    min-width: 40px;
    text-align: center;
    font-weight: 600;
}

/* Kitchen Orders */
.kitchen-order {
    border: 2px solid #e5e7eb;
    border-radius: 12px;
    padding: 16px;
    background: white;
    transition: all 0.3s ease;
}

.kitchen-order.preparing {
    border-color: var(--warning-color);
    background-color: #fffbeb;
}

.kitchen-order.ready {
    border-color: var(--success-color);
    background-color: #f0fdf4;
}

.kitchen-order.urgent {
    border-color: var(--error-color);
    background-color: #fef2f2;
    animation: pulse 2s infinite;
}

@keyframes pulse {
    0%, 100% { opacity: 1; }
    50% { opacity: 0.8; }
}

.order-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 12px;
    padding-bottom: 8px;
    border-bottom: 1px solid #e5e7eb;
}

.order-number {
    font-weight: 700;
    font-size: 1.125rem;
}

.order-time {
    color: #6b7280;
    font-size: 0.875rem;
}

/* Status Indicators */
.status-indicator {
    padding: 4px 8px;
    border-radius: 12px;
    font-size: 0.75rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.025em;
}

.status-ordered { background: #dbeafe; color: #1e40af; }
.status-preparing { background: #fef3c7; color: #92400e; }
.status-ready { background: #d1fae5; color: #047857; }
.status-served { background: #f3f4f6; color: #374151; }

/* Responsive Design */
@media (max-width: 768px) {
    .tab-button {
        padding: 8px 12px;
        font-size: 0.875rem;
    }
    
    .tab-button i {
        display: none;
    }
    
    .menu-item {
        padding: 8px;
    }
    
    .kitchen-order {
        padding: 12px;
    }
    
    /* Stack order sections vertically on mobile */
    .lg\\:col-span-4 > div:first-child {
        order: 2;
    }
    
    .lg\\:col-span-4 > div:nth-child(2) {
        order: 1;
    }
    
    .lg\\:col-span-4 > div:last-child {
        order: 3;
    }
}

/* Touch Optimizations */
@media (pointer: coarse) {
    button, .table-item, .menu-item {
        min-height: 44px;
    }
    
    .quantity-btn {
        width: 36px;
        height: 36px;
    }
}

/* Loading States */
.loading {
    opacity: 0.6;
    pointer-events: none;
}

.skeleton {
    background: linear-gradient(90deg, #f0f0f0 25%, #e0e0e0 50%, #f0f0f0 75%);
    background-size: 200% 100%;
    animation: loading 1.5s infinite;
}

@keyframes loading {
    0% { background-position: 200% 0; }
    100% { background-position: -200% 0; }
}

/* Toast Notifications */
.toast {
    padding: 12px 16px;
    border-radius: 8px;
    color: white;
    font-weight: 500;
    min-width: 300px;
    box-shadow: 0 10px 25px rgba(0, 0, 0, 0.1);
    animation: slideIn 0.3s ease-out;
    position: relative;
    overflow: hidden;
}

.toast::before {
    content: '';
    position: absolute;
    top: 0;
    left: 0;
    width: 100%;
    height: 3px;
    animation: progress 3s linear forwards;
}

.toast.success {
    background: var(--success-color);
}

.toast.success::before {
    background: rgba(255, 255, 255, 0.3);
}

.toast.error {
    background: var(--error-color);
}

.toast.error::before {
    background: rgba(255, 255, 255, 0.3);
}

.toast.warning {
    background: var(--warning-color);
}

.toast.warning::before {
    background: rgba(255, 255, 255, 0.3);
}

@keyframes slideIn {
    from { transform: translateX(100%); opacity: 0; }
    to { transform: translateX(0); opacity: 1; }
}

@keyframes progress {
    from { width: 100%; }
    to { width: 0%; }
}

/* Chart Containers */
.chart-container {
    position: relative;
    height: 300px;
    margin-bottom: 16px;
}

/* Print Styles */
@media print {
    .no-print {
        display: none !important;
    }
    
    body {
        background: white !important;
        color: black !important;
    }
    
    .bg-white, .bg-gray-800 {
        background: white !important;
    }
    
    .text-white, .text-gray-900 {
        color: black !important;
    }
}

/* Offline Indicator */
.offline-indicator {
    position: fixed;
    top: 0;
    left: 0;
    right: 0;
    background: var(--warning-color);
    color: white;
    padding: 8px;
    text-align: center;
    font-weight: 600;
    z-index: 1000;
    transform: translateY(-100%);
    transition: transform 0.3s ease;
}

.offline-indicator.show {
    transform: translateY(0);
}

/* Custom Scrollbar */
::-webkit-scrollbar {
    width: 6px;
}

::-webkit-scrollbar-track {
    background: #f1f1f1;
    border-radius: 3px;
}

::-webkit-scrollbar-thumb {
    background: #c1c1c1;
    border-radius: 3px;
}

::-webkit-scrollbar-thumb:hover {
    background: #a1a1a1;
}

/* Focus Styles for Accessibility */
button:focus, input:focus, select:focus {
    outline: 2px solid var(--primary-color);
    outline-offset: 2px;
}

/* High Contrast Mode Support */
@media (prefers-contrast: high) {
    .table-item, .menu-item, .order-item {
        border-width: 2px;
    }
}

/* Reduced Motion Support */
@media (prefers-reduced-motion: reduce) {
    *, *::before, *::after {
        animation-duration: 0.01ms !important;
        animation-iteration-count: 1 !important;
        transition-duration: 0.01ms !important;
    }
}'''

with open('restaurant-pos-app/css/styles.css', 'w', encoding='utf-8') as f:
    f.write(css_content)

print("Created comprehensive CSS stylesheet with responsive design and accessibility features")