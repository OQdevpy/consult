import requests
import logging
from typing import Dict, Any, Optional, Union
import base64
from pathlib import Path
from contextlib import contextmanager
from dataclasses import dataclass
from apps.common.models import SiteSettings

logger = logging.getLogger(__name__)



@dataclass
class DidoxResponse:
    """Standardized response wrapper"""
    success: bool
    data: Optional[Dict[str, Any]] = None
    error: Optional[str] = None
    status_code: Optional[int] = None

class DidoxAPIError(Exception):
    """Custom exception for DIDOX API errors"""
    def __init__(self, message: str, status_code: Optional[int] = None):
        self.message = message
        self.status_code = status_code
        super().__init__(self.message)

class DidoxClient:
    """Optimized DIDOX API Client with proper error handling and session management"""
    
    def __init__(self, timeout: int = 30):
        self.timeout = timeout
        self._settings = None
        self._session = None
    
    @property
    def settings(self) -> Dict[str, str]:
        """Lazy loading of settings with caching"""
        if self._settings is None:
            settings_obj = SiteSettings.load()
            self._settings = {
                "base_url": settings_obj.didox_url,
                "partner_token": settings_obj.didox_partner_token
            }
        return self._settings
    
    @contextmanager
    def get_session(self):
        """Context manager for session lifecycle"""
        session = requests.Session()
        try:
            yield session
        finally:
            session.close()
    
    def _make_request(
        self, 
        method: str, 
        endpoint: str, 
        session: requests.Session,
        headers: Optional[Dict] = None,
        json_data: Optional[Dict] = None,
        **kwargs
    ) -> DidoxResponse:
        """Centralized request handler with proper error handling"""
        # Build the full URL using the base_url from SiteSettings
        settings_obj = SiteSettings.load()
        url = f"{settings_obj.didox_url}{endpoint}"
        print(url)
        default_headers = {"Content-Type": "application/json"}
        if headers:
            default_headers.update(headers)
        
        try:
            response = session.request(
                method=method,
                url=url,
                headers=default_headers,
                json=json_data,
                timeout=self.timeout,
                **kwargs
            )
            response.raise_for_status()
            
            return DidoxResponse(
                success=True,
                data=response.json(),
                status_code=response.status_code
            )
            
        except requests.exceptions.Timeout:
            error_msg = f"Request timeout after {self.timeout}s"
            logger.error(error_msg)
            return DidoxResponse(success=False, error=error_msg)
            
        except requests.exceptions.ConnectionError:
            error_msg = "Connection error to DIDOX API"
            logger.error(error_msg)
            return DidoxResponse(success=False, error=error_msg)
            
        except requests.exceptions.HTTPError as e:
            error_msg = f"HTTP error: {e.response.status_code} - {e.response.text}"
            logger.error(error_msg)
            return DidoxResponse(
                success=False, 
                error=error_msg,
                status_code=e.response.status_code
            )
            
        except requests.exceptions.RequestException as e:
            error_msg = f"Request failed: {str(e)}"
            logger.error(error_msg)
            return DidoxResponse(success=False, error=error_msg)
        
        except Exception as e:
            error_msg = f"Unexpected error: {str(e)}"
            logger.error(error_msg)
            return DidoxResponse(success=False, error=error_msg)
    
    def encode_file_to_base64(self, file_path: Union[str, Path]) -> Optional[str]:
        """Encode file to base64 with better error handling"""
        file_path = Path(file_path)
        
        if not file_path.exists():
            logger.error(f"File not found: {file_path}")
            return None
            
        if not file_path.is_file():
            logger.error(f"Path is not a file: {file_path}")
            return None
        
        try:
            with file_path.open("rb") as f:
                encoded = base64.b64encode(f.read()).decode("utf-8")
                logger.info(f"Successfully encoded file: {file_path}")
                return encoded
                
        except PermissionError:
            logger.error(f"Permission denied reading file: {file_path}")
            return None
        except MemoryError:
            logger.error(f"File too large to encode: {file_path}")
            return None
        except Exception as e:
            logger.error(f"Failed to encode file {file_path}: {str(e)}")
            return None
    
    def login_via_stir_pass(
        self, 
        username: str, 
        password: str, 
        session: requests.Session
    ) -> DidoxResponse:
        """Login via STIR pass with improved error handling"""
        if not username or not password:
            return DidoxResponse(success=False, error="Username and password are required")
        
        headers = {
            "Partner-Authorization": self.settings["partner_token"]
        }
        payload = {
            "username": username.strip(),
            "password": password.strip()
        }
        #print endpoint 
        response = self._make_request(
            method="POST",
            endpoint=f"/v1/auth/{username.strip()}/password/ru",
            session=session,
            headers=headers,
            json_data=payload
        )
        
        if response.success:
            logger.info(f"Successfully logged in user: {username}")
        else:
            logger.error(f"Login failed for user: {username}")
            
        return response
    
    def login_via_company(self, session:requests.Session, token:str) -> DidoxResponse:
        """Login via company with improved error handling"""
        if not token:
            return DidoxResponse(success=False, error="Token is required")

        headers = {
            "Partner-Authorization": self.settings["partner_token"],
            "user-key": token
        }

        response = self._make_request(
            method="POST",
            endpoint="/v1/auth/company/200523356/login/ru",
            session=session,
            headers=headers
        )

        if response.success:
            logger.info(f"Successfully logged in company with token: {token}")
        else:
            logger.error(f"Login failed for company with token: {token}")

        return response

    def get_buyer_data(self, tin: str, session: requests.Session) -> DidoxResponse:
        """Get buyer data by TIN with validation"""
        if not tin or not tin.strip():
            return DidoxResponse(success=False, error="TIN is required")
        
        tin = tin.strip()
        
        response = self._make_request(
            method="GET",
            endpoint=f"/v1/utils/info/{tin}",
            session=session
        )
        
        if response.success:
            logger.info(f"Successfully retrieved buyer data for TIN: {tin}")
        else:
            logger.error(f"Failed to get buyer data for TIN: {tin}")
            
        return response
    
    def create_document(
        self, 
        user_key: str, 
        document_data: Dict, 
        file_base64: str, 
        session: requests.Session
    ) -> DidoxResponse:
        """Create document with improved payload structure"""
        if not user_key:
            return DidoxResponse(success=False, error="User key is required")
        
        if not file_base64:
            return DidoxResponse(success=False, error="File content is required")
        
        headers = {
            "Partner-Authorization": self.settings["partner_token"],
            "user-key": user_key
        }
        
        payload = {
            "data": document_data,
            "document": file_base64
        }
        
        response = self._make_request(
            method="POST",
            endpoint="/v1/documents/000/create",
            session=session,
            headers=headers,
            json_data=payload
        )
        
        if response.success:
            logger.info("Document created successfully")
        else:
            logger.error("Failed to create document")
            
        return response
    
    
    def create_document_full_process_with_payload(
        self, 
        buyer_tin: str, 
        file_path: Union[str, Path],
        document_payload: Dict[str, Any]
    ) -> DidoxResponse:
        """Complete document creation process with custom payload"""
        
        # Input validation
        if not buyer_tin or not buyer_tin.strip():
            return DidoxResponse(success=False, error="Buyer TIN is required")
        
        if not file_path:
            return DidoxResponse(success=False, error="File path is required")
        
        if not document_payload:
            return DidoxResponse(success=False, error="Document payload is required")
        
        # Encode file first (fail fast if file issues)
        file_base64 = self.encode_file_to_base64(file_path)
        if not file_base64:
            return DidoxResponse(success=False, error="Failed to encode file")
        
        with self.get_session() as session:
            # # Step 1: Get buyer data
            # buyer_response = self.get_buyer_data(buyer_tin.strip(), session)
            # if not buyer_response.success:
            #     return buyer_response
            
            # buyer_data = buyer_response.data
            # if not buyer_data or not buyer_data.get("username") or not buyer_data.get("password"):
            #     return DidoxResponse(success=False, error="Invalid buyer data: missing username or password")
            
            # Step 2: Login
            

            login_response = self.login_via_stir_pass(
                "50708045210022",
                "QoOm07082004..",
                session
            )
            print(f"Login response: {login_response}")
            if not login_response.success:
                return login_response
            
            user_key = login_response.data.get("token") if login_response.data else None
            if not user_key:
                return DidoxResponse(success=False, error="User key not found in login response")

            login_response = self.login_via_company(
                session,
                user_key
            )
            if not login_response.success:
                return login_response

            # Step 3: Create document with custom payload
            document_response = self.create_document(
                user_key, 
                document_payload,  # Use custom payload instead of buyer_data
                file_base64, 
                session
            )
            
            return document_response

def create_didox_client(timeout: int = 30) -> DidoxClient:
    """Factory function to create DIDOX client"""
    return DidoxClient(timeout=timeout)

