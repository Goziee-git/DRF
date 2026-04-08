# Testing Documentation

This document outlines the changes made to the authentication system and tests, along with how to validate that everything works correctly.

## Changes Made

### 1. Fixed Decorator Typo in `views.py`

**File**: [views.py](views.py#L24)

**Issue**: The `@api_view` decorator had a typo: `['GET', 'PSOT']` instead of `['GET', 'POST']`

**Change**:
```python
# Before
@api_view(['GET', 'PSOT'])
def snippet_list(request, format=None):

# After
@api_view(['GET', 'POST'])
def snippet_list(request, format=None):
```

**Impact**: This typo prevented POST requests to the snippet list endpoint, causing 405 Method Not Allowed errors.

---

### 2. Fixed HTTP Status Code Typo in `views.py`

**File**: [views.py](views.py#L57)

**Issue**: Incorrect status constant: `HTTP_404_Not_FOUND` should be `HTTP_404_NOT_FOUND`

**Change**:
```python
# Before
return Response(status=status.HTTP_404_Not_FOUND)

# After
return Response(status=status.HTTP_404_NOT_FOUND)
```

**Impact**: Code would fail at runtime when trying to access a non-existent snippet.

---

### 3. Fixed Serializer Field Definition in `modelSerializers.py`

**File**: [modelSerializers.py](modelSerializers.py#L6-L10)

**Issue**: The `owner` ReadOnlyField was defined inside the `Meta` class instead of at the class level

**Change**:
```python
# Before (INCORRECT - owner field was inside Meta)
class ModelSnippetSerializer(serializers.ModelSerializer):
   class Meta:
      model = Snippet
      owner = serializers.ReadOnlyField(source="owner.username")  # ❌ Wrong location
      fields = ["id", "title", "code", "linenos", "language", "style", "owner"]

# After (CORRECT - owner field at class level)
class ModelSnippetSerializer(serializers.ModelSerializer):
    owner = serializers.ReadOnlyField(source="owner.username")  # ✓ Correct location
    
    class Meta:
        model = Snippet
        fields = ["id", "title", "code", "linenos", "language", "style", "owner"]
```

**Impact**: PUT/PATCH requests were requiring the `owner` field in request data, causing 400 Bad Request errors. The fix marks `owner` as read-only so it's not required in request data.

---

### 4. Updated Tests in `tests.py`

**File**: [tests.py](tests.py)

**Issues Fixed**:
- Changed endpoints from `/restApp/` to `/snippets/` (using mixin-based views)
- Updated test methods to use proper API endpoints
- Added all required fields in test data (title, code, language, linenos, style)

**Test Cases**:
```python
class SnippetAuthenticationTests(TestCase):
    
    def setUp(self):
        """Create test client and test user"""
        self.client = APIClient()
        self.user = User.objects.create_user(username='testuser', password='testpass123')
    
    def test_unauthenticated_read_access(self):
        """Unauthenticated users can read user list"""
        # Tests GET on /users/ endpoint
        
    def test_read_snippets_list(self):
        """All users can read snippet list"""
        # Tests GET on /snippets/ endpoint
        
    def test_authenticated_snippet_owner_retrieval(self):
        """Authenticated users can retrieve snippets they own"""
        # Tests GET on /snippets/{pk}/ endpoint
        
    def test_authenticated_update_own_snippet(self):
        """Authenticated users can update their own snippets"""
        # Tests PUT on /snippets/{pk}/ endpoint with full data
        
    def test_authenticated_delete_own_snippet(self):
        """Authenticated users can delete their own snippets"""
        # Tests DELETE on /snippets/{pk}/ endpoint
```

---

## How to Run Tests

### Prerequisites

1. **Virtual Environment Activated**:
```bash
# On Windows PowerShell
.\.venv\Scripts\Activate.ps1

# On Linux/Mac
source .venv/bin/activate
```

2. **Dependencies Installed**:
```bash
pip install django djangorestframework
```

3. **Database Migrated** (if needed):
```bash
python manage.py migrate
```

### Running Tests

#### Run All Tests
```bash
python manage.py test restApp.tests
```

#### Run Specific Test Class
```bash
python manage.py test restApp.tests.SnippetAuthenticationTests
```

#### Run Specific Test Method
```bash
python manage.py test restApp.tests.SnippetAuthenticationTests.test_authenticated_update_own_snippet
```

#### Run Tests with Verbose Output
```bash
python manage.py test restApp.tests -v 2
```

#### Run Tests with Coverage Report (requires coverage package)
```bash
pip install coverage
coverage run --source='restApp' manage.py test restApp.tests
coverage report
coverage html  # Generates HTML report in htmlcov/index.html
```

---

## Expected Test Results

When all tests pass, you should see output like:

```
Found 5 test(s).
Creating test database for alias 'default' ('file:memorydb_default?mode=memory&cache=shared')...
Operations to perform:
  Synchronize unmigrated apps: messages, rest_framework, staticfiles
  Apply all migrations: admin, auth, contenttypes, restApp, sessions
...
System check identified no issues (0 silenced).

test_authenticated_delete_own_snippet ... ok
test_authenticated_snippet_owner_retrieval ... ok
test_authenticated_update_own_snippet ... ok
test_read_snippets_list ... ok
test_unauthenticated_read_access ... ok

Ran 5 tests in 12.388s

OK
Destroying test database for alias 'default'...
```

---

## Validation Steps

### 1. Verify Tests Pass
```bash
python manage.py test restApp.tests -v 2
# Check for "OK" at the end
```

### 2. Test API Endpoints Manually (via Browser)

**1. GET Snippets List** (read-only)
- Navigate to: `http://127.0.0.1:8000/snippets/`
- Expected: 200 OK, returns list of all snippets in JSON

**2. GET User List** (read-only)
- Navigate to: `http://127.0.0.1:8000/users/`
- Expected: 200 OK, returns list of all users

**3. POST New Snippet** (authenticated only)
- Navigate to: `http://127.0.0.1:8000/snippets/`
- Login (top-right corner of browsable API)
- Scroll down and fill form:
  - title: "Test Snippet"
  - code: "print('hello')"
  - language: "python"
  - linenos: unchecked
  - style: "friendly"
- Click POST
- Expected: 201 Created, snippet is saved

**4. PUT Update Snippet** (owner only)
- Navigate to: `http://127.0.0.1:8000/snippets/{id}/`
- Login if not already
- Change title or code
- Click PUT
- Expected: 200 OK, snippet is updated

**5. DELETE Snippet** (owner only)
- Navigate to: `http://127.0.0.1:8000/snippets/{id}/`
- Login if not already
- Scroll down and click DELETE button
- Expected: 204 No Content, snippet is deleted

### 3. Test Using HTTPie (Command Line)

**Setup test user** (if needed):
```bash
python manage.py shell
>>> from django.contrib.auth.models import User
>>> User.objects.create_user(username='testuser', password='testpass123')
>>> exit()
```

**Test read access** (no auth required):
```bash
http GET http://127.0.0.1:8000/snippets/
# Expected: 200 OK
```

**Test write access** (auth required):
```bash
# This will fail with 403 Forbidden (unauthenticated)
http POST http://127.0.0.1:8000/snippets/ title="Test" code="print('test')" language="python"

# This will fail with 403 Forbidden (unauthenticated)
# Expected: 403 FORBIDDEN - IsAuthenticatedOrReadOnly prevents unauthenticated writes
```

### 4. Test Using Python Script

Create a file `test_api.py`:

```python
from rest_framework.test import APIClient
from rest_framework import status
from django.contrib.auth.models import User
from restApp.models import Snippet

# Create test user
user = User.objects.create_user(username='apitest', password='test123')

# Create client
client = APIClient()

# Test 1: Unauthenticated read access
print("Test 1: Unauthenticated read access")
response = client.get('/snippets/')
print(f"Status: {response.status_code} (expected 200)")
assert response.status_code == status.HTTP_200_OK

# Test 2: Authenticated snippet creation
print("\nTest 2: Authenticated snippet creation")
client.force_authenticate(user=user)
data = {
    'title': 'Test Snippet',
    'code': 'print("hello")',
    'language': 'python',
    'linenos': False,
    'style': 'friendly'
}
response = client.post('/snippets/', data)
print(f"Status: {response.status_code} (expected 201)")
snippet_id = response.data['id']

# Test 3: Update snippet
print("\nTest 3: Update snippet")
update_data = {
    'title': 'Updated Snippet',
    'code': 'print("updated")',
    'language': 'python',
    'linenos': True,
    'style': 'monokai'
}
response = client.put(f'/snippets/{snippet_id}/', update_data)
print(f"Status: {response.status_code} (expected 200)")
assert response.status_code == status.HTTP_200_OK

# Test 4: Delete snippet
print("\nTest 4: Delete snippet")
response = client.delete(f'/snippets/{snippet_id}/')
print(f"Status: {response.status_code} (expected 204)")
assert response.status_code == status.HTTP_204_NO_CONTENT

print("\n✓ All API tests passed!")
```

Run it:
```bash
python manage.py shell < test_api.py
```

---

## Summary of What Was Fixed

| Issue | File | Type | Resolution |
|-------|------|------|-----------|
| Typo in HTTP method | `views.py` | Decorator | `'PSOT'` → `'POST'` |
| Typo in status constant | `views.py` | Status Code | `HTTP_404_Not_FOUND` → `HTTP_404_NOT_FOUND` |
| Serializer field placement | `modelSerializers.py` | Architecture | Moved `owner` field outside `Meta` class |
| Test endpoint paths | `tests.py` | Tests | Updated to use `/snippets/` endpoints |
| Missing required fields in tests | `tests.py` | Tests | Added all required Snippet fields |

---

## Authentication & Permissions

The API uses `IsAuthenticatedOrReadOnly` permission which means:

✅ **Allowed for all users (authenticated & unauthenticated)**:
- GET /snippets/ - List all snippets
- GET /snippets/{id}/ - Retrieve snippet details
- GET /users/ - List all users

❌ **Blocked for unauthenticated users** (403 Forbidden):
- POST /snippets/ - Create new snippet
- PUT /snippets/{id}/ - Update snippet
- PATCH /snippets/{id}/ - Partially update snippet
- DELETE /snippets/{id}/ - Delete snippet

✅ **Allowed for authenticated users** (if they own the resource):
- POST /snippets/ - Create snippet (owner is auto-set to current user)
- PUT /snippets/{id}/ - Update own snippet
- DELETE /snippets/{id}/ - Delete own snippet

---

## Troubleshooting

### Issue: "Empty module name" error
**Solution**: Use `python manage.py test restApp.tests` instead of `python manage.py test restApp.tests.tests`

### Issue: 405 Method Not Allowed on POST
**Solution**: Ensure the `'POST'` decorator is correct (not `'PSOT'`). Check [views.py](views.py#L24)

### Issue: 400 Bad Request on PUT/PATCH
**Solution**: Ensure you're including all required serializer fields. Check [modelSerializers.py](modelSerializers.py) that `owner` is marked as read-only.

### Issue: "AttributeError: 'str' object has no attribute 'exists'"
**Solution**: This was likely from the earlier indentation issues. All should be fixed now with proper formatting.
