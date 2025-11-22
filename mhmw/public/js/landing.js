/**
 * MHMW Landing Page JavaScript
 * Standard JavaScript (not Frappe JS) for website frontend
 */

(function() {
	'use strict';

	// Initialize when DOM is ready
	document.addEventListener('DOMContentLoaded', function() {
		initAdvancedSearch();
		initPropertySearch();
		loadFeaturedProperties();
		loadStatistics();
	});

	/**
	 * Toggle Advanced Search
	 */
	function initAdvancedSearch() {
		const toggleBtn = document.getElementById('toggle-advanced');
		const advancedSearch = document.getElementById('advanced-search');
		
		if (toggleBtn && advancedSearch) {
			toggleBtn.addEventListener('click', function(e) {
				e.preventDefault();
				const isVisible = advancedSearch.style.display !== 'none';
				advancedSearch.style.display = isVisible ? 'none' : 'block';
				
				const icon = toggleBtn.querySelector('i');
				if (icon) {
					icon.style.transform = isVisible ? 'rotate(0deg)' : 'rotate(180deg)';
				}
			});
		}
	}

	/**
	 * Handle Property Search Form Submission
	 */
	function initPropertySearch() {
		const searchForm = document.getElementById('property-search-form');
		
		if (searchForm) {
			searchForm.addEventListener('submit', function(e) {
				e.preventDefault();
				
				const formData = new FormData(searchForm);
				const params = new URLSearchParams();
				
				// Add form data to params
				for (const [key, value] of formData.entries()) {
					if (value) {
						params.append(key, value);
					}
				}
				
				// Redirect to properties page with search params
				window.location.href = '/properties?' + params.toString();
			});
		}
	}

	/**
	 * Load Featured Properties
	 */
	function loadFeaturedProperties() {
		const container = document.getElementById('featured-properties');
		if (!container) return;

		// Show loading state
		container.innerHTML = '<div class="loading-spinner"><i class="fas fa-spinner fa-spin"></i> Loading properties...</div>';

		// Fetch featured properties from API
		fetch('/api/method/mhmw.my_house_my_way.api.properties.get_featured_properties', {
			method: 'GET',
			headers: {
				'Content-Type': 'application/json',
				'X-Frappe-CSRF-Token': csrfToken || ''
			}
		})
		.then(response => {
			if (!response.ok) {
				throw new Error('Failed to load properties');
			}
			return response.json();
		})
		.then(data => {
			displayProperties(data.message || []);
		})
		.catch(error => {
			console.error('Error loading properties:', error);
			container.innerHTML = '<div class="loading-spinner">Unable to load properties at this time. Please try again later.</div>';
		});
	}

	/**
	 * Display Properties in Grid
	 */
	function displayProperties(properties) {
		const container = document.getElementById('featured-properties');
		if (!container) return;

		if (!properties || properties.length === 0) {
			container.innerHTML = '<div class="loading-spinner">No featured properties available at this time.</div>';
			return;
		}

		const propertiesHTML = properties.map(property => {
			const primaryImage = property.primary_image || property.image_url || null;
			const price = formatCurrency(property.listing_price);
			const location = formatLocation(property);
			const specs = formatSpecs(property);

			return `
				<div class="property-card" onclick="window.location.href='/properties/${property.name}'">
					${primaryImage 
						? `<img src="${primaryImage}" alt="${property.property_title}" class="property-image" onerror="this.style.display='none'; this.nextElementSibling.style.display='flex';">`
						: ''
					}
					<div class="property-image-placeholder" style="display: ${primaryImage ? 'none' : 'flex'};">
						<i class="fas fa-home"></i>
					</div>
					<div class="property-content">
						<div class="property-price">${price}</div>
						<div class="property-title">${escapeHtml(property.property_title)}</div>
						<div class="property-location">
							<i class="fas fa-map-marker-alt"></i>
							${escapeHtml(location)}
						</div>
						${specs ? `<div class="property-specs">${specs}</div>` : ''}
					</div>
				</div>
			`;
		}).join('');

		container.innerHTML = propertiesHTML;
	}

	/**
	 * Format Currency
	 */
	function formatCurrency(amount) {
		if (!amount) return 'Price on request';
		return new Intl.NumberFormat('en-US', {
			style: 'currency',
			currency: 'USD',
			minimumFractionDigits: 0,
			maximumFractionDigits: 0
		}).format(amount);
	}

	/**
	 * Format Location
	 */
	function formatLocation(property) {
		const parts = [];
		if (property.city) parts.push(property.city);
		if (property.county) parts.push(property.county);
		if (property.state) parts.push(property.state);
		if (property.zip_code) parts.push(property.zip_code);
		return parts.length > 0 ? parts.join(', ') : 'Location not specified';
	}

	/**
	 * Format Property Specs
	 */
	function formatSpecs(property) {
		const specs = [];
		if (property.bedrooms) {
			specs.push(`<div class="property-spec"><i class="fas fa-bed"></i> ${property.bedrooms} Bed${property.bedrooms > 1 ? 's' : ''}</div>`);
		}
		if (property.bathrooms) {
			specs.push(`<div class="property-spec"><i class="fas fa-bath"></i> ${property.bathrooms} Bath${property.bathrooms > 1 ? 's' : ''}</div>`);
		}
		if (property.square_feet) {
			specs.push(`<div class="property-spec"><i class="fas fa-ruler-combined"></i> ${formatNumber(property.square_feet)} sq ft</div>`);
		}
		return specs.join('');
	}

	/**
	 * Format Number with Commas
	 */
	function formatNumber(num) {
		return new Intl.NumberFormat('en-US').format(num);
	}

	/**
	 * Escape HTML to prevent XSS
	 */
	function escapeHtml(text) {
		if (!text) return '';
		const div = document.createElement('div');
		div.textContent = text;
		return div.innerHTML;
	}

	/**
	 * Load Statistics
	 */
	function loadStatistics() {
		fetch('/api/method/mhmw.my_house_my_way.api.properties.get_statistics', {
			method: 'GET',
			headers: {
				'Content-Type': 'application/json',
				'X-Frappe-CSRF-Token': csrfToken || ''
			}
		})
		.then(response => {
			if (!response.ok) {
				throw new Error('Failed to load statistics');
			}
			return response.json();
		})
		.then(data => {
			const stats = data.message || {};
			animateNumber('stat-properties', stats.total_properties || 0);
			animateNumber('stat-owners', stats.total_owners || 0);
			animateNumber('stat-buyers', stats.total_buyers || 0);
			animateNumber('stat-cities', stats.total_cities || 0);
		})
		.catch(error => {
			console.error('Error loading statistics:', error);
		});
	}

	/**
	 * Animate Number Counter
	 */
	function animateNumber(elementId, targetValue) {
		const element = document.getElementById(elementId);
		if (!element) return;

		const duration = 2000; // 2 seconds
		const startValue = 0;
		const increment = targetValue / (duration / 16); // 60fps
		let currentValue = startValue;

		const timer = setInterval(() => {
			currentValue += increment;
			if (currentValue >= targetValue) {
				currentValue = targetValue;
				clearInterval(timer);
			}
			element.textContent = Math.floor(currentValue).toLocaleString();
		}, 16);
	}

})();

