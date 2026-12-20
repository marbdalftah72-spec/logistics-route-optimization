class LogisticsError(Exception): pass
class ValidationError(LogisticsError, ValueError): pass
class InfeasibleError(LogisticsError): pass
class CapacityError(InfeasibleError): pass
class NotFoundError(LogisticsError, KeyError): pass
