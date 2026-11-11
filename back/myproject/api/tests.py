from django.test import TestCase
from django.contrib.auth.models import User
from rest_framework.test import APIClient
from rest_framework import status
from api.models import Note


class UserAuthTests(TestCase):
    def setUp(self):
        self.client = APIClient()

    def test_register_user_success(self):
        payload = {"username": "developer_youcef", "password": "SecurePassword2026!"}
        response = self.client.post("/api/user/register", data=payload, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertTrue(User.objects.filter(username="developer_youcef").exists())
        user = User.objects.get(username="developer_youcef")
        self.assertTrue(user.check_password("SecurePassword2026!"))

    def test_register_duplicate_username_fails(self):
        User.objects.create_user(username="existing_user", password="password123")
        payload = {"username": "existing_user", "password": "another_password"}
        response = self.client.post("/api/user/register", data=payload, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_jwt_token_acquisition_and_refresh(self):
        User.objects.create_user(username="auth_tester", password="AuthPassword123!")
        
        # Token obtain
        login_resp = self.client.post(
            "/api/token",
            data={"username": "auth_tester", "password": "AuthPassword123!"},
            format="json"
        )
        self.assertEqual(login_resp.status_code, status.HTTP_200_OK)
        tokens = login_resp.json()
        self.assertIn("access", tokens)
        self.assertIn("refresh", tokens)

        # Token refresh
        refresh_resp = self.client.post(
            "/api/token/refresh",
            data={"refresh": tokens["refresh"]},
            format="json"
        )
        self.assertEqual(refresh_resp.status_code, status.HTTP_200_OK)
        self.assertIn("access", refresh_resp.json())


class NoteIsolationAndOwnershipTests(TestCase):
    def setUp(self):
        self.client_a = APIClient()
        self.user_a = User.objects.create_user(username="user_alpha", password="AlphaPassword123!")
        resp_a = self.client_a.post("/api/token", data={"username": "user_alpha", "password": "AlphaPassword123!"}, format="json")
        self.token_a = resp_a.json()["access"]
        self.client_a.credentials(HTTP_AUTHORIZATION=f"Bearer {self.token_a}")

        self.client_b = APIClient()
        self.user_b = User.objects.create_user(username="user_beta", password="BetaPassword123!")
        resp_b = self.client_b.post("/api/token", data={"username": "user_beta", "password": "BetaPassword123!"}, format="json")
        self.token_b = resp_b.json()["access"]
        self.client_b.credentials(HTTP_AUTHORIZATION=f"Bearer {self.token_b}")

        # Seed initial notes
        self.note_a1 = Note.objects.create(author=self.user_a, title="Alpha Note 1", content="Private content for Alpha")
        self.note_b1 = Note.objects.create(author=self.user_b, title="Beta Note 1", content="Confidential content for Beta")

    def test_unauthenticated_requests_rejected(self):
        unauth_client = APIClient()
        response = unauth_client.get("/api/notes/")
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_create_note_authenticated(self):
        payload = {"title": "Sprint Planning", "content": "Review architecture and API contracts."}
        response = self.client_a.post("/api/notes/", data=payload, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        created = Note.objects.filter(title="Sprint Planning").first()
        self.assertIsNotNone(created)
        self.assertEqual(created.author, self.user_a)

    def test_notes_list_tenant_isolation(self):
        # User Alpha queries notes
        resp_a = self.client_a.get("/api/notes/")
        self.assertEqual(resp_a.status_code, status.HTTP_200_OK)
        titles_a = [n["title"] for n in resp_a.json()]
        self.assertIn("Alpha Note 1", titles_a)
        self.assertNotIn("Beta Note 1", titles_a)

        # User Beta queries notes
        resp_b = self.client_b.get("/api/notes/")
        self.assertEqual(resp_b.status_code, status.HTTP_200_OK)
        titles_b = [n["title"] for n in resp_b.json()]
        self.assertIn("Beta Note 1", titles_b)
        self.assertNotIn("Alpha Note 1", titles_b)

    def test_delete_note_ownership_protected(self):
        # User Alpha attempts to delete User Beta's note -> should return 404 (not found in Alpha's queryset)
        delete_resp = self.client_a.delete(f"/api/notes/delete/{self.note_b1.id}/")
        self.assertEqual(delete_resp.status_code, status.HTTP_404_NOT_FOUND)
        self.assertTrue(Note.objects.filter(id=self.note_b1.id).exists())

    def test_delete_note_by_author_success(self):
        delete_resp = self.client_a.delete(f"/api/notes/delete/{self.note_a1.id}/")
        self.assertEqual(delete_resp.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(Note.objects.filter(id=self.note_a1.id).exists())
