"""
自定义异常
"""
class HEAnalyticsError(Exception): pass
class BackendNotAvailableError(HEAnalyticsError): pass
class EncryptionError(HEAnalyticsError): pass
class DecryptionError(HEAnalyticsError): pass
class OperationError(HEAnalyticsError): pass
