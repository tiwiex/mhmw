# MHMW Core DocTypes Summary

## Overview
All DocTypes are prefixed with `mhmw` for easy identification and organization.

## Created DocTypes

### 1. **MHMW Property** (`mhmw_property`)
Main property listing DocType with comprehensive fields for property details.

**Key Features:**
- Property information (title, type, status)
- Complete address fields (Texas-focused)
- Property specifications (bedrooms, bathrooms, square feet, etc.)
- Pricing with AI valuation support
- Property images (child table)
- Owner information
- AI features (risk score, fraud indicators, recommendations)
- Metadata (views, inquiries, featured status)

**Fields:**
- Naming series: `PROP-.YYYY.-`
- Property types: Residential, Commercial, Land, Condo, Townhouse, Multi-Family
- Status: Draft, Pending Approval, Active, Sold, Removed, Expired
- AI valuation and confidence scoring
- Risk scoring and fraud detection

**Python Controller:**
- Validates Texas-only for MVP
- Validates pricing
- Auto-generates full address
- Triggers AI valuation on price/property changes

---

### 2. **MHMW Property Image** (`mhmw_property_image`)
Child table for property images attached to properties.

**Key Features:**
- Image attachment
- Image title and description
- Primary image flag
- Sort order for image display

**Fields:**
- Image (Attach Image)
- Image title
- Image description
- Is primary
- Sort order

---

### 3. **MHMW Property Inquiry** (`mhmw_property_inquiry`)
Manages inquiries from buyers to property owners.

**Key Features:**
- Links to property and inquirer
- Inquiry message and status tracking
- Owner response capability
- Email notifications (placeholder)

**Fields:**
- Naming series: `INQ-.YYYY.-`
- Property link
- Inquirer details (name, email, phone)
- Inquiry message
- Status: New, Read, Responded, Closed
- Owner response
- Metadata (date, read status, source)

**Python Controller:**
- Validates email format
- Auto-fetches property title
- Updates property inquiry count
- Sends notifications to owners

---

### 4. **MHMW Property Owner** (`mhmw_property_owner`)
Extended profile for property owners.

**Key Features:**
- Links to User
- Contact information
- Address details
- Profile image and bio
- Verification status
- Statistics (listings, inquiries, response rate)

**Fields:**
- User link (unique)
- Full name, email, phone
- Address fields
- Profile image and bio
- Verification status (Pending, Verified, Rejected)
- Statistics (auto-calculated)

**Python Controller:**
- Fetches user details
- Auto-updates statistics on save

---

### 5. **MHMW Property Buyer** (`mhmw_property_buyer`)
Extended profile for property buyers with search preferences.

**Key Features:**
- Links to User
- Search preferences (property type, price range, bedrooms, etc.)
- Preferred locations (cities, counties)
- Profile information
- Activity statistics

**Fields:**
- User link (unique)
- Full name, email, phone
- Search preferences (type, price range, bedrooms, bathrooms)
- Preferred cities and counties
- Profile image and bio
- Activity stats (saved properties, inquiries, last search)

**Python Controller:**
- Validates price range
- Fetches user details
- Updates statistics

---

### 6. **MHMW Settings** (`mhmw_settings`)
Single DocType for application-wide settings.

**Key Features:**
- General settings (app name, currency, state)
- AI configuration (valuation, fraud detection)
- Listing settings (auto-approve, expiry, image limits)
- Email settings
- Integration settings (Google Maps)

**Fields:**
- General: App name, default currency, default state
- AI Settings: Enable/disable AI features, API keys and URLs, risk thresholds
- Listing: Auto-approve, expiry days, max images
- Email: Admin email, notification email, enable/disable
- Integrations: Google Maps API key

**Python Controller:**
- Helper function to get settings: `get_settings()`

---

## Permissions Structure

### Roles (to be created):
- **MHMW Property Owner**: Can create/edit properties, view inquiries
- **MHMW Property Buyer**: Can view properties, create inquiries
- **System Manager**: Full access to all DocTypes

---

## Next Steps

1. **Create Custom Roles**: Set up MHMW Property Owner and MHMW Property Buyer roles
2. **Install DocTypes**: Run `bench migrate` to install all DocTypes
3. **Create API Endpoints**: Build REST APIs for website frontend
4. **Build Website Pages**: Create property listing, search, and detail pages
5. **Integrate AI Services**: Connect AI valuation and fraud detection APIs
6. **Set up Permissions**: Configure role-based access control

---

## File Structure

```
my_house_my_way/
├── doctype/
│   ├── mhmw_property/
│   │   ├── __init__.py
│   │   ├── mhmw_property.json
│   │   └── mhmw_property.py
│   ├── mhmw_property_image/
│   │   ├── __init__.py
│   │   └── mhmw_property_image.json
│   ├── mhmw_property_inquiry/
│   │   ├── __init__.py
│   │   ├── mhmw_property_inquiry.json
│   │   └── mhmw_property_inquiry.py
│   ├── mhmw_property_owner/
│   │   ├── __init__.py
│   │   ├── mhmw_property_owner.json
│   │   └── mhmw_property_owner.py
│   ├── mhmw_property_buyer/
│   │   ├── __init__.py
│   │   ├── mhmw_property_buyer.json
│   │   └── mhmw_property_buyer.py
│   └── mhmw_settings/
│       ├── __init__.py
│       ├── mhmw_settings.json
│       └── mhmw_settings.py
```

---

**Created**: November 2024  
**Status**: Core DocTypes Complete

