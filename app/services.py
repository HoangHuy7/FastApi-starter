# app/services.py
# Utility module to access globally initialized services

from initial import get_service as _get_service

def get_service(key):
    """Get a service instance by key"""
    return _get_service(key)