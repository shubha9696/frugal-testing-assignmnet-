// Country-State-City Data
const locationData = {
    india: {
        states: {
            'maharashtra': ['Mumbai', 'Pune', 'Nagpur', 'Nashik', 'Thane'],
            'karnataka': ['Bangalore', 'Mysore', 'Mangalore', 'Hubli'],
            'delhi': ['New Delhi', 'Central Delhi', 'South Delhi', 'North Delhi'],
            'tamil nadu': ['Chennai', 'Coimbatore', 'Madurai', 'Tiruchirappalli'],
            'telangana': ['Hyderabad', 'Warangal', 'Nizamabad', 'Khammam']
        }
    },
    usa: {
        states: {
            'california': ['Los Angeles', 'San Francisco', 'San Diego', 'Sacramento'],
            'new york': ['New York City', 'Buffalo', 'Rochester', 'Albany'],
            'texas': ['Houston', 'Dallas', 'Austin', 'San Antonio'],
            'florida': ['Miami', 'Orlando', 'Tampa', 'Jacksonville']
        }
    },
    uk: {
        states: {
            'england': ['London', 'Manchester', 'Birmingham', 'Liverpool'],
            'scotland': ['Edinburgh', 'Glasgow', 'Aberdeen', 'Dundee'],
            'wales': ['Cardiff', 'Swansea', 'Newport', 'Wrexham']
        }
    },
    canada: {
        states: {
            'ontario': ['Toronto', 'Ottawa', 'Mississauga', 'Hamilton'],
            'quebec': ['Montreal', 'Quebec City', 'Laval', 'Gatineau'],
            'british columbia': ['Vancouver', 'Victoria', 'Surrey', 'Burnaby']
        }
    },
    australia: {
        states: {
            'new south wales': ['Sydney', 'Newcastle', 'Wollongong', 'Maitland'],
            'victoria': ['Melbourne', 'Geelong', 'Ballarat', 'Bendigo'],
            'queensland': ['Brisbane', 'Gold Coast', 'Townsville', 'Cairns']
        }
    }
};

// Disposable email domains
const disposableDomains = [
    'tempmail.com', 'throwaway.email', '10minutemail.com', 
    'guerrillamail.com', 'mailinator.com', 'trashmail.com'
];

// Country codes for phone validation
const countryCodes = {
    'india': '+91',
    'usa': '+1',
    'uk': '+44',
    'canada': '+1',
    'australia': '+61'
};

// Form elements
const form = document.getElementById('registrationForm');
const submitBtn = document.getElementById('submitBtn');
const errorSummary = document.getElementById('errorSummary');
const errorText = document.getElementById('errorText');
const successMessage = document.getElementById('successMessage');

// Input elements
const firstName = document.getElementById('firstName');
const lastName = document.getElementById('lastName');
const email = document.getElementById('email');
const phone = document.getElementById('phone');
const age = document.getElementById('age');
const genderInputs = document.querySelectorAll('input[name="gender"]');
const address = document.getElementById('address');
const country = document.getElementById('country');
const state = document.getElementById('state');
const city = document.getElementById('city');
const password = document.getElementById('password');
const confirmPassword = document.getElementById('confirmPassword');
const terms = document.getElementById('terms');

// Password strength elements
const strengthIndicator = document.getElementById('strengthIndicator');
const strengthText = document.getElementById('strengthText');

// Validation state
let validationState = {
    firstName: false,
    lastName: false,
    email: false,
    phone: false,
    gender: false,
    terms: false
};

// Event Listeners
firstName.addEventListener('input', () => validateField(firstName, 'firstName', validateName));
lastName.addEventListener('input', () => validateField(lastName, 'lastName', validateName));
email.addEventListener('input', () => validateField(email, 'email', validateEmail));
phone.addEventListener('input', () => validateField(phone, 'phone', validatePhone));
age.addEventListener('input', () => validateAge());
genderInputs.forEach(input => input.addEventListener('change', validateGender));
country.addEventListener('change', handleCountryChange);
state.addEventListener('change', handleStateChange);
password.addEventListener('input', validatePassword);
confirmPassword.addEventListener('input', validateConfirmPassword);
terms.addEventListener('change', validateTerms);

form.addEventListener('submit', handleSubmit);

// Validation Functions
function validateField(input, fieldName, validationFn) {
    const error = validationFn(input.value);
    const errorElement = document.getElementById(`${fieldName}Error`);
    
    if (error) {
        input.classList.add('error');
        input.classList.remove('valid');
        errorElement.textContent = error;
        errorElement.classList.add('show');
        validationState[fieldName] = false;
    } else {
        input.classList.remove('error');
        input.classList.add('valid');
        errorElement.classList.remove('show');
        validationState[fieldName] = true;
    }
    
    updateSubmitButton();
}

function validateName(value) {
    if (!value.trim()) {
        return 'This field is required';
    }
    if (value.trim().length < 2) {
        return 'Name must be at least 2 characters';
    }
    if (!/^[a-zA-Z\s]+$/.test(value)) {
        return 'Name can only contain letters';
    }
    return null;
}

function validateEmail(value) {
    if (!value.trim()) {
        return 'Email is required';
    }
    
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    if (!emailRegex.test(value)) {
        return 'Please enter a valid email address';
    }
    
    // Check for disposable domains
    const domain = value.split('@')[1];
    if (disposableDomains.includes(domain)) {
        return 'Disposable email addresses are not allowed';
    }
    
    return null;
}

function validatePhone(value) {
    if (!value.trim()) {
        return 'Phone number is required';
    }
    
    // Remove all non-digit characters for validation
    const digitsOnly = value.replace(/\D/g, '');
    
    // Check if country is selected
    const selectedCountry = country.value;
    if (selectedCountry && countryCodes[selectedCountry]) {
        const requiredCode = countryCodes[selectedCountry].replace('+', '');
        if (!digitsOnly.startsWith(requiredCode)) {
            return `Phone must start with ${countryCodes[selectedCountry]} for ${selectedCountry}`;
        }
    }
    
    // General phone validation (10-15 digits)
    if (digitsOnly.length < 10 || digitsOnly.length > 15) {
        return 'Phone number must be between 10-15 digits';
    }
    
    return null;
}

function validateAge() {
    const ageError = document.getElementById('ageError');
    const value = age.value;
    
    if (value && (value < 18 || value > 100)) {
        age.classList.add('error');
        ageError.textContent = 'Age must be between 18 and 100';
        ageError.classList.add('show');
    } else {
        age.classList.remove('error');
        ageError.classList.remove('show');
    }
}

function validateGender() {
    const genderError = document.getElementById('genderError');
    const isChecked = Array.from(genderInputs).some(input => input.checked);
    
    if (!isChecked) {
        genderError.textContent = 'Please select a gender';
        genderError.classList.add('show');
        validationState.gender = false;
    } else {
        genderError.classList.remove('show');
        validationState.gender = true;
    }
    
    updateSubmitButton();
}

function validatePassword() {
    const value = password.value;
    const passwordError = document.getElementById('passwordError');
    
    if (!value) {
        strengthIndicator.className = 'strength-fill';
        strengthText.textContent = 'Enter password';
        strengthText.className = 'strength-text';
        password.classList.remove('error', 'valid');
        passwordError.classList.remove('show');
        return;
    }
    
    // Calculate password strength
    let strength = 0;
    if (value.length >= 8) strength++;
    if (/[a-z]/.test(value) && /[A-Z]/.test(value)) strength++;
    if (/\d/.test(value)) strength++;
    if (/[^a-zA-Z0-9]/.test(value)) strength++;
    
    // Update strength indicator
    strengthIndicator.className = 'strength-fill';
    strengthText.className = 'strength-text';
    
    if (strength <= 1) {
        strengthIndicator.classList.add('weak');
        strengthText.classList.add('weak');
        strengthText.textContent = 'Weak';
        password.classList.add('error');
        password.classList.remove('valid');
        passwordError.textContent = 'Password is too weak. Use 8+ characters with uppercase, lowercase, numbers, and symbols.';
        passwordError.classList.add('show');
    } else if (strength <= 3) {
        strengthIndicator.classList.add('medium');
        strengthText.classList.add('medium');
        strengthText.textContent = 'Medium';
        password.classList.remove('error');
        password.classList.add('valid');
        passwordError.classList.remove('show');
    } else {
        strengthIndicator.classList.add('strong');
        strengthText.classList.add('strong');
        strengthText.textContent = 'Strong';
        password.classList.remove('error');
        password.classList.add('valid');
        passwordError.classList.remove('show');
    }
    
    // Revalidate confirm password if it has a value
    if (confirmPassword.value) {
        validateConfirmPassword();
    }
}

function validateConfirmPassword() {
    const confirmPasswordError = document.getElementById('confirmPasswordError');
    
    if (!confirmPassword.value) {
        confirmPassword.classList.remove('error', 'valid');
        confirmPasswordError.classList.remove('show');
        return;
    }
    
    if (password.value !== confirmPassword.value) {
        confirmPassword.classList.add('error');
        confirmPassword.classList.remove('valid');
        confirmPasswordError.textContent = 'Passwords do not match';
        confirmPasswordError.classList.add('show');
    } else {
        confirmPassword.classList.remove('error');
        confirmPassword.classList.add('valid');
        confirmPasswordError.classList.remove('show');
    }
}

function validateTerms() {
    const termsError = document.getElementById('termsError');
    
    if (!terms.checked) {
        termsError.textContent = 'You must agree to the terms and conditions';
        termsError.classList.add('show');
        validationState.terms = false;
    } else {
        termsError.classList.remove('show');
        validationState.terms = true;
    }
    
    updateSubmitButton();
}

// Location Handlers
function handleCountryChange() {
    const selectedCountry = country.value;
    
    // Reset state and city
    state.innerHTML = '<option value="">Select State</option>';
    city.innerHTML = '<option value="">Select City</option>';
    state.disabled = true;
    city.disabled = true;
    
    if (selectedCountry && locationData[selectedCountry]) {
        const states = Object.keys(locationData[selectedCountry].states);
        states.forEach(stateName => {
            const option = document.createElement('option');
            option.value = stateName;
            option.textContent = stateName.charAt(0).toUpperCase() + stateName.slice(1);
            state.appendChild(option);
        });
        state.disabled = false;
    }
    
    // Revalidate phone if it has a value
    if (phone.value) {
        validateField(phone, 'phone', validatePhone);
    }
}

function handleStateChange() {
    const selectedCountry = country.value;
    const selectedState = state.value;
    
    // Reset city
    city.innerHTML = '<option value="">Select City</option>';
    city.disabled = true;
    
    if (selectedCountry && selectedState && locationData[selectedCountry].states[selectedState]) {
        const cities = locationData[selectedCountry].states[selectedState];
        cities.forEach(cityName => {
            const option = document.createElement('option');
            option.value = cityName.toLowerCase();
            option.textContent = cityName;
            city.appendChild(option);
        });
        city.disabled = false;
    }
}

// Submit Button State
function updateSubmitButton() {
    const allValid = validationState.firstName && 
                     validationState.lastName && 
                     validationState.email && 
                     validationState.phone && 
                     validationState.gender && 
                     validationState.terms;
    
    submitBtn.disabled = !allValid;
}

// Form Submission
function handleSubmit(e) {
    e.preventDefault();
    
    // Final validation
    let hasErrors = false;
    const errors = [];
    
    // Validate all required fields
    if (!validationState.firstName) {
        errors.push('First Name');
        hasErrors = true;
    }
    if (!validationState.lastName) {
        errors.push('Last Name');
        hasErrors = true;
    }
    if (!validationState.email) {
        errors.push('Email');
        hasErrors = true;
    }
    if (!validationState.phone) {
        errors.push('Phone Number');
        hasErrors = true;
    }
    if (!validationState.gender) {
        errors.push('Gender');
        hasErrors = true;
    }
    if (!validationState.terms) {
        errors.push('Terms & Conditions');
        hasErrors = true;
    }
    
    // Check password match if passwords are provided
    if (password.value && confirmPassword.value && password.value !== confirmPassword.value) {
        errors.push('Password Confirmation');
        hasErrors = true;
    }
    
    if (hasErrors) {
        errorText.textContent = `Please fix the following: ${errors.join(', ')}`;
        errorSummary.classList.remove('hidden');
        successMessage.classList.add('hidden');
        
        // Scroll to top
        window.scrollTo({ top: 0, behavior: 'smooth' });
        return;
    }
    
    // Hide error summary
    errorSummary.classList.add('hidden');
    
    // Show success message
    successMessage.classList.remove('hidden');
    
    // Collect form data
    const formData = {
        firstName: firstName.value,
        lastName: lastName.value,
        email: email.value,
        phone: phone.value,
        age: age.value,
        gender: Array.from(genderInputs).find(input => input.checked)?.value,
        address: address.value,
        country: country.value,
        state: state.value,
        city: city.value,
        password: password.value
    };
    
    console.log('Form submitted successfully:', formData);
    
    // Reset form after 2 seconds
    setTimeout(() => {
        form.reset();
        
        // Reset validation state
        Object.keys(validationState).forEach(key => {
            validationState[key] = false;
        });
        
        // Reset all input classes
        document.querySelectorAll('input, select, textarea').forEach(input => {
            input.classList.remove('error', 'valid');
        });
        
        // Reset password strength
        strengthIndicator.className = 'strength-fill';
        strengthText.textContent = 'Enter password';
        strengthText.className = 'strength-text';
        
        // Disable dropdowns
        state.disabled = true;
        city.disabled = true;
        
        // Update submit button
        updateSubmitButton();
        
        // Hide success message
        successMessage.classList.add('hidden');
        
        // Scroll to top
        window.scrollTo({ top: 0, behavior: 'smooth' });
    }, 3000);
}

// Initialize
updateSubmitButton();
