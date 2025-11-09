# Module 10: Build a Basic Flask Website

## Objectives Assessed:
- Develop and build a frontend application that interacts with a database for a small scale real-world
applications using third-party Python libraries discussed in the course.  
- Solve a simple programming problem based on various approaches to computer security and
information management.

---

## Directions:
Using Python and the Flask library, create a Flask website with the following pages

- Home  
- Add a new Employee  
- List Employees  
- List Pay Raises  
- Results

---

## The Home page

Should have

- Link - Add new Employee - (opens the add a new Employee page)  
- Link - List Employees - (opens the List Employees page)  
- Link - List Pay Raises - (opens the list Pay Raises page)

Here is an example of what this page should look like:

![Home page example](img/example.png)

---

## The Add a new Employee page

Should have

- a label and input text field for each possible attribute other than the id  
- Submit button -

When the Submit button is clicked:

- Validates the values entered by the user.

- If the values are valid then a record is added to the Employee table with the values entered by the
user and a record added message is sent to the result page to display to the user.

- Otherwise, an error message is created indicating all the input errors. This message is sent to the
result page to display to the user.)

### Input Validation Rules:

- the Name is not empty and does not only contain spaces  
- the Age is a whole number greater than 0 and less than 121 (Hint: Python - How to validate that a
variable stores a numeric value  (https://www.101computing.net/number-only/) )  
- the PhoneNumber is not empty and does not only contain spaces  
- The SecurityRoleLevel must be a numeric between 1 and 3. (Hint: Python - How to validate that a
variable stores a numeric value  (https://www.101computing.net/number-only/) )  
- the LoginPassword is not empty and does not only contain spaces

Here is an example of what this page should look like before any values are entered:

![Add Employee (empty state)](img/employee_new.png)

Here is an example of what this page should look like after values have been entered:

![Add Employee (values entered)](img/employee_new_filled.png)

Here are examples of what the result page could look after the user selects the submit button:

**Success record added:**

![Employee (success)](img/employee_sucess.png)

**Example of some of the possible results with input validation error messages:**

![Employee (validation error 1)](img/employee_error1.png)

![Employee (validation error 2)](img/employee_error2.png)

![Employee (validation error 3)](img/employee_error3.png)
---

## The List Employees page

Should have

- a table that displays the following information for every record in the Employee table:

  Name, Age, PhNum, SecurityLevel, and LoginPassword

- Link - Go back to home page - (opens the Home page)

Here is an example of what this page should look like:

![List Employees](img/list_employee.png)

---

## The List Pay Raises page

Should have

- a table that displays the following information for every record in the  EmpPayRaise table:

  PayRaiseId, EmpId, PayRaiseDate and RaiseAmt

- Link - Go back to home page - (opens the Home page)

Here is an example of what this page should look like:

![List Pay Raises ](img/list_pay_raises.png)

---

## The Results page

Should have

- display the value of the variable msg (Note this message could be a recorded added message or an
input validation error record not added message)  
- Link - Go back to home page - (opens the Home page)

Here are a couple of examples of what this page should look like:

**Success record added:**

![Results (success)](img/results_sucess.png)

**Example of some of the possible results with input validation error messages:**

![Results error 1](img/results_error1.png)

![Results error 2](img/results_error2.png)

![Results error 3](img/results_error3.png)
---

Please make sure you follow the instructions below.  
include the basic header in your program Basic header for assignments
(https://canvas.fsu.edu/courses/331303/pages/basic-header-for-assignments) . (-5 points if missing)

It must provide the functionality and items defined above. (40 points).  
Include comments in your code as required. (5 points)  
Compile and test your script. (5 points)

---
