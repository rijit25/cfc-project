
import unittest
from app import create_app, db
from app.models import Utilisateur, Inscription, Formation, RoleUtilisateur, EtatInscription

class TestDashboard(unittest.TestCase):
    def setUp(self):
        self.app = create_app()
        self.app.config['TESTING'] = True
        self.app.config['WTF_CSRF_ENABLED'] = False
        self.client = self.app.test_client()
        self.app_context = self.app.app_context()
        self.app_context.push()
        
        # Verify DB content
        count = Utilisateur.query.filter_by(email='candidat@test.com').count()
        print(f"\nDEBUG: Found {count} candidate(s) in DB.")

    def tearDown(self):
        self.app_context.pop()

    def login(self, email, password):
        rv = self.client.post('/login', data=dict(
            email=email,
            password=password
        ), follow_redirects=True)
        
        # Check if we are logged in (Base template shows 'Déconnexion' when auth)
        if b"D\xc3\xa9connexion" not in rv.data and b"Deconnexion" not in rv.data:
             print(f"DEBUG: Login FAILED! User {email} not authenticated.")
             # Print flash messages if any
             if b"Email ou mot de passe incorrect" in rv.data:
                 print("REASON: Bad credentials.")
             else:
                 print(f"REASON: Unknown. Page snippet: {rv.data[:200]}")
        else:
             print(f"DEBUG: Login SUCCESS for {email}.")
             
        return rv

    def test_dashboard_access(self):
        print("\nTesting Dashboard Access...")
        
        # 1. Login as Candidate
        self.login('candidat@test.com', 'cand123')
        
        # 2. Access Dashboard
        response = self.client.get('/inscriptions/dashboard')
        content = response.data.decode('utf-8')
        
        if response.status_code == 200:
            print("PASS: Candidate can access dashboard.")
            if "Bonjour" in content and "Mes Candidatures" in content:
                print("PASS: Dashboard content rendered correctly.")
            else:
                print("FAIL: Dashboard content missing key elements.")
        else:
            print(f"FAIL: Candidate access denied (Status {response.status_code})")

    def test_admin_redirect(self):
        print("\nTesting Admin Redirect from Candidate Dashboard...")
        self.login('admin.fst@usms.ma', 'fst123')
        
        response = self.client.get('/inscriptions/dashboard', follow_redirects=True)
        # Should end up at admin dashboard or similar
        print(f"INFO: Admin redirected to: {response.request.path}")
        
        if "/inscriptions/admin" in response.request.path:
             print("PASS: Admin properly redirected to admin dashboard.")
        else:
             print(f"WARN: Admin redirected to unexpected path: {response.request.path}")

if __name__ == '__main__':
    unittest.main()
