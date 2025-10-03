// Azure Tenant Audit - Main JavaScript
// Global state
let appState = {
    subscriptions: [],
    resources: [],
    advisorRecommendations: [],
    defenderRecommendations: [],
    summary: null,
    charts: {
        resourceType: null,
        resourceLocation: null
    }
};

// Initialize application
document.addEventListener('DOMContentLoaded', function() {
    console.log('Azure Tenant Audit Tool - Initializing...');
    initializeNavigation();
    initializeEventListeners();
    checkAuthentication();
    loadDashboard();
});

// ===================================
// NAVIGATION
// ===================================
function initializeNavigation() {
    document.querySelectorAll('.nav-link[data-section]').forEach(link => {
        link.addEventListener('click', function(e) {
            e.preventDefault();
            const section = this.getAttribute('data-section');
            showSection(section);
            
            // Update active state
            document.querySelectorAll('.nav-link').forEach(l => l.classList.remove('active'));
            this.classList.add('active');
        });
    });
}

function showSection(sectionName) {
    // Hide all sections
    document.querySelectorAll('.content-section').forEach(section => {
        section.classList.remove('active');
    });
    
    // Show target section
    const targetSection = document.getElementById(`${sectionName}-section`);
    if (targetSection) {
        targetSection.classList.add('active');
        
        // Load section data
        switch(sectionName) {
            case 'dashboard':
                loadDashboard();
                break;
            case 'subscriptions':
                loadSubscriptions();
                break;
            case 'resources':
                loadResources();
                break;
            case 'advisor':
                loadAdvisorRecommendations();
                break;
            case 'defender':
                loadDefenderRecommendations();
                break;
            case 'cleanup':
                loadCleanupSection();
                break;
        }
    }
}

// ===================================
// AUTHENTICATION
// ===================================
async function checkAuthentication() {
    try {
        const response = await fetch('/api/auth/test');
        const data = await response.json();
        
        const authStatus = document.getElementById('auth-status');
        if (authStatus) {
            if (data.success) {
                authStatus.className = 'alert alert-success';
                authStatus.innerHTML = `<i class="bi bi-check-circle"></i> ${data.message}`;
            } else {
                authStatus.className = 'alert alert-danger';
                authStatus.innerHTML = `<i class="bi bi-x-circle"></i> Authentication failed: ${data.message}`;
            }
        }
    } catch (error) {
        console.error('Authentication check failed:', error);
        showNotification('Failed to check authentication', 'danger');
    }
}

// ===================================
// DASHBOARD
// ===================================
async function loadDashboard() {
    showLoading('dashboard');
    
    try {
        // Load summary
        const summaryResponse = await fetch('/api/inventory/summary');
        if (summaryResponse.ok) {
            appState.summary = await summaryResponse.json();
            updateDashboardSummary(appState.summary);
        }
        
        // Load advisor recommendations count
        const advisorResponse = await fetch('/api/advisor/recommendations');
        if (advisorResponse.ok) {
            const advisorData = await advisorResponse.json();
            document.getElementById('advisor-recommendations').textContent = advisorData.total || 0;
        }
        
        // Load defender recommendations count
        const defenderResponse = await fetch('/api/defender/recommendations');
        if (defenderResponse.ok) {
            const defenderData = await defenderResponse.json();
            document.getElementById('defender-findings').textContent = defenderData.total || 0;
        }
        
    } catch (error) {
        console.error('Error loading dashboard:', error);
        showNotification('Error loading dashboard data', 'danger');
    } finally {
        hideLoading('dashboard');
    }
}

function updateDashboardSummary(summary) {
    document.getElementById('total-subscriptions').textContent = summary.total_subscriptions || 0;
    document.getElementById('enabled-subscriptions').textContent = summary.enabled_subscriptions || 0;
    document.getElementById('total-resources').textContent = summary.total_resources || 0;
    
    // Update charts
    if (summary.resources_by_type) {
        updateResourceTypeChart(summary.resources_by_type);
    }
    if (summary.resources_by_location) {
        updateResourceLocationChart(summary.resources_by_location);
    }
}

function updateResourceTypeChart(data) {
    const ctx = document.getElementById('resourceTypeChart');
    if (!ctx) return;
    
    // Get top 10 resource types
    const sorted = Object.entries(data)
        .sort((a, b) => b[1] - a[1])
        .slice(0, 10);
    
    const labels = sorted.map(item => item[0].split('/').pop());
    const values = sorted.map(item => item[1]);
    
    if (appState.charts.resourceType) {
        appState.charts.resourceType.destroy();
    }
    
    appState.charts.resourceType = new Chart(ctx, {
        type: 'bar',
        data: {
            labels: labels,
            datasets: [{
                label: 'Resource Count',
                data: values,
                backgroundColor: 'rgba(0, 120, 212, 0.8)',
                borderColor: 'rgba(0, 120, 212, 1)',
                borderWidth: 1
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: true,
            plugins: {
                legend: { display: false }
            },
            scales: {
                y: { beginAtZero: true }
            }
        }
    });
}

function updateResourceLocationChart(data) {
    const ctx = document.getElementById('resourceLocationChart');
    if (!ctx) return;
    
    const labels = Object.keys(data);
    const values = Object.values(data);
    
    // Generate colors
    const colors = generateColors(labels.length);
    
    if (appState.charts.resourceLocation) {
        appState.charts.resourceLocation.destroy();
    }
    
    appState.charts.resourceLocation = new Chart(ctx, {
        type: 'doughnut',
        data: {
            labels: labels,
            datasets: [{
                data: values,
                backgroundColor: colors,
                borderWidth: 2,
                borderColor: '#fff'
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: true,
            plugins: {
                legend: {
                    position: 'right'
                }
            }
        }
    });
}

// ===================================
// SUBSCRIPTIONS
// ===================================
async function loadSubscriptions() {
    const tbody = document.getElementById('subscriptions-tbody');
    tbody.innerHTML = '<tr><td colspan="4" class="text-center"><div class="spinner-border" role="status"></div></td></tr>';
    
    try {
        const response = await fetch('/api/inventory/subscriptions');
        if (!response.ok) throw new Error('Failed to load subscriptions');
        
        appState.subscriptions = await response.json();
        displaySubscriptions(appState.subscriptions);
        
    } catch (error) {
        console.error('Error loading subscriptions:', error);
        tbody.innerHTML = '<tr><td colspan="4" class="text-center text-danger">Error loading subscriptions</td></tr>';
        showNotification('Error loading subscriptions', 'danger');
    }
}

function displaySubscriptions(subscriptions) {
    const tbody = document.getElementById('subscriptions-tbody');
    
    if (!subscriptions || subscriptions.length === 0) {
        tbody.innerHTML = '<tr><td colspan="4" class="text-center">No subscriptions found</td></tr>';
        return;
    }
    
    tbody.innerHTML = subscriptions.map(sub => `
        <tr>
            <td><strong>${escapeHtml(sub.name)}</strong></td>
            <td><code>${escapeHtml(sub.subscription_id)}</code></td>
            <td>
                <span class="badge bg-${sub.state === 'Enabled' ? 'success' : 'secondary'}">
                    ${escapeHtml(sub.state)}
                </span>
            </td>
            <td>
                <button class="btn btn-sm btn-primary" onclick="viewSubscriptionResources('${sub.subscription_id}')">
                    <i class="bi bi-eye"></i> View Resources
                </button>
            </td>
        </tr>
    `).join('');
}

async function viewSubscriptionResources(subscriptionId) {
    showSection('resources');
    // Load resources for this subscription
    await loadResourcesBySubscription(subscriptionId);
}

// ===================================
// RESOURCES
// ===================================
async function loadResources() {
    const tbody = document.getElementById('resources-tbody');
    tbody.innerHTML = '<tr><td colspan="6" class="text-center"><div class="spinner-border" role="status"></div></td></tr>';
    
    try {
        const response = await fetch('/api/inventory/resources');
        if (!response.ok) throw new Error('Failed to load resources');
        
        appState.resources = await response.json();
        displayResources(appState.resources);
        populateResourceFilters(appState.resources);
        
    } catch (error) {
        console.error('Error loading resources:', error);
        tbody.innerHTML = '<tr><td colspan="6" class="text-center text-danger">Error loading resources</td></tr>';
        showNotification('Error loading resources', 'danger');
    }
}

async function loadResourcesBySubscription(subscriptionId) {
    const tbody = document.getElementById('resources-tbody');
    tbody.innerHTML = '<tr><td colspan="6" class="text-center"><div class="spinner-border" role="status"></div></td></tr>';
    
    try {
        const response = await fetch(`/api/inventory/resources/subscription/${subscriptionId}`);
        if (!response.ok) throw new Error('Failed to load resources');
        
        const resources = await response.json();
        displayResources(resources);
        populateResourceFilters(resources);
        
    } catch (error) {
        console.error('Error loading resources:', error);
        tbody.innerHTML = '<tr><td colspan="6" class="text-center text-danger">Error loading resources</td></tr>';
    }
}

function displayResources(resources) {
    const tbody = document.getElementById('resources-tbody');
    
    if (!resources || resources.length === 0) {
        tbody.innerHTML = '<tr><td colspan="6" class="text-center">No resources found</td></tr>';
        return;
    }
    
    tbody.innerHTML = resources.map(resource => `
        <tr>
            <td><strong>${escapeHtml(resource.name)}</strong></td>
            <td><small>${escapeHtml(resource.type)}</small></td>
            <td>${escapeHtml(resource.resource_group)}</td>
            <td>${escapeHtml(resource.location)}</td>
            <td><small>${escapeHtml(resource.subscription_id.substring(0, 8))}...</small></td>
            <td>
                <button class="btn btn-sm btn-outline-danger" onclick="confirmDeleteResource('${escapeHtml(resource.id)}')">
                    <i class="bi bi-trash"></i>
                </button>
            </td>
        </tr>
    `).join('');
}

function populateResourceFilters(resources) {
    // Get unique types and locations
    const types = [...new Set(resources.map(r => r.type))].sort();
    const locations = [...new Set(resources.map(r => r.location))].sort();
    
    // Populate type filter
    const typeFilter = document.getElementById('resource-type-filter');
    if (typeFilter) {
        typeFilter.innerHTML = '<option value="">All Types</option>' + 
            types.map(type => `<option value="${escapeHtml(type)}">${escapeHtml(type)}</option>`).join('');
    }
    
    // Populate location filter
    const locationFilter = document.getElementById('resource-location-filter');
    if (locationFilter) {
        locationFilter.innerHTML = '<option value="">All Locations</option>' + 
            locations.map(loc => `<option value="${escapeHtml(loc)}">${escapeHtml(loc)}</option>`).join('');
    }
}

// ===================================
// AZURE ADVISOR
// ===================================
async function loadAdvisorRecommendations() {
    const tbody = document.getElementById('advisor-tbody');
    tbody.innerHTML = '<tr><td colspan="5" class="text-center"><div class="spinner-border" role="status"></div></td></tr>';
    
    try {
        const response = await fetch('/api/advisor/recommendations');
        if (!response.ok) throw new Error('Failed to load Advisor recommendations');
        
        const data = await response.json();
        appState.advisorRecommendations = data.recommendations || [];
        
        displayAdvisorRecommendations(appState.advisorRecommendations);
        updateAdvisorSummary(data.summary || {});
        
    } catch (error) {
        console.error('Error loading Advisor recommendations:', error);
        tbody.innerHTML = '<tr><td colspan="5" class="text-center text-danger">Error loading recommendations</td></tr>';
        showNotification('Error loading Advisor recommendations', 'danger');
    }
}

function displayAdvisorRecommendations(recommendations) {
    const tbody = document.getElementById('advisor-tbody');
    
    if (!recommendations || recommendations.length === 0) {
        tbody.innerHTML = '<tr><td colspan="5" class="text-center">No recommendations found</td></tr>';
        return;
    }
    
    tbody.innerHTML = recommendations.map(rec => `
        <tr>
            <td>
                <span class="badge badge-${rec.category.toLowerCase()}">
                    ${escapeHtml(rec.category)}
                </span>
            </td>
            <td>
                <span class="impact-${rec.impact.toLowerCase()}">
                    ${escapeHtml(rec.impact)}
                </span>
            </td>
            <td>${escapeHtml(rec.short_description)}</td>
            <td><small>${escapeHtml(rec.solution)}</small></td>
            <td><small>${escapeHtml(rec.impacted_resource)}</small></td>
        </tr>
    `).join('');
}

function updateAdvisorSummary(summary) {
    const byCategory = summary.by_category || {};
    document.getElementById('advisor-cost').textContent = byCategory.Cost || 0;
    document.getElementById('advisor-performance').textContent = byCategory.Performance || 0;
    document.getElementById('advisor-security').textContent = byCategory.Security || 0;
    document.getElementById('advisor-reliability').textContent = byCategory.Reliability || byCategory.OperationalExcellence || 0;
}

// ===================================
// MICROSOFT DEFENDER
// ===================================
async function loadDefenderRecommendations() {
    const tbody = document.getElementById('defender-tbody');
    tbody.innerHTML = '<tr><td colspan="5" class="text-center"><div class="spinner-border" role="status"></div></td></tr>';
    
    try {
        const response = await fetch('/api/defender/recommendations');
        if (!response.ok) throw new Error('Failed to load Defender recommendations');
        
        const data = await response.json();
        appState.defenderRecommendations = data.recommendations || [];
        
        displayDefenderRecommendations(appState.defenderRecommendations);
        
    } catch (error) {
        console.error('Error loading Defender recommendations:', error);
        tbody.innerHTML = '<tr><td colspan="5" class="text-center text-danger">Error loading recommendations</td></tr>';
        showNotification('Error loading Defender recommendations', 'danger');
    }
}

function displayDefenderRecommendations(recommendations) {
    const tbody = document.getElementById('defender-tbody');
    
    if (!recommendations || recommendations.length === 0) {
        tbody.innerHTML = '<tr><td colspan="5" class="text-center">No security findings</td></tr>';
        return;
    }
    
    tbody.innerHTML = recommendations.map(rec => `
        <tr>
            <td>
                <span class="badge bg-${getSeverityColor(rec.severity)}">
                    ${escapeHtml(rec.severity)}
                </span>
            </td>
            <td>
                <span class="badge bg-${getStatusColor(rec.status)}">
                    ${escapeHtml(rec.status)}
                </span>
            </td>
            <td><strong>${escapeHtml(rec.display_name)}</strong></td>
            <td><small>${escapeHtml(rec.description)}</small></td>
            <td><small>${escapeHtml(rec.resource_details)}</small></td>
        </tr>
    `).join('');
}

// ===================================
// CLEANUP / DELETION
// ===================================
function loadCleanupSection() {
    // Populate subscription dropdown
    populateCleanupSubscriptions();
}

async function populateCleanupSubscriptions() {
    try {
        if (appState.subscriptions.length === 0) {
            const response = await fetch('/api/inventory/subscriptions');
            if (response.ok) {
                appState.subscriptions = await response.json();
            }
        }
        
        const select = document.getElementById('subscription-id-delete');
        if (select) {
            select.innerHTML = '<option value="">Select subscription...</option>' +
                appState.subscriptions
                    .filter(sub => sub.state === 'Enabled')
                    .map(sub => `<option value="${escapeHtml(sub.subscription_id)}">${escapeHtml(sub.name)}</option>`)
                    .join('');
        }
    } catch (error) {
        console.error('Error populating subscriptions:', error);
    }
}

function confirmDeleteResource(resourceId) {
    if (confirm(`Are you sure you want to delete this resource?\n\n${resourceId}\n\nThis action cannot be undone!`)) {
        deleteResource(resourceId);
    }
}

async function deleteResource(resourceId) {
    try {
        showNotification('Deleting resource...', 'info');
        
        const response = await fetch('/api/cleanup/resource', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                resource_id: resourceId,
                api_version: '2021-04-01'
            })
        });
        
        const result = await response.json();
        
        if (result.success) {
            showNotification('Resource deleted successfully', 'success');
            addDeletionHistory('Resource', resourceId, true, result.message);
            // Reload resources
            loadResources();
        } else {
            showNotification(`Failed to delete resource: ${result.message}`, 'danger');
            addDeletionHistory('Resource', resourceId, false, result.message);
        }
        
    } catch (error) {
        console.error('Error deleting resource:', error);
        showNotification('Error deleting resource', 'danger');
    }
}

// ===================================
// EVENT LISTENERS
// ===================================
function initializeEventListeners() {
    // Resource search
    const resourceSearch = document.getElementById('resource-search');
    if (resourceSearch) {
        resourceSearch.addEventListener('input', filterResources);
    }
    
    // Resource type filter
    const typeFilter = document.getElementById('resource-type-filter');
    if (typeFilter) {
        typeFilter.addEventListener('change', filterResources);
    }
    
    // Resource location filter
    const locationFilter = document.getElementById('resource-location-filter');
    if (locationFilter) {
        locationFilter.addEventListener('change', filterResources);
    }
    
    // Export buttons
    const exportJsonBtn = document.getElementById('export-json-btn');
    if (exportJsonBtn) {
        exportJsonBtn.addEventListener('click', () => exportResources('json'));
    }
    
    const exportCsvBtn = document.getElementById('export-csv-btn');
    if (exportCsvBtn) {
        exportCsvBtn.addEventListener('click', () => exportResources('csv'));
    }
    
    // Delete resource form
    const deleteResourceForm = document.getElementById('delete-resource-form');
    if (deleteResourceForm) {
        deleteResourceForm.addEventListener('submit', handleDeleteResourceSubmit);
    }
    
    // Delete resource group form
    const deleteRgForm = document.getElementById('delete-rg-form');
    if (deleteRgForm) {
        deleteRgForm.addEventListener('submit', handleDeleteResourceGroupSubmit);
    }
}

function filterResources() {
    const searchTerm = document.getElementById('resource-search')?.value.toLowerCase() || '';
    const typeFilter = document.getElementById('resource-type-filter')?.value || '';
    const locationFilter = document.getElementById('resource-location-filter')?.value || '';
    
    const filtered = appState.resources.filter(resource => {
        const matchesSearch = !searchTerm || 
            resource.name.toLowerCase().includes(searchTerm) ||
            resource.type.toLowerCase().includes(searchTerm) ||
            resource.resource_group.toLowerCase().includes(searchTerm);
        
        const matchesType = !typeFilter || resource.type === typeFilter;
        const matchesLocation = !locationFilter || resource.location === locationFilter;
        
        return matchesSearch && matchesType && matchesLocation;
    });
    
    displayResources(filtered);
}

async function exportResources(format) {
    try {
        showNotification(`Exporting resources as ${format.toUpperCase()}...`, 'info');
        
        const dataStr = format === 'json' 
            ? JSON.stringify(appState.resources, null, 2)
            : convertToCSV(appState.resources);
        
        const blob = new Blob([dataStr], { type: format === 'json' ? 'application/json' : 'text/csv' });
        const url = URL.createObjectURL(blob);
        const link = document.createElement('a');
        link.href = url;
        link.download = `azure-resources-${new Date().toISOString().split('T')[0]}.${format}`;
        link.click();
        URL.revokeObjectURL(url);
        
        showNotification('Export successful', 'success');
    } catch (error) {
        console.error('Error exporting resources:', error);
        showNotification('Error exporting resources', 'danger');
    }
}

async function handleDeleteResourceSubmit(e) {
    e.preventDefault();
    
    const resourceId = document.getElementById('resource-id-delete').value;
    const apiVersion = document.getElementById('api-version').value;
    
    if (!resourceId) {
        showNotification('Please enter a resource ID', 'warning');
        return;
    }
    
    try {
        showNotification('Deleting resource...', 'info');
        
        const response = await fetch('/api/cleanup/resource', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ resource_id: resourceId, api_version: apiVersion })
        });
        
        const result = await response.json();
        
        if (result.success) {
            showNotification('Resource deleted successfully', 'success');
            addDeletionHistory('Resource', resourceId, true, result.message);
            e.target.reset();
        } else {
            showNotification(`Failed: ${result.message}`, 'danger');
            addDeletionHistory('Resource', resourceId, false, result.message);
        }
    } catch (error) {
        console.error('Error deleting resource:', error);
        showNotification('Error deleting resource', 'danger');
    }
}

async function handleDeleteResourceGroupSubmit(e) {
    e.preventDefault();
    
    const subscriptionId = document.getElementById('subscription-id-delete').value;
    const rgName = document.getElementById('rg-name-delete').value;
    
    if (!subscriptionId || !rgName) {
        showNotification('Please fill in all fields', 'warning');
        return;
    }
    
    try {
        showNotification('Deleting resource group...', 'info');
        
        const response = await fetch('/api/cleanup/resource-group', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                subscription_id: subscriptionId,
                resource_group_name: rgName,
                confirm: true
            })
        });
        
        const result = await response.json();
        
        if (result.success) {
            showNotification('Resource group deleted successfully', 'success');
            addDeletionHistory('Resource Group', rgName, true, result.message);
            e.target.reset();
        } else {
            showNotification(`Failed: ${result.message}`, 'danger');
            addDeletionHistory('Resource Group', rgName, false, result.message);
        }
    } catch (error) {
        console.error('Error deleting resource group:', error);
        showNotification('Error deleting resource group', 'danger');
    }
}

function addDeletionHistory(type, resource, success, message) {
    const tbody = document.getElementById('deletion-history');
    if (!tbody) return;
    
    // Remove "no deletions" message if it exists
    if (tbody.querySelector('td[colspan]')) {
        tbody.innerHTML = '';
    }
    
    const row = document.createElement('tr');
    row.innerHTML = `
        <td>${new Date().toLocaleString()}</td>
        <td>${escapeHtml(type)}</td>
        <td><small>${escapeHtml(resource)}</small></td>
        <td>
            <span class="badge bg-${success ? 'success' : 'danger'}">
                ${success ? 'Success' : 'Failed'}
            </span>
        </td>
        <td><small>${escapeHtml(message)}</small></td>
    `;
    tbody.insertBefore(row, tbody.firstChild);
}

// ===================================
// UTILITY FUNCTIONS
// ===================================
function showNotification(message, type = 'info') {
    const toast = document.getElementById('notification-toast');
    if (!toast) return;
    
    const toastBody = toast.querySelector('.toast-body');
    toastBody.textContent = message;
    
    toast.className = `toast bg-${type} text-white`;
    const bsToast = new bootstrap.Toast(toast);
    bsToast.show();
}

function showLoading(section) {
    // Implementation depends on your loading UI
    console.log(`Loading ${section}...`);
}

function hideLoading(section) {
    console.log(`Loaded ${section}`);
}

function escapeHtml(text) {
    if (!text) return '';
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}

function getSeverityColor(severity) {
    const colors = {
        'High': 'danger',
        'Medium': 'warning',
        'Low': 'info',
        'Unknown': 'secondary'
    };
    return colors[severity] || 'secondary';
}

function getStatusColor(status) {
    const colors = {
        'Healthy': 'success',
        'Unhealthy': 'danger',
        'NotApplicable': 'secondary',
        'Unknown': 'secondary'
    };
    return colors[status] || 'secondary';
}

function generateColors(count) {
    const colors = [
        'rgba(0, 120, 212, 0.8)',
        'rgba(16, 124, 16, 0.8)',
        'rgba(255, 140, 0, 0.8)',
        'rgba(209, 52, 56, 0.8)',
        'rgba(0, 188, 242, 0.8)',
        'rgba(107, 79, 187, 0.8)',
        'rgba(0, 153, 188, 0.8)',
        'rgba(232, 17, 35, 0.8)'
    ];
    
    const result = [];
    for (let i = 0; i < count; i++) {
        result.push(colors[i % colors.length]);
    }
    return result;
}

function convertToCSV(data) {
    if (!data || data.length === 0) return '';
    
    const headers = Object.keys(data[0]);
    const csvRows = [];
    
    // Add header row
    csvRows.push(headers.join(','));
    
    // Add data rows
    for (const row of data) {
        const values = headers.map(header => {
            const value = row[header];
            const escaped = ('' + value).replace(/"/g, '\\"');
            return `"${escaped}"`;
        });
        csvRows.push(values.join(','));
    }
    
    return csvRows.join('\n');
}

console.log('Azure Tenant Audit Tool - JavaScript loaded successfully');
