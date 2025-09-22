"""
Authentication routes for Travel Agent API

This module handles user authentication including:
- Email/password login
- Google OAuth login
- User registration
- Password reset
- User profile management
"""

from fastapi import APIRouter, HTTPException, Depends, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel, EmailStr
from typing import Optional, Dict, Any
import firebase_admin
from firebase_admin import auth, credentials
from core.auth import verify_firebase_token
import os
import json

# Create authentication router
auth_router = APIRouter(prefix="/auth", tags=["Authentication"])

# Security scheme
security = HTTPBearer()

# Pydantic models for request/response
class LoginRequest(BaseModel):
    email: EmailStr
    password: str

class GoogleLoginRequest(BaseModel):
    id_token: str

class SignupRequest(BaseModel):
    email: EmailStr
    password: str
    first_name: str
    last_name: str

class PasswordResetRequest(BaseModel):
    email: EmailStr

class PasswordResetConfirmRequest(BaseModel):
    oob_code: str
    new_password: str

class UserResponse(BaseModel):
    uid: str
    email: str
    display_name: Optional[str] = None
    photo_url: Optional[str] = None
    email_verified: bool = False

class AuthResponse(BaseModel):
    success: bool
    message: str
    user: Optional[UserResponse] = None
    token: Optional[str] = None

@auth_router.post("/login", response_model=AuthResponse)
async def login(request: LoginRequest):
    """
    Login with email and password using Firebase Auth
    """
    try:
        # Firebase doesn't have direct email/password login in Admin SDK
        # This would typically be handled on the frontend with Firebase SDK
        # For now, we'll return a message indicating frontend should handle this
        return AuthResponse(
            success=False,
            message="Email/password login should be handled on the frontend using Firebase SDK"
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Login failed: {str(e)}"
        )

@auth_router.post("/google-login", response_model=AuthResponse)
async def google_login(request: GoogleLoginRequest):
    """
    Login with Google OAuth using Firebase ID token
    """
    try:
        # Check if this is a mock token for development
        if request.id_token == "mock_google_id_token":
            # Return mock user data for development
            user_response = UserResponse(
                uid="mock_user_123",
                email="mock.user@example.com",
                display_name="Mock User",
                photo_url="https://via.placeholder.com/150",
                email_verified=True
            )
            
            return AuthResponse(
                success=True,
                message="Google login successful (mock mode)",
                user=user_response,
                token="mock_firebase_token"
            )
        
        # Verify the Firebase ID token for production
        decoded_token = auth.verify_id_token(request.id_token)
        uid = decoded_token.get('uid')
        
        if not uid:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid Google token"
            )
        
        # Get user information from Firebase
        user = auth.get_user(uid)
        
        # Create user response
        user_response = UserResponse(
            uid=user.uid,
            email=user.email,
            display_name=user.display_name,
            photo_url=user.photo_url,
            email_verified=user.email_verified
        )
        
        return AuthResponse(
            success=True,
            message="Google login successful",
            user=user_response,
            token=request.id_token
        )
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=f"Google login failed: {str(e)}"
        )

@auth_router.post("/signup", response_model=AuthResponse)
async def signup(request: SignupRequest):
    """
    Create a new user account with email and password
    """
    try:
        # Create user in Firebase Auth
        user = auth.create_user(
            email=request.email,
            password=request.password,
            display_name=f"{request.first_name} {request.last_name}"
        )
        
        # Create user response
        user_response = UserResponse(
            uid=user.uid,
            email=user.email,
            display_name=user.display_name,
            email_verified=user.email_verified
        )
        
        return AuthResponse(
            success=True,
            message="Account created successfully",
            user=user_response
        )
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Signup failed: {str(e)}"
        )

@auth_router.post("/forgot-password", response_model=AuthResponse)
async def forgot_password(request: PasswordResetRequest):
    """
    Send password reset email
    """
    try:
        # Generate password reset link
        link = auth.generate_password_reset_link(request.email)
        
        # In production, you would send this link via email
        # For now, we'll return the link (remove this in production)
        return AuthResponse(
            success=True,
            message=f"Password reset link generated. Link: {link}"
        )
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Password reset failed: {str(e)}"
        )

@auth_router.post("/reset-password", response_model=AuthResponse)
async def reset_password(request: PasswordResetConfirmRequest):
    """
    Reset password using the code from email
    """
    try:
        # Verify the password reset code and update password
        # This is typically handled on the frontend with Firebase SDK
        return AuthResponse(
            success=False,
            message="Password reset should be handled on the frontend using Firebase SDK"
        )
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Password reset failed: {str(e)}"
        )

@auth_router.get("/me", response_model=UserResponse)
async def get_current_user(user_id: str = Depends(verify_firebase_token)):
    """
    Get current user information
    """
    try:
        # Get user from Firebase
        user = auth.get_user(user_id)
        
        return UserResponse(
            uid=user.uid,
            email=user.email,
            display_name=user.display_name,
            photo_url=user.photo_url,
            email_verified=user.email_verified
        )
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User not found: {str(e)}"
        )

@auth_router.put("/me", response_model=UserResponse)
async def update_user_profile(
    display_name: Optional[str] = None,
    photo_url: Optional[str] = None,
    user_id: str = Depends(verify_firebase_token)
):
    """
    Update user profile information
    """
    try:
        # Update user in Firebase
        update_data = {}
        if display_name is not None:
            update_data['display_name'] = display_name
        if photo_url is not None:
            update_data['photo_url'] = photo_url
            
        if update_data:
            user = auth.update_user(user_id, **update_data)
        else:
            user = auth.get_user(user_id)
        
        return UserResponse(
            uid=user.uid,
            email=user.email,
            display_name=user.display_name,
            photo_url=user.photo_url,
            email_verified=user.email_verified
        )
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Profile update failed: {str(e)}"
        )

@auth_router.delete("/me")
async def delete_account(user_id: str = Depends(verify_firebase_token)):
    """
    Delete user account
    """
    try:
        # Delete user from Firebase
        auth.delete_user(user_id)
        
        return {"success": True, "message": "Account deleted successfully"}
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Account deletion failed: {str(e)}"
        )

@auth_router.post("/logout")
async def logout():
    """
    Logout user (client-side token invalidation)
    """
    return {"success": True, "message": "Logout successful"}

@auth_router.get("/verify-token")
async def verify_token(user_id: str = Depends(verify_firebase_token)):
    """
    Verify if the provided token is valid
    """
    return {"success": True, "user_id": user_id, "message": "Token is valid"}
