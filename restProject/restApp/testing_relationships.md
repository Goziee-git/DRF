# Testing Django Model Relationships (ForeignKey Reverse Relationships)

This guide explains how to test the reverse relationships in your Django models, specifically the `owner` field in the `Snippet` model.

## Step-by-Step Testing

### 1. Start Django Shell
```bash
python manage.py shell
```

### 2. Import Required Models
```python
from restApp.models import Snippet
from django.contrib.auth.models import User
```

### 3. Create Test Data

Create a test user:
```python
user = User.objects.create_user(username='testuser', password='testpass')
```

Create snippets owned by that user:
```python
snippet1 = Snippet.objects.create(
    title='Test Snippet 1',
    code='print("Hello World")',
    language='python',
    style='friendly',
    owner=user
)

snippet2 = Snippet.objects.create(
    title='Test Snippet 2',
    code='def func(): pass',
    language='python',
    style='friendly',
    owner=user
)
```

### 4. Test Forward Relationship
Access the owner from a snippet:
```python
print(snippet1.owner.username)  # Output: testuser
print(snippet1.owner.id)        # Output: User's ID
```

### 5. Test Reverse Relationship
Access all snippets owned by a user (using `related_name="snippets"`):
```python
# Get all snippets for the user
user_snippets = user.snippets.all()
print(user_snippets)  # Output: <QuerySet [<Snippet: Test Snippet 1>, <Snippet: Test Snippet 2>]>

# Count snippets
print(user.snippets.count())  # Output: 2

# Iterate through snippets
for snippet in user.snippets.all():
    print(f"Title: {snippet.title}, Code: {snippet.code[:20]}...")
```

### 6. Test Without `related_name`
If you didn't have `related_name="snippets"`, you'd use:
```python
# Default reverse accessor
user_snippet_set = user.snippet_set.all()
print(user_snippet_set.count())  # Same result, but less intuitive name
```

### 7. Additional Tests

Test filtering:
```python
# Get snippets with specific criteria
python_snippets = user.snippets.filter(language='python')
print(python_snippets.count())
```

Test deletion cascade:
```python
# Delete user and check if snippets are deleted
user_id = user.id
user.delete()
print(Snippet.objects.filter(owner_id=user_id).count())  # Output: 0 (due to CASCADE)
```

## Understanding the Results

- **Forward Relationship**: `snippet.owner` → Gets the User who owns the Snippet
- **Reverse Relationship**: `user.snippets` → Gets all Snippets owned by the User
- **`related_name`**: Customizes the reverse accessor name from `snippet_set` to `snippets`
- **CASCADE Deletion**: When User is deleted, all related Snippets are automatically deleted

## Exiting the Shell
```python
exit()
```

