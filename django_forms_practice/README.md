
---

# Django Forms Practice

This project focuses on understanding **Django Forms and ModelForms**, including how Django validates user input, renders form fields in templates, and saves data using the ORM.

The goal of this project is to gain hands-on experience with Django’s built-in form system before moving to Django REST Framework.

---

## Features

* Contact form built using `forms.Form`
* Feedback form built using `forms.ModelForm`
* Server-side validation with custom rules
* CSRF protection
* Error handling and user-friendly validation messages
* Data persistence using Django ORM
* Template-based rendering (no APIs)

---

## Tech Stack

* Python
* Django
* SQLite
* HTML / CSS (Django templates)

---

## Project Structure

```
django_forms_practice/
├── feedback/
│   ├── forms.py
│   ├── models.py
│   ├── views.py
│   └── urls.py
├── templates/
│   └── feedback/
│       ├── contact.html
│       └── feedback.html
├── static/
├── screenshots/
├── db.sqlite3
└── manage.py
```

---

## Forms Overview

### Contact Form (`forms.Form`)

Used to handle user input without saving data to the database.

Fields:

* Name
* Email
* Message

This form demonstrates:

* Manual form validation
* CSRF protection
* Rendering forms using Django templates

---

### Feedback Form (`forms.ModelForm`)

Connected directly to a database model.

Features:

* Automatically maps model fields to form fields
* Custom validation 
* Saves validated data using Django ORM

---

## Validation Example

The feedback form includes a custom validation rule.

Invalid submissions return clear error messages directly in the form.

---

## Screenshots

### Contact Form

![Contact Form](screenshots/01_contact_form_empty.png)

---

### Feedback Form

![Feedback Form](screenshots/02_feedback_form_empty.png)

---

### Validation Error

![Validation Error](screenshots/03_feedback_validation_error.png)

---

### Successful Submission

![Feedback Submitted](screenshots/04_feedback_submission_success.png)

---

### Database Entry (Django Shell)

![Shell Output](screenshots/05_shell_feedback_saved.png)

---

## What I Learned

* Difference between `forms.Form` and `forms.ModelForm`
* How Django handles form validation internally
* How widgets control HTML rendering
* How custom validation works using `clean_<fieldname>`
* How Django prevents invalid data from reaching the database

---

## Final Note

This project intentionally avoids APIs and JavaScript-heavy logic to focus purely on Django’s core form-handling mechanisms.

---

### End

---