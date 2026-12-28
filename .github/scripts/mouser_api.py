#!/usr/bin/env python3
"""
Mouser API Integration for ShopVac Rat Trap BOM Validation
Alternative to Nexar API with higher quotas and comprehensive pricing data

Mouser Search API Endpoints:
- Part Search: https://api.mouser.com/api/v1/search/partnumber
- Part Details: https://api.mouser.com/api/v1/search/partnumber/details

API Key required from: https://www.mouser.com/api-hub/

Rate Limits: 1000 requests/hour, 10 requests/second
"""

import logging
import os
import time
from dataclasses import dataclass
from pathlib import Path

import requests

# Load environment variables from .env file if it exists (for local development)
try:
    from dotenv import load_dotenv

    env_path = Path(__file__).parent.parent.parent / ".env"
    if env_path.exists():
        load_dotenv(env_path)
        print(f"🔧 Loaded environment variables from {env_path}")
except ImportError:
    # python-dotenv not available, continue with system environment variables
    pass

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


# Mouser API Configuration
@dataclass
class PriceBreak:
    quantity: int
    price: float
    currency: str


@dataclass
class MouserPart:
    """Data class for Mouser part information"""

    mouser_part_number: str
    manufacturer: str
    manufacturer_part_number: str
    description: str
    availability: str
    price_breaks: list[PriceBreak]  # Updated to use PriceBreak
    data_sheet_url: str
    product_detail_url: str
    image_url: str
    category: str
    lead_time: str
    lifecycle_status: str
    rohs_status: str
    packaging: str
    min_order_qty: int
    order_multiple: int


class MouserAPIError(Exception):
    """Base exception for Mouser API errors"""

    pass


class MouserRateLimitError(MouserAPIError):
    """Raised when rate limit is exceeded"""

    pass


class MouserQuotaExceededError(MouserAPIError):
    """Raised when API quota is exceeded"""

    pass


class MouserPartNotFoundError(MouserAPIError):
    """Raised when part is not found"""

    pass


def retry_with_backoff(max_retries: int = 3, base_delay: float = 1.0):
    """Decorator for exponential backoff retry logic with jitter"""

    def decorator(func):
        def wrapper(*args, **kwargs):
            import random

            for attempt in range(max_retries + 1):
                try:
                    return func(*args, **kwargs)
                except MouserRateLimitError:
                    if attempt < max_retries:
                        # Exponential backoff with jitter
                        delay = base_delay * (2**attempt) + random.uniform(0, 1)
                        logger.warning(
                            f"Rate limited, retrying in {delay:.1f}s (attempt {attempt + 1}/{max_retries + 1})"
                        )
                        time.sleep(delay)
                    else:
                        raise
                except (MouserAPIError, requests.exceptions.RequestException) as e:
                    if attempt < max_retries:
                        delay = base_delay * (2**attempt)
                        logger.warning(f"API error: {e}, retrying in {delay:.1f}s")
                        time.sleep(delay)
                    else:
                        raise
            raise  # Re-raise the last exception if all retries fail

        return wrapper

    return decorator


class MouserAPIClient:
    """Mouser API client with rate limiting and error handling"""

    MOUSER_API_BASE = "https://api.mouser.com/api/v1.0"
    MOUSER_SEARCH_ENDPOINT = f"{MOUSER_API_BASE}/search/partnumber"

    REQUESTS_PER_HOUR = 1000
    REQUESTS_PER_SECOND = 10

    def __init__(self, api_key: str = None):
        """Initialize Mouser API client"""
        self.api_key = api_key or os.getenv("MOUSER_API_KEY")
        if not self.api_key:
            raise MouserAPIError(
                "Mouser API key required. Set MOUSER_API_KEY environment variable."
            )

        self.session = requests.Session()
        self.session.headers.update(
            {
                "Content-Type": "application/json",
                "Accept": "application/json",
            }
        )

        # Rate limiting tracking
        self.request_times = []
        self.hourly_request_count = 0
        self.hourly_reset_time = time.time() + 3600

        logger.info("🔧 Mouser API client initialized")

    def _check_rate_limits(self):
        """Check and enforce rate limits"""
        current_time = time.time()

        # Reset hourly counter if needed
        if current_time > self.hourly_reset_time:
            self.hourly_request_count = 0
            self.hourly_reset_time = current_time + 3600

        # Check hourly limit
        if self.hourly_request_count >= self.REQUESTS_PER_HOUR:
            raise MouserRateLimitError(f"Hourly request limit ({self.REQUESTS_PER_HOUR}) exceeded")

        # Check per-second limit
        self.request_times = [t for t in self.request_times if current_time - t < 1.0]
        if len(self.request_times) >= self.REQUESTS_PER_SECOND:
            sleep_time = 1.0 - (current_time - self.request_times[0])
            if sleep_time > 0:
                logger.info(f"🐌 Rate limiting: sleeping {sleep_time:.1f}s")
                time.sleep(sleep_time)

        # Record this request
        self.request_times.append(current_time)
        self.hourly_request_count += 1

    @retry_with_backoff(max_retries=3, base_delay=1.0)
    def _make_request(self, endpoint: str, data: dict) -> dict:
        """Make API request with error handling"""
        self._check_rate_limits()

        # Add API key as query parameter for Mouser API
        url_with_key = f"{endpoint}?apiKey={self.api_key}"

        try:
            response = self.session.post(url_with_key, json=data, timeout=30)

            # Handle specific HTTP status codes
            if response.status_code == 429:
                raise MouserRateLimitError("Rate limit exceeded (HTTP 429)")
            elif response.status_code == 401:
                raise MouserAPIError("Authentication failed - check API key")
            elif response.status_code == 403:
                raise MouserQuotaExceededError("API quota exceeded")
            elif response.status_code >= 500:
                raise MouserAPIError(f"Server error: HTTP {response.status_code}")

            response.raise_for_status()
            data = response.json()

            # Check for API-level errors
            if "Errors" in data and data["Errors"]:
                error_msg = "; ".join([err.get("Message", "") for err in data["Errors"]])
                if "quota" in error_msg.lower() or "limit" in error_msg.lower():
                    raise MouserQuotaExceededError(f"API quota error: {error_msg}")
                else:
                    raise MouserAPIError(f"API error: {error_msg}")

            return data

        except requests.exceptions.Timeout as err:
            raise MouserAPIError("Request timeout") from err
        except requests.exceptions.ConnectionError as err:
            raise MouserAPIError("Connection error") from err
        except requests.exceptions.HTTPError:
            # requests puts the full URL, API key included, in its message.
            raise MouserAPIError(f"HTTP {response.status_code}") from None

    def search_part_number(self, part_number: str, manufacturer: str = None) -> list[MouserPart]:
        """Search for exact part number match"""
        # Mouser API requires POST with JSON payload
        payload = {
            "SearchByPartRequest": {
                "mouserPartNumber": part_number,
                "partSearchOptions": "PartNumber",
            }
        }

        logger.info(f"🔍 Searching Mouser for part: {part_number}")

        try:
            data = self._make_request(self.MOUSER_SEARCH_ENDPOINT, payload)  # Updated usage

            # Check for results in Mouser API response format
            if "SearchResults" not in data or not data["SearchResults"].get("Parts"):
                logger.warning(f"⚠️ No results found for {part_number}")
                return []

            parts = []
            for part_data in data["SearchResults"]["Parts"]:
                # Filter by manufacturer if specified
                if (
                    manufacturer
                    and manufacturer.lower() not in (part_data.get("Manufacturer") or "").lower()
                ):
                    continue

                part = self._parse_part_data(part_data)
                parts.append(part)

            logger.info(f"✅ Found {len(parts)} results for {part_number}")
            return parts

        except MouserAPIError as e:
            logger.error(f"❌ API error searching for {part_number}: {e}")
            return []

    def _parse_part_data(self, part_data: dict) -> MouserPart:
        """Parse Mouser API response into MouserPart object"""
        price_breaks = self._parse_price_breaks(part_data.get("PriceBreaks", []))

        return MouserPart(
            mouser_part_number=part_data.get("MouserPartNumber", ""),
            manufacturer=part_data.get("Manufacturer", ""),
            manufacturer_part_number=part_data.get("ManufacturerPartNumber", ""),
            description=part_data.get("Description", ""),
            availability=part_data.get("Availability", ""),
            price_breaks=price_breaks,
            data_sheet_url=part_data.get("DataSheetUrl", ""),
            product_detail_url=part_data.get("ProductDetailUrl", ""),
            image_url=part_data.get("ImagePath", ""),
            category=part_data.get("Category", ""),
            lead_time=part_data.get("LeadTime", ""),
            lifecycle_status=part_data.get("LifecycleStatus", ""),
            rohs_status=part_data.get("RohsStatus", ""),
            packaging=part_data.get("UnitOfMeasure", ""),
            min_order_qty=int(part_data.get("MinOrderQty", 1)),
            order_multiple=int(part_data.get("Mult", 1)),
        )

    def get_best_price(self, part: MouserPart, quantity: int = 1) -> dict | None:
        """Get best price for specified quantity"""
        if not part.price_breaks:
            return None

        # Find the best applicable price break
        applicable_breaks = [
            pb
            for pb in part.price_breaks
            if pb.quantity <= quantity  # Access quantity directly
        ]
        if not applicable_breaks:
            # Use minimum quantity if requested quantity is too low
            min_break = min(part.price_breaks, key=lambda x: x.quantity)  # Access quantity directly
            return {
                "quantity": min_break.quantity,
                "unit_price": min_break.price,
                "total_price": min_break.price * min_break.quantity,
                "currency": min_break.currency,
                "note": f"Minimum order quantity: {min_break.quantity}",
            }

        best_break = max(applicable_breaks, key=lambda x: x.quantity)  # Access quantity directly
        return {
            "quantity": quantity,
            "unit_price": best_break.price,
            "total_price": best_break.price * quantity,
            "currency": best_break.currency,
            "price_break_qty": best_break.quantity,
        }

    def _parse_price_breaks(self, raw_price_breaks: list[dict]) -> list[PriceBreak]:
        """Parse raw price break data into a list of PriceBreak objects."""
        parsed_price_breaks = []
        for price_break in raw_price_breaks:
            parsed_price_breaks.append(
                PriceBreak(
                    quantity=int(price_break.get("Quantity", 0)),
                    price=float(price_break.get("Price", "0").replace("$", "").replace(",", "")),
                    currency=price_break.get("Currency", "USD"),
                )
            )
        return parsed_price_breaks


class MouserBOMValidator:
    """BOM validation using Mouser API"""

    def __init__(self, api_key: str = None):
        """Initialize BOM validator"""
        self.client = MouserAPIClient(api_key)

    def validate_single_component(self, mpn: str, manufacturer: str, quantity: int) -> dict:
        """Validates a single component against the Mouser API."""
        component_result = {
            "mpn": mpn,
            "manufacturer": manufacturer,
            "quantity": quantity,
            "found": False,
            "mouser_part": None,
            "description": None,
            "availability": None,
            "pricing": None,
            "datasheet": None,
            "product_url": None,
            "lead_time": None,
            "lifecycle": None,
            "rohs": None,
            "error": None,
        }

        try:
            parts = self.client.search_part_number(mpn, manufacturer)

            if parts:
                best_part = parts[0]
                pricing = self.client.get_best_price(best_part, quantity)

                component_result.update(
                    {
                        "found": True,
                        "mouser_part": best_part.mouser_part_number,
                        "description": best_part.description,
                        "availability": best_part.availability,
                        "pricing": pricing,
                        "datasheet": best_part.data_sheet_url,
                        "product_url": best_part.product_detail_url,
                        "lead_time": best_part.lead_time,
                        "lifecycle": best_part.lifecycle_status,
                        "rohs": best_part.rohs_status,
                    }
                )
            else:
                component_result["error"] = "Part not found."

        except MouserAPIError as e:
            component_result["error"] = str(e)
        except Exception as e:
            component_result["error"] = f"Unexpected error: {e}"

        return component_result
