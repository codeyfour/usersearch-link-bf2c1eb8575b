"""
OSINT Search Tool - Open Source Intelligence Gathering Platform

A comprehensive web-based OSINT search tool with multiple search engines 
for various data types including social media, person search, contact 
information, media search, technical investigations, and more.

Features:
- 15+ Search Categories with 400+ integrated tools
- Face Recognition & Analysis
- Geolocation & Image Location Analysis
- Social Media Intelligence
- Domain & IP Investigation
- Threat Hunting & Malware Analysis
- Custom Search Engine Management
- Master search functionality with populate all
- Staggered search execution to prevent popup blocking

Categories:
- Social Media (Facebook, Twitter, Instagram, LinkedIn)
- Person Search (Username, Name searches)
- Contact Information (Email, Phone, Address)
- Media Search (Images, Videos)
- Technical (Domain/IP, Hashes, Sandbox)
- Breaches & Leaks
- Documents
- Phishing/Suspicious Email Analysis
- Threat Hunting
- OSINT Frameworks
- Photos Analysis
- Faces Recognition
- Geolocation Analysis
- Paste Sites

For educational and defensive security purposes only.
"""

__version__ = "2.0.0"
__author__ = "OSINT Tool Developer"
__description__ = "Comprehensive OSINT Search Platform"

# Available search categories
SEARCH_CATEGORIES = [
    'social_media',
    'person_search', 
    'contact_info',
    'media_search',
    'technical',
    'leaks',
    'documents',
    'phishing',
    'threat_hunting',
    'hashes',
    'sandbox',
    'osint_frameworks',
    'photos',
    'faces',
    'geolocation',
    'pastes'
]

# Total integrated tools count
TOTAL_TOOLS = 450