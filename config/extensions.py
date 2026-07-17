"""
Configuration file defining target directories and their associated file extensions.
"""

EXTENSION_MAPS = {
    'Images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.svg', '.webp', '.tiff', '.ico'],
    'Videos': ['.mp4', '.mkv', '.avi', '.mov', '.wmv', '.flv', '.webm', '.m4v'],
    'Documents': ['.docx', '.doc', '.txt', '.rtf', '.odt', '.xlsx', '.xls', '.csv', '.pptx', '.ppt'],
    'PDFs': ['.pdf'],
    'Archives': ['.zip', '.rar', '.7z', '.tar', '.gz', '.bz2'],
    'Music': ['.mp3', '.wav', '.flac', '.aac', '.ogg', '.m4a', '.wma'],
    'Python Files': ['.py', '.pyw', '.ipynb']
}

# Directory name for unmapped extensions
DEFAULT_OTHER_DIR = 'Others'