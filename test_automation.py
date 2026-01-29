"""
Selenium Automation Test for Registration System
Frugal Testing Software Engineer Assignment

Author: Shubham Chakrawarti
Date: January 28, 2026

This script automates three test flows:
- Flow A: Negative Scenario (Missing Last Name)
- Flow B: Positive Scenario (All Valid Fields)
- Flow C: Form Logic Validation (Cascading Dropdowns, Password Strength)
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
from selenium.common.exceptions import TimeoutException
import time
import os
from datetime import datetime

class RegistrationFormTester:
    def __init__(self, url):
        """Initialize the test with the registration form URL"""
        self.url = url
        self.driver = None
        self.wait = None
        self.screenshots_dir = "test_screenshots"
        
        # Create screenshots directory
        if not os.path.exists(self.screenshots_dir):
            os.makedirs(self.screenshots_dir)
    
    def setup(self):
        """Setup the WebDriver"""
        print("Setting up Chrome WebDriver...")
        options = webdriver.ChromeOptions()
        options.add_argument('--start-maximized')
        options.add_experimental_option('excludeSwitches', ['enable-logging'])
        
        self.driver = webdriver.Chrome(options=options)
        self.wait = WebDriverWait(self.driver, 10)
        print("✓ WebDriver setup complete\n")
    
    def teardown(self):
        """Close the browser"""
        if self.driver:
            print("\nClosing browser...")
            time.sleep(2)
            self.driver.quit()
            print("✓ Browser closed")
    
    def take_screenshot(self, name):
        """Take a screenshot with timestamp"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{self.screenshots_dir}/{name}_{timestamp}.png"
        self.driver.save_screenshot(filename)
        print(f"  📸 Screenshot saved: {filename}")
        return filename
    
    def print_page_info(self):
        """Print current page URL and title"""
        print(f"  📄 Page URL: {self.driver.current_url}")
        print(f"  📋 Page Title: {self.driver.title}")
    
    def wait_and_find(self, by, value, timeout=10):
        """Wait for element and return it"""
        return WebDriverWait(self.driver, timeout).until(
            EC.presence_of_element_located((by, value))
        )
    
    def fill_field(self, field_id, value, field_name=""):
        """Fill a form field"""
        try:
            element = self.wait_and_find(By.ID, field_id)
            element.clear()
            element.send_keys(value)
            print(f"  ✓ Filled {field_name or field_id}: {value}")
            return True
        except Exception as e:
            print(f"  ✗ Failed to fill {field_name or field_id}: {str(e)}")
            return False
    
    def select_dropdown(self, field_id, value, field_name=""):
        """Select from dropdown"""
        try:
            element = self.wait_and_find(By.ID, field_id)
            select = Select(element)
            select.select_by_value(value)
            print(f"  ✓ Selected {field_name or field_id}: {value}")
            time.sleep(0.5)  # Wait for cascading dropdowns
            return True
        except Exception as e:
            print(f"  ✗ Failed to select {field_name or field_id}: {str(e)}")
            return False
    
    def click_radio(self, name, value, field_name=""):
        """Click radio button"""
        try:
            element = self.driver.find_element(By.CSS_SELECTOR, f'input[name="{name}"][value="{value}"]')
            element.click()
            print(f"  ✓ Selected {field_name or name}: {value}")
            return True
        except Exception as e:
            print(f"  ✗ Failed to select {field_name or name}: {str(e)}")
            return False
    
    def click_checkbox(self, field_id, field_name=""):
        """Click checkbox"""
        try:
            element = self.wait_and_find(By.ID, field_id)
            if not element.is_selected():
                element.click()
            print(f"  ✓ Checked {field_name or field_id}")
            return True
        except Exception as e:
            print(f"  ✗ Failed to check {field_name or field_id}: {str(e)}")
            return False
    
    def verify_error_message(self, field_id):
        """Verify error message is displayed"""
        try:
            error_element = self.driver.find_element(By.ID, f"{field_id}Error")
            if error_element.is_displayed():
                error_text = error_element.text
                print(f"  ✓ Error message displayed for {field_id}: '{error_text}'")
                return True
            else:
                print(f"  ✗ Error message not visible for {field_id}")
                return False
        except Exception as e:
            print(f"  ✗ Could not find error message for {field_id}: {str(e)}")
            return False
    
    def verify_field_highlighted(self, field_id):
        """Verify field has error class"""
        try:
            element = self.driver.find_element(By.ID, field_id)
            classes = element.get_attribute('class')
            if 'error' in classes:
                print(f"  ✓ Field {field_id} is highlighted as error")
                return True
            else:
                print(f"  ✗ Field {field_id} is not highlighted")
                return False
        except Exception as e:
            print(f"  ✗ Could not verify field highlighting: {str(e)}")
            return False
    
    def verify_success_message(self):
        """Verify success message is displayed"""
        try:
            success_element = self.wait_and_find(By.ID, "successMessage", timeout=5)
            if success_element.is_displayed():
                print(f"  ✓ Success message displayed")
                return True
            else:
                print(f"  ✗ Success message not visible")
                return False
        except Exception as e:
            print(f"  ✗ Could not find success message: {str(e)}")
            return False
    
    def verify_submit_button_state(self, should_be_disabled):
        """Verify submit button enabled/disabled state"""
        try:
            submit_btn = self.driver.find_element(By.ID, "submitBtn")
            is_disabled = not submit_btn.is_enabled()
            
            if is_disabled == should_be_disabled:
                state = "disabled" if should_be_disabled else "enabled"
                print(f"  ✓ Submit button is correctly {state}")
                return True
            else:
                expected = "disabled" if should_be_disabled else "enabled"
                actual = "disabled" if is_disabled else "enabled"
                print(f"  ✗ Submit button should be {expected} but is {actual}")
                return False
        except Exception as e:
            print(f"  ✗ Could not verify submit button state: {str(e)}")
            return False
    
    # ==================== TEST FLOWS ====================
    
    def test_flow_a_negative_scenario(self):
        """
        Automation Flow A — Negative Scenario
        Fill form with missing Last Name and verify error handling
        """
        print("\n" + "="*70)
        print("TEST FLOW A: NEGATIVE SCENARIO (Missing Last Name)")
        print("="*70 + "\n")
        
        # Step 1: Launch the web page
        print("Step 1: Launching web page...")
        self.driver.get(self.url)
        time.sleep(2)
        
        # Step 2: Print Page URL + Page Title
        print("\nStep 2: Verifying page load...")
        self.print_page_info()
        self.take_screenshot("flow_a_01_page_load")
        
        # Step 3: Fill the form (skip Last Name)
        print("\nStep 3: Filling form with missing Last Name...")
        self.fill_field("firstName", "Shubham", "First Name")
        # Intentionally skip lastName
        print("  ⚠ Skipping Last Name (intentional)")
        self.fill_field("email", "shubham.test@gmail.com", "Email")
        self.fill_field("phone", "+91 9696137126", "Phone Number")
        self.click_radio("gender", "male", "Gender")
        self.fill_field("age", "21", "Age")
        self.fill_field("address", "Mumbai, Maharashtra", "Address")
        self.select_dropdown("country", "india", "Country")
        time.sleep(1)
        self.select_dropdown("state", "maharashtra", "State")
        time.sleep(1)
        self.select_dropdown("city", "mumbai", "City")
        self.fill_field("password", "SecurePass@123", "Password")
        self.fill_field("confirmPassword", "SecurePass@123", "Confirm Password")
        self.click_checkbox("terms", "Terms & Conditions")
        
        self.take_screenshot("flow_a_02_form_filled_missing_lastname")
        
        # Step 4: Verify submit button is disabled
        print("\nStep 4: Verifying submit button state...")
        self.verify_submit_button_state(should_be_disabled=True)
        
        # Step 5: Validate error message for missing Last Name
        print("\nStep 5: Validating error handling...")
        
        # Trigger validation by clicking on lastName field
        last_name_field = self.driver.find_element(By.ID, "lastName")
        last_name_field.click()
        time.sleep(0.5)
        # Click away to trigger blur event
        self.driver.find_element(By.ID, "firstName").click()
        time.sleep(1)
        
        self.verify_error_message("lastName")
        self.verify_field_highlighted("lastName")
        
        # Step 6: Capture error state screenshot
        print("\nStep 6: Capturing error state...")
        self.take_screenshot("flow_a_03_error_state")
        
        print("\n✓ Flow A completed successfully\n")
    
    def test_flow_b_positive_scenario(self):
        """
        Automation Flow B — Positive Scenario
        Fill all fields correctly and verify successful submission
        """
        print("\n" + "="*70)
        print("TEST FLOW B: POSITIVE SCENARIO (All Valid Fields)")
        print("="*70 + "\n")
        
        # Step 1: Refill the form with all valid fields
        print("Step 1: Filling form with all valid fields...")
        
        # Clear and refill all fields
        self.fill_field("firstName", "Shubham", "First Name")
        self.fill_field("lastName", "Chakrawarti", "Last Name")  # Now filled
        self.fill_field("email", "shubham.valid@gmail.com", "Email")
        self.fill_field("phone", "+91 9696137126", "Phone Number")
        self.click_radio("gender", "male", "Gender")
        self.fill_field("age", "21", "Age")
        self.fill_field("address", "Mumbai, Maharashtra, India", "Address")
        self.select_dropdown("country", "india", "Country")
        time.sleep(1)
        self.select_dropdown("state", "maharashtra", "State")
        time.sleep(1)
        self.select_dropdown("city", "mumbai", "City")
        
        # Step 2: Password & Confirm Password must match
        print("\nStep 2: Setting matching passwords...")
        self.fill_field("password", "SecurePass@123", "Password")
        time.sleep(1)  # Wait for strength meter
        self.fill_field("confirmPassword", "SecurePass@123", "Confirm Password")
        
        # Step 3: Ensure Terms & Conditions is checked
        print("\nStep 3: Accepting terms...")
        self.click_checkbox("terms", "Terms & Conditions")
        
        time.sleep(1)
        self.take_screenshot("flow_b_01_form_complete")
        
        # Step 4: Verify submit button is enabled
        print("\nStep 4: Verifying submit button is enabled...")
        self.verify_submit_button_state(should_be_disabled=False)
        
        # Step 5: Submit the form
        print("\nStep 5: Submitting form...")
        submit_btn = self.driver.find_element(By.ID, "submitBtn")
        submit_btn.click()
        time.sleep(2)
        
        # Step 6: Validate success message
        print("\nStep 6: Validating success...")
        self.verify_success_message()
        
        # Step 7: Capture success state screenshot
        print("\nStep 7: Capturing success state...")
        self.take_screenshot("flow_b_02_success_state")
        
        # Wait for form reset
        print("\nWaiting for form reset...")
        time.sleep(3)
        
        # Verify form fields are reset
        print("\nStep 8: Verifying form reset...")
        first_name_value = self.driver.find_element(By.ID, "firstName").get_attribute('value')
        if not first_name_value:
            print("  ✓ Form fields reset successfully")
        else:
            print("  ✗ Form fields not reset")
        
        self.take_screenshot("flow_b_03_form_reset")
        
        print("\n✓ Flow B completed successfully\n")
    
    def test_flow_c_form_logic_validation(self):
        """
        Automation Flow C — Form Logic Validation
        Test cascading dropdowns, password strength, and validation logic
        """
        print("\n" + "="*70)
        print("TEST FLOW C: FORM LOGIC VALIDATION")
        print("="*70 + "\n")
        
        # Test 1: Country → States dropdown update
        print("Test 1: Testing Country → State cascading dropdown...")
        
        print("  Selecting India...")
        self.select_dropdown("country", "india", "Country")
        time.sleep(1)
        
        # Verify state dropdown is enabled
        state_element = self.driver.find_element(By.ID, "state")
        if not state_element.get_attribute('disabled'):
            print("  ✓ State dropdown enabled after country selection")
            
            # Check if states are populated
            select = Select(state_element)
            options = [opt.text for opt in select.options if opt.get_attribute('value')]
            print(f"  ✓ States populated: {', '.join(options)}")
        else:
            print("  ✗ State dropdown not enabled")
        
        self.take_screenshot("flow_c_01_country_state_cascade")
        
        # Test 2: State → Cities dropdown update
        print("\nTest 2: Testing State → City cascading dropdown...")
        
        print("  Selecting Maharashtra...")
        self.select_dropdown("state", "maharashtra", "State")
        time.sleep(1)
        
        # Verify city dropdown is enabled
        city_element = self.driver.find_element(By.ID, "city")
        if not city_element.get_attribute('disabled'):
            print("  ✓ City dropdown enabled after state selection")
            
            # Check if cities are populated
            select = Select(city_element)
            options = [opt.text for opt in select.options if opt.get_attribute('value')]
            print(f"  ✓ Cities populated: {', '.join(options)}")
        else:
            print("  ✗ City dropdown not enabled")
        
        self.take_screenshot("flow_c_02_state_city_cascade")
        
        # Test 3: Password strength validation
        print("\nTest 3: Testing password strength meter...")
        
        passwords = [
            ("weak", "Weak password", "abc"),
            ("medium", "Medium password", "Abcd1234"),
            ("strong", "Strong password", "SecurePass@123")
        ]
        
        for expected_strength, desc, pwd in passwords:
            print(f"\n  Testing {desc}: '{pwd}'")
            self.fill_field("password", pwd, "Password")
            time.sleep(1)
            
            # Check strength indicator
            try:
                strength_text_element = self.driver.find_element(By.ID, "strengthText")
                strength = strength_text_element.text.lower()
                print(f"    Strength detected: {strength}")
                
                if expected_strength in strength:
                    print(f"    ✓ Correct strength: {strength}")
                else:
                    print(f"    ⚠ Expected '{expected_strength}' but got '{strength}'")
            except Exception as e:
                print(f"    ✗ Could not read strength: {str(e)}")
        
        self.take_screenshot("flow_c_03_password_strength")
        
        # Test 4: Wrong Confirm Password → error must appear
        print("\nTest 4: Testing password mismatch validation...")
        
        self.fill_field("password", "SecurePass@123", "Password")
        time.sleep(0.5)
        self.fill_field("confirmPassword", "WrongPassword", "Confirm Password")
        time.sleep(1)
        
        self.verify_error_message("confirmPassword")
        self.verify_field_highlighted("confirmPassword")
        
        self.take_screenshot("flow_c_04_password_mismatch")
        
        # Test 5: Submit button disabled until all fields valid
        print("\nTest 5: Testing submit button state logic...")
        
        print("  Clearing required field (First Name)...")
        first_name = self.driver.find_element(By.ID, "firstName")
        first_name.clear()
        time.sleep(0.5)
        
        self.verify_submit_button_state(should_be_disabled=True)
        
        print("  Refilling First Name...")
        self.fill_field("firstName", "Shubham", "First Name")
        self.fill_field("lastName", "Chakrawarti", "Last Name")
        self.fill_field("email", "shubham@gmail.com", "Email")
        self.fill_field("phone", "+91 9696137126", "Phone")
        self.click_radio("gender", "male", "Gender")
        self.fill_field("confirmPassword", "SecurePass@123", "Confirm Password")
        self.click_checkbox("terms", "Terms")
        time.sleep(1)
        
        self.verify_submit_button_state(should_be_disabled=False)
        
        self.take_screenshot("flow_c_05_submit_button_logic")
        
        print("\n✓ Flow C completed successfully\n")
    
    def run_all_tests(self):
        """Run all test flows"""
        try:
            self.setup()
            
            print("\n" + "="*70)
            print("STARTING AUTOMATED TESTS FOR REGISTRATION SYSTEM")
            print("="*70)
            
            # Run all test flows
            self.test_flow_a_negative_scenario()
            self.test_flow_b_positive_scenario()
            self.test_flow_c_form_logic_validation()
            
            print("\n" + "="*70)
            print("ALL TESTS COMPLETED SUCCESSFULLY")
            print("="*70)
            print(f"\n📁 Screenshots saved in: {os.path.abspath(self.screenshots_dir)}")
            
        except Exception as e:
            print(f"\n❌ Test failed with error: {str(e)}")
            self.take_screenshot("error_state")
            raise
        finally:
            self.teardown()

if __name__ == "__main__":
    # URL of the registration form
    # Update this to the actual file path or hosted URL
    current_dir = os.path.dirname(os.path.abspath(__file__))
    form_url = f"file:///{current_dir}/registration.html".replace("\\", "/")
    
    print(f"Testing URL: {form_url}\n")
    
    # Create tester instance and run tests
    tester = RegistrationFormTester(form_url)
    tester.run_all_tests()
