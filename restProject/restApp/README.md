when using the content-type method attached to the HTTPie request include the ```--ignore-stdin``` flag to avoid stdin/form data conflict
in our case here, use the root url http://127.0.0.1:8000/ 

## what is GenericAPIView
is a foundational Base class in DRF that provides common functionality and attributes for building API views. It is not a complete view on its own but serves as a building block for more specific views, especially when combined with mixins:
## attributes of GenericAPIView
- defines attr that generic views need, like
. queryset
. serializer_class
. lookup_field --> defines how lookup is used(defaults to pK)
. pagination_class, filer_backends

- provides methods that mixins rely on, such as
. get_queryset(): returns the queryset
. get_serializer() :instantiates the serializer class

in the code, the mixins use ```GenericAPIView``` methods to access the queryset and the serializer_class, allowing the get() method to call self.list(), which internally uses get_queryset() and get_serializer() to fetch and serialize data.

## Authentication Testing

The API uses `IsAuthenticatedOrReadOnly` permission which allows:
- **Authenticated users**: Full access (GET, POST, PUT, PATCH, DELETE)
- **Unauthenticated users**: Read-only access (GET)

### Testing with HTTPie

#### 1. Test unauthenticated read access (should work)
```bash
http GET http://127.0.0.1:8000/
```

#### 2. Test unauthenticated write access (should be denied - 403 Forbidden)
```bash
http POST http://127.0.0.1:8000/ title="Test"
```

#### 3. Create a user for authentication
```bash
http POST http://127.0.0.1:8000/admin/auth/user/ username=testuser password=testpass123
```

#### 4. Test authenticated access with token authentication
First get the token (if token auth is enabled):
```bash
http POST http://127.0.0.1:8000/api-token-auth/ username=testuser password=testpass123
```

Then use the token in requests:
```bash
http POST http://127.0.0.1:8000/ title="Test Snippet" Authorization:"Token YOUR_TOKEN_HERE"
```

#### 5. Test authenticated PUT request (update - should work if owner)
```bash
http PUT http://127.0.0.1:8000/1/ title="Updated Title" Authorization:"Token YOUR_TOKEN_HERE"
```

#### 6. Test authenticated DELETE request (should work if owner)
```bash
http DELETE http://127.0.0.1:8000/1/ Authorization:"Token YOUR_TOKEN_HERE"
```

### Testing with Python/Django Test Client

Create tests in `tests.py`:
```python
from django.test import TestCase
from django.contrib.auth.models import User
from rest_framework.test import APIClient
from rest_framework import status
from restApp.models import Snippet

class SnippetAuthenticationTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username='testuser', password='testpass123')
    
    def test_unauthenticated_read_access(self):
        """Unauthenticated users can read"""
        response = self.client.get('/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
    
    def test_unauthenticated_write_access_denied(self):
        """Unauthenticated users cannot write"""
        response = self.client.post('/', {'title': 'Test'})
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
    
    def test_authenticated_write_access(self):
        """Authenticated users can write"""
        self.client.force_authenticate(user=self.user)
        data = {'title': 'Test Snippet', 'code': 'print("hello")', 'language': 'python'}
        response = self.client.post('/', data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
    
    def test_authenticated_update_own_snippet(self):
        """Authenticated users can update their own snippets"""
        snippet = Snippet.objects.create(title='Original', code='code', language='python', owner=self.user)
        self.client.force_authenticate(user=self.user)
        data = {'title': 'Updated', 'code': 'code', 'language': 'python'}
        response = self.client.put(f'/{snippet.pk}/', data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
    
    def test_authenticated_delete_own_snippet(self):
        """Authenticated users can delete their own snippets"""
        snippet = Snippet.objects.create(title='Original', code='code', language='python', owner=self.user)
        self.client.force_authenticate(user=self.user)
        response = self.client.delete(f'/{snippet.pk}/')
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
```

Run tests with:
```bash
python manage.py test restApp.tests
```

## Creating Code Snippets via Browsable API

The browsable API provides a user-friendly interface to create, update, and delete code snippets directly from your browser.

### Using the Browser Browsable API UI

1. **Navigate to the root URL**
   - Open your browser and go to: `http://127.0.0.1:8000/`

2. **Login (if you want to create snippets)**
   - Click the "Log in" link in the top right corner
   - Enter your username and password
   - You'll be authenticated and can now create/edit/delete snippets

3. **Create a New Snippet**
   - Scroll down to the HTML form at the bottom of the page
   - You'll see input fields for:
     - **title**: Name of your snippet (optional)
     - **code**: The actual code content (required)
     - **language**: Programming language (dropdown, default: python)
     - **linenos**: Show line numbers checkbox (optional)
     - **style**: Syntax highlighting style (dropdown)
   - Fill in the form with your snippet details
   - Click the **POST** button to create the snippet

### Example Creation Form

**Input Fields:**
```
title: "Hello World Script"
code: print("Hello, World!")
language: "python"
linenos: checked
style: "friendly"
```

### JSON Format

When sending requests programmatically, use this JSON format:

#### Create a New Snippet (POST Request)
```json
{
  "title": "Hello World Script",
  "code": "print(\"Hello, World!\")\nprint(\"Testing API\")",
  "language": "python",
  "linenos": true,
  "style": "friendly"
}
```

#### Response (201 Created)
```json
{
  "id": 1,
  "title": "Hello World Script",
  "code": "print(\"Hello, World!\")\nprint(\"Testing API\")",
  "language": "python",
  "linenos": true,
  "style": "friendly",
  "owner": "testuser",
  "created": "2024-04-07T10:30:00Z",
  "highlighted": "<div class=\"highlight\">...</div>"
}
```

### Creating Snippets with cURL

```bash
# Create a new snippet (unauthenticated user will get 403 Forbidden)
curl -X POST http://127.0.0.1:8000/ \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Example Python Code",
    "code": "def hello():\n    print(\"Hello, World!\")",
    "language": "python",
    "linenos": true,
    "style": "monokai"
  }'

# Create with authentication (using token)
curl -X POST http://127.0.0.1:8000/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Token YOUR_TOKEN_HERE" \
  -d '{
    "title": "Authenticated Snippet",
    "code": "x = 42\nprint(x)",
    "language": "python"
  }'
```

### Creating Snippets with HTTPie

```bash
# Create a new snippet (as authenticated user)
http POST http://127.0.0.1:8000/ \
  title="My First Snippet" \
  code="def greet(name):\\n    return f'Hello, {name}!'" \
  language="python" \
  linenos:=true \
  style="friendly"

# Using JSON file
http POST http://127.0.0.1:8000/ < snippet.json

# With authentication
http POST http://127.0.0.1:8000/ \
  Authorization:"Token YOUR_TOKEN_HERE" \
  title="Authenticated" \
  code="print('test')" \
  language="python"
```

### Snippet Fields Reference

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `title` | String | No | Title of the snippet |
| `code` | String | Yes | The code content |
| `language` | String | No | Programming language (default: "python") |
| `linenos` | Boolean | No | Show line numbers (default: false) |
| `style` | String | No | Syntax highlighting style (default: "friendly") |
| `owner` | String | Auto | Current authenticated user (set automatically) |
| `created` | DateTime | Auto | Creation timestamp (read-only) |
| `highlighted` | String | Auto | HTML highlighted code (read-only) |

### Available Languages

Common options include: `python`, `javascript`, `java`, `cpp`, `csharp`, `ruby`, `go`, `rust`, `sql`, `html`, `css`, `bash`, `php`, and many more.

### Available Styles

Common highlighting styles: `friendly`, `monokai`, `solarized`, `vim`, `emacs`, `xcode`, `native`, `perldoc`


