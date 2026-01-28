import unittest
from app import create_app, db
from app.models import Utilisateur, RoleUtilisateur

class TestRBACDashboards(unittest.TestCase):
    def setUp(self):
        self.app = create_app()
        self.app.config['TESTING'] = True
        self.app.config['WTF_CSRF_ENABLED'] = False
        self.client = self.app.test_client()
        self.app_context = self.app.app_context()
        self.app_context.push()

    def tearDown(self):
        self.app_context.pop()

    def login(self, email, password):
        return self.client.post('/login', data=dict(email=email, password=password), follow_redirects=True)

    def test_super_admin_dashboard(self):
        self.login('super@cfc.ma', 'admin123')
        rv = self.client.get('/admin/dashboard', follow_redirects=True)
        self.assertIn(b'Tour de Contr', rv.data)
        print("PASS: Super Admin redirected to Global Dashboard")

    def test_admin_etab_dashboard(self):
        self.login('admin.fst@usms.ma', 'fst123')
        rv = self.client.get('/admin/dashboard', follow_redirects=True)
        self.assertIn(b'Administration Locale', rv.data)
        self.assertIn(b'FST', rv.data) # Check specific establishment content
        print("PASS: Admin FST redirected to FST Dashboard")

    def test_coordinateur_dashboard(self):
        self.login('coord.info@fst.ma', 'coord123')
        rv = self.client.get('/admin/dashboard', follow_redirects=True)
        self.assertIn(b'Coordination', rv.data)
        self.assertIn(b'Gestion des Sessions', rv.data)
        print("PASS: Coordinator redirected to Session Manager")

if __name__ == '__main__':
    unittest.main()
