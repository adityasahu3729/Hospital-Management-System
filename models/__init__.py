"""
This package contains the model classes for the different entities in the application.
"""

from .base import db
from .appointments import Appointment
from .doctors import Doctor
from services.lab_tests_service import LabTestService

lab_tests_api_bp = Blueprint('lab_tests_api', __name__)
lab_tests_service = LabTestService()
from .patients import Patient
from .prescriptions import Prescription
