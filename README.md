# Contact Book

A simple Python contact book that stores phone numbers and names in a dictionary.

## File

- `pb.py` - Contains the contact book data and helper functions.

## Data

### `phonebook`

A dictionary used to store contacts.

- Key: phone number as an integer
- Value: contact name as a string

Example:

```python
phonebook = {
    9876543210: "Alex"
}
```

## Functions

### `checkNum(num)`

Checks whether a phone number has exactly 10 digits.

Returns:

- `True` if the number has 10 digits
- `False` otherwise

Example:

```python
checkNum(9876543210)
```

### `addContact(num, name)`

Adds a new contact to the phonebook.

Validation:

- The phone number must be 10 digits.
- The name cannot be empty.
- The phone number must not already exist in the phonebook.

Example:

```python
addContact(9876543210, "Alex")
```

### `searchBynum(num)`

Searches for a contact by phone number.

Validation:

- The phone number must be 10 digits.

Example:

```python
searchBynum(9876543210)
```

### `updateContact(num, name)`

Updates the name for a phone number.

Validation:

- The phone number must be 10 digits.
- The name cannot be empty.

Example:

```python
updateContact(9876543210, "Alex Smith")
```

### `deleteContact(num)`

Deletes a contact from the phonebook by phone number.

Example:

```python
deleteContact(9876543210)
```

### `viewAllContact()`

Displays all contacts stored in the phonebook.

Example:

```python
viewAllContact()
```

## Run

```bash
python pb.py
```
