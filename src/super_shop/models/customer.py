from datetime import datetime

class Customer:
    def __init__(self, first_name:str, last_name:str, email:str, created_at:datetime=None, customer_id:int=None): # customer_id is optional (auto-generated primary key in DB)
        self._customer_id = customer_id
        self._first_name = first_name
        self._last_name = last_name
        self._email = email
        self._created_at = created_at or datetime.now() # set it or DEFAULT NOW()

    # --------------- customer_id ---------------
    @property
    def customer_id(self):
        return self._customer_id

    # ---------------- first_name ---------------
    @property
    def first_name(self):
        return self._first_name

    @first_name.setter
    def first_name(self, value):
        # NOT NULL
        if not value or value.strip() == "":
            raise ValueError("Error: First name cannot be empty.")
        # VARCHAR(50)
        if len(value) > 50:
            raise ValueError("Error: First name cannot exceed 50 characters.")
        self._first_name = value

    # ---------------- last_name ----------------
    @property
    def last_name(self):
        return self._last_name

    @last_name.setter
    def last_name(self, value):
        # NOT NULL
        if not value or value.strip() == "":
            raise ValueError("Error: Last name cannot be empty.")
        # VARCHAR(50)
        if len(value) > 50:
            raise ValueError("Error: Last name cannot exceed 50 characters.")
        self._last_name = value
    
    # ------------------ email ------------------
    @property
    def email(self):
        return self._email
    
    @email.setter
    def email(self, value, existing_emails=None):
        # NOT NULL
        if not value or value.strip() == "":
            raise ValueError("Error: Last name cannot be empty.")
        # VARCHAR(50)
        if len(value) > 100:
            raise ValueError("Error: Email cannot exceed 100 characters.")
        # Basic email pattern (safe & simple)
        pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
        if not re.match(pattern, value):
            raise ValueError(f"Error: '{value}' do not have email format.")
        # UNIQUE check (if a list/set is provided)
        if existing_emails is not None and value in existing_emails:
            raise ValueError(f"Error: '{value}' already exists.")
        self._email = value
    
    # --------------- created_at ----------------
    @property
    def created_at(self):
        return self._created_at
    
    @created_at.setter
    def created_at(self, value):
        # NOT NULL
        if value is None:
            raise ValueError("created_at cannot be null.")
        # Must be datetime
        if not isinstance(value, datetime):
            raise ValueError("created_at must be a datetime object.")

    # -------------- Object repr ----------------
    def __str__(self):
        return f"Customer(customer_id={self._customer_id}, first_name={self._first_name}, last_name={self._last_name}, email={self._email}, created_at={self._created_at})"

