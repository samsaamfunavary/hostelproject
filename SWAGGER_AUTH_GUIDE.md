# 🔐 Swagger Authentication Guide

## 🚀 Quick Start

### 1. **Start the Application**
```bash
python run.py
```

### 2. **Access Swagger UI**
- Open your browser and go to: `http://localhost:8000/docs`
- You'll see the interactive API documentation

## 🔑 Authentication Setup

### **Step 1: Get Access Token**
1. **Find the Login endpoint** (`POST /api/v1/auth/login`)
2. **Click "Try it out"**
3. **Enter credentials**:
   - **Username**: `admin@hostelfinder.com` (or any demo email)
   - **Password**: `admin123` (or corresponding password)
4. **Click "Execute"**
5. **Copy the `access_token`** from the response

### **Step 2: Authorize in Swagger**
1. **Click the "Authorize" button** (🔒 lock icon) at the top right
2. **Enter the token** in the "Value" field:
   - **Important**: Don't include "Bearer " prefix
   - Just paste the token directly
3. **Click "Authorize"**
4. **Click "Close"**

### **Step 3: Test Protected Endpoints**
- Now you can test any protected endpoint
- The token will be automatically included in requests
- Try `/api/v1/users/me` to verify authentication

## 👥 Demo Accounts

| Role | Email | Password | Permissions |
|------|-------|----------|------------|
| **Admin** | `admin@hostelfinder.com` | `admin123` | Full system access |
| **Owner** | `owner@hostelfinder.com` | `owner123` | Create/manage hostels |
| **Student** | `student@hostelfinder.com` | `student123` | View hostels, reviews |

## 🎯 Testing Workflow

### **For Students:**
1. Login with student account
2. Test: `GET /api/v1/hostels/` - View hostels
3. Test: `GET /api/v1/users/me` - View profile
4. Test: `POST /api/v1/hostels/{id}/reviews` - Create review

### **For Owners:**
1. Login with owner account
2. Test: `POST /api/v1/hostels/` - Create hostel
3. Test: `POST /api/v1/hostels/{id}/rooms` - Add rooms
4. Test: `GET /api/v1/users/me` - View profile

### **For Admins:**
1. Login with admin account
2. Test: `GET /api/v1/users/` - View all users
3. Test: `POST /api/v1/hostels/` - Create hostel for any owner
4. Test: `PUT /api/v1/hostels/{id}` - Update any hostel

## 🔧 Troubleshooting

### **Token Not Working?**
1. **Check token format**: Should be a long string without "Bearer "
2. **Check expiration**: Tokens expire after 3000 minutes (50 hours)
3. **Re-login**: Get a fresh token from login endpoint

### **401 Unauthorized?**
1. **Verify token**: Make sure it's copied correctly
2. **Check authorization**: Click "Authorize" button and verify token is set
3. **Try re-login**: Get a new token

### **403 Forbidden?**
1. **Check user role**: Some endpoints require specific roles
2. **Use correct account**: Admin for admin endpoints, Owner for owner endpoints

## 📋 Available Endpoints

### **Public Endpoints** (No authentication required):
- `POST /api/v1/auth/register` - Register new user
- `POST /api/v1/auth/login` - Login and get token
- `GET /api/v1/hostels/` - View verified hostels
- `GET /api/v1/hostels/{id}` - View specific hostel
- `GET /api/v1/hostels/{id}/rooms` - View hostel rooms

### **Protected Endpoints** (Authentication required):
- `GET /api/v1/users/me` - Get current user profile
- `PUT /api/v1/users/me` - Update current user profile
- `POST /api/v1/hostels/` - Create hostel (Owner/Admin only)
- `PUT /api/v1/hostels/{id}` - Update hostel (Owner/Admin only)
- `DELETE /api/v1/hostels/{id}` - Delete hostel (Owner/Admin only)
- `GET /api/v1/users/` - List all users (Admin only)

## 🎉 Success Indicators

### **Authentication Working:**
- ✅ "Authorize" button shows "Authorized"
- ✅ Protected endpoints return data instead of 401
- ✅ User profile shows correct information
- ✅ Role-based endpoints work according to user role

### **Common Test Sequence:**
1. **Login** → Get token
2. **Authorize** → Set token in Swagger
3. **Test `/users/me`** → Should return user profile
4. **Test role-specific endpoints** → Should work based on user role

## 💡 Pro Tips

1. **Keep token handy**: Copy it to a text file for quick access
2. **Test different roles**: Use different demo accounts to test permissions
3. **Check responses**: Look at the response data to understand the API structure
4. **Use browser dev tools**: Check network tab to see actual requests being sent

## 🚨 Security Notes

- **Tokens expire**: After 3000 minutes, you'll need to re-login
- **Don't share tokens**: Each token is unique to your session
- **Use HTTPS in production**: This guide is for development only
- **Rotate tokens**: Logout and re-login periodically for security

---

**Happy Testing! 🎯** Your Hostel Finder MVP is ready for development and testing!
