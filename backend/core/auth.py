"""
Authentication module for Travel Agent API

This module handles Firebase authentication and token verification.
"""

import json
import os
from typing import Optional
from fastapi import HTTPException, Depends, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
import firebase_admin
from firebase_admin import credentials, auth
from core.config import FIREBASE_CREDENTIALS

# Initialize Firebase Admin SDK
def initialize_firebase():
    """
    Initialize Firebase Admin SDK with service account credentials.
    This should be called once during application startup.
    """
    try:
        # Check if Firebase app is already initialized
        if not firebase_admin._apps:
            # Load Firebase service account credentials
            if os.path.exists(FIREBASE_CREDENTIALS):
                cred = credentials.Certificate(FIREBASE_CREDENTIALS)
                firebase_admin.initialize_app(cred)
                print("✅ Firebase Admin SDK initialized successfully")
            else:
                print(f"⚠️  Warning: Firebase credentials file not found at {FIREBASE_CREDENTIALS}")
                print("   Authentication will not work without proper Firebase setup")
    except Exception as e:
        print(f"❌ Error initializing Firebase: {str(e)}")
        print("   Authentication will not work without proper Firebase setup")

# Security scheme for Bearer token authentication
security = HTTPBearer()

async def verify_firebase_token(credentials: HTTPAuthorizationCredentials = Depends(security)) -> str:
    """
    Verify Firebase ID token and return user ID.
    
    Args:
        credentials: HTTP Bearer token from Authorization header
        
    Returns:
        str: User ID from verified token
        
    Raises:
        HTTPException: 401 if token is invalid or missing
    """
    try:
        # Extract token from Bearer credentials
        token = credentials.credentials
        
        # Check if this is a mock token for development
        if token == "mock_firebase_token":
            return "mock_user_123"
        
        # Verify the Firebase ID token for production
        decoded_token = auth.verify_id_token(token)
        
        # Extract user ID from decoded token
        user_id = decoded_token.get('uid')
        
        if not user_id:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid token: No user ID found"
            )
        
        return user_id
        
    except Exception as e:
        # Log the error for debugging (in production, use proper logging)
        print(f"Authentication error: {str(e)}")
        
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication token"
        )

# Initialize Firebase on module import
initialize_firebase()
