# 🧪 Hostel Finder MVP - Complete Testing Guide

## 📋 Available Test Scripts

### 1. **`test_all_endpoints.py`** - Comprehensive Test Suite
- **Purpose**: Tests all endpoints with full scenarios
- **Features**: 
  - Complete authentication flow
  - All CRUD operations
  - Authorization testing
  - Error handling
- **Usage**: `python test_all_endpoints.py`

### 2. **`test_specific_endpoints.py`** - Focused Endpoint Tests
- **Purpose**: Quick testing of individual endpoints
- **Features**:
  - Detailed endpoint testing
  - Role-based testing
  - Step-by-step validation
- **Usage**: `python test_specific_endpoints.py`

### 3. **`test_payloads.py`** - Payload Testing
- **Purpose**: Test specific endpoints with various payloads
- **Features**:
  - Detailed payload examples
  - Error case testing
  - Response validation
- **Usage**: `python test_payloads.py`

### 4. **`test_swagger_auth.py`** - Swagger Authentication Test
- **Purpose**: Verify Swagger authentication setup
- **Features**:
  - Swagger UI validation
  - Authentication flow testing
- **Usage**: `python test_swagger_auth.py`

### 5. **`test_hostel_creation.py`** - Hostel Creation Test
- **Purpose**: Test hostel creation functionality
- **Features**:
  - Hostel creation validation
  - Authorization testing
- **Usage**: `python test_hostel_creation.py`

### 6. **`run_tests.py`** - Test Runner
- **Purpose**: Interactive test suite runner
- **Features**:
  - Choose specific tests
  - Run all tests
  - Quick test options
- **Usage**: `python run_tests.py`

## 🚀 Quick Start

### **Prerequisites**
1. Start the application:
   ```bash
   python run.py
   ```

2. Ensure MySQL database is running with demo data

### **Run All Tests**
```bash
python run_tests.py
# Choose option 1 for comprehensive testing
```

### **Run Quick Tests**
```bash
python run_tests.py
# Choose 'quick' for fast testing
```

### **Run Specific Test**
```bash
python test_payloads.py  # Quick payload testing
python test_specific_endpoints.py  # Focused testing
```

## 📊 Test Results Summary

### **✅ Working Endpoints**
- **Authentication**: Login, Register, Token validation
- **User Management**: Profile, Update, Admin access
- **Hostel Management**: Create, Read, Update, Delete
- **Authorization**: Role-based access control
- **Error Handling**: Proper error responses

### **⚠️ Known Issues**
1. **Room Creation**: Missing `hostel_id` in request body
2. **Review Endpoints**: Need to be implemented
3. **Login Error**: Invalid login format (should use form data)

### **🔧 Test Coverage**
- **Public Endpoints**: ✅ Health, Root, OpenAPI
- **Authentication**: ✅ Login, Register, Token validation
- **User Endpoints**: ✅ Profile, Update, Admin functions
- **Hostel Endpoints**: ✅ CRUD operations, Authorization
- **Room Endpoints**: ⚠️ Schema issues need fixing
- **Review Endpoints**: ❌ Need implementation
- **Authorization**: ✅ Role-based access control
- **Error Handling**: ✅ Proper error responses

## 🎯 Test Scenarios

### **Authentication Flow**
1. **Register new user** → Get user data
2. **Login with credentials** → Get JWT token
3. **Use token for protected endpoints** → Access granted

### **Role-Based Testing**
1. **Student**: Can view hostels, create reviews, update profile
2. **Owner**: Can create hostels, manage rooms, update own hostels
3. **Admin**: Can access all endpoints, manage all users

### **CRUD Operations**
1. **Create**: Hostels, Rooms, Reviews, Users
2. **Read**: Get data with proper filtering
3. **Update**: Modify existing data
4. **Delete**: Remove data with proper authorization

### **Error Scenarios**
1. **Unauthorized access** → 401 Unauthorized
2. **Invalid credentials** → 401 Unauthorized
3. **Missing permissions** → 403 Forbidden
4. **Invalid data** → 422 Unprocessable Entity
5. **Not found** → 404 Not Found

## 📝 Sample Payloads

### **User Registration**
```json
{
  "name": "Test User",
  "email": "test@example.com",
  "password": "testpass123",
  "gender": "male",
  "phone": "+1234567890",
  "role": "student"
}
```

### **Hostel Creation (Owner)**
```json
{
  "name": "Test Hostel",
  "address": "123 Test Street, Test City",
  "description": "A beautiful test hostel",
  "video_url": "https://example.com/video.mp4"
}
```

### **Hostel Creation (Admin)**
```json
{
  "name": "Admin Created Hostel",
  "address": "456 Admin Street, Test City",
  "description": "Created by admin",
  "video_url": "https://example.com/admin-video.mp4",
  "owner_id": 2
}
```

### **Room Creation**
```json
{
  "capacity": 4,
  "beds_available": 3,
  "rent": 6000,
  "facilities": "WiFi, AC, Study Table, Wardrobe"
}
```

### **Review Creation**
```json
{
  "rating": 5,
  "comment": "Excellent hostel! Great facilities and friendly staff."
}
```

## 🔍 Debugging Tips

### **Common Issues**
1. **Server not running**: Start with `python run.py`
2. **Database connection**: Check MySQL is running
3. **Authentication**: Verify token format and expiration
4. **Permissions**: Check user role and endpoint requirements

### **Test Data**
- **Admin**: `admin@hostelfinder.com` / `admin123`
- **Owner**: `owner@hostelfinder.com` / `owner123`
- **Student**: `student@hostelfinder.com` / `student123`

### **Response Codes**
- **200**: Success
- **201**: Created
- **400**: Bad Request
- **401**: Unauthorized
- **403**: Forbidden
- **404**: Not Found
- **422**: Unprocessable Entity
- **500**: Internal Server Error

## 🎉 Success Indicators

### **All Tests Passing**
- ✅ Authentication working
- ✅ Authorization working
- ✅ CRUD operations working
- ✅ Error handling working
- ✅ Data integrity maintained

### **Performance**
- ✅ Fast response times
- ✅ Proper error messages
- ✅ Consistent API behavior
- ✅ Database operations successful

---

**Your Hostel Finder MVP is ready for comprehensive testing!** 🚀

Use these test scripts to validate all functionality and ensure your API is working perfectly.
