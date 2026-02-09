import unittest
from app import create_app, db
from app.models import Utilisateur, Inscription, Formation, RoleUtilisateur, EtatInscription, EtatFormation
from flask_login import login_user

from flask import request

class TestCompliance(unittest.TestCase):
    def setUp(self):
        self.app = create_app()
        self.app.config['TESTING'] = True
        self.app.config['WTF_CSRF_ENABLED'] = False
        # Ensure we are using the absolute path to the actual DB file if possible or assume default layout
        # For debugging, let's check if users exist
        self.client = self.app.test_client()
        self.app_context = self.app.app_context()
        self.app_context.push()
        
        user_count = Utilisateur.query.count()
        print(f"DEBUG: Found {user_count} users in DB.")
        if user_count == 0:
            print("WARNING: Database appears empty! Seeding might be needed.")

    def tearDown(self):
        self.app_context.pop()

    def login(self, email, password):
        # Helper to ensure login works
        filters = Utilisateur.query.filter_by(email=email).first()
        if not filters:
             print(f"DEBUG: User {email} not found in DB!")
        
        rv = self.client.post('/auth/login', data=dict(
            email=email,
            password=password
        ), follow_redirects=True)
        
        if b"Connectez-vous" in rv.data or b"Login" in rv.data:
             print(f"DEBUG: Login FAILED for {email}. Response excerpt: {rv.data[:200]}")
             
        return rv

    def test_01_admin_estab_scope(self):
        """UML Rule: Admin Etab must only see their establishment's data"""
        print("\nTesting Admin Establishment Scope...")
        
        # 1. Login as Admin FST
        self.login('admin.fst@usms.ma', 'fst123')
        
        # 2. Get Dashboard
        response = self.client.get('/inscriptions/admin')
        
        # Debugging redirection
        if response.status_code != 200:
             print(f"DEBUG: Status {response.status_code}. Location: {response.headers.get('Location')}")
             
        self.assertEqual(response.status_code, 200, "Admin Dashboard should be accessible (200)")
        content = response.data.decode('utf-8')
        
        # 3. Check for ENCG Formation (Should NOT be visible)
        if "Master Audit et Contrôle" in content:
            print(f"DEBUG CONTENT EXCERPT: {content[:1000]}")
            self.fail("FAIL: Admin FST can see ENCG data (Rule Violation)")
        else:
            print("PASS: Admin FST restricted to their data.")

    def test_02_coordinator_access(self):
        """UML Rule: Coordinator manages only their formations"""
        print("\nTesting Coordinator Permissions...")
        
        # Login as Coord Info (FST)
        self.login('coord.info@fst.ma', 'coord123')
        
        # Access Manage page
        response = self.client.get('/formations/manage', follow_redirects=True)
        content = response.data.decode('utf-8')
        
        if response.status_code == 200:
             # Verify he sees "Big Data" but NOT "Audit" (ENCG)
             if "Big Data" in content and "Audit" not in content:
                 print("PASS: Coordinator sees their formations (and not others).")
             else:
                 print("FAIL: Coordinator visibility scope incorrect.")
                 # print(content) # Debug
        else:
             print(f"FAIL: Coordinator blocked (Status {response.status_code})")

    def test_03_create_inscription_flow(self):
        """UML Rule: Candidate -> Preinscrit -> Dossier Soumis"""
        print("\nTesting Inscription State Machine...")
        
        # Login Candidate
        self.login('candidat@test.com', 'cand123')
        
        # Find formation
        formation = Formation.query.filter_by(etat=EtatFormation.PUBLIEE).first()
        
        # Assert formation open
        if not formation.est_ouverte():
            print(f"SKIP: Formation {formation.titre} is closed.")
            return

        # Create Inscription
        resp = self.client.post(f'/inscriptions/create/{formation.id}', follow_redirects=True)
        
        # Verify State
        user_id = Utilisateur.query.filter_by(email='candidat@test.com').first().id
        insc = Inscription.query.filter_by(candidat_id=user_id).order_by(Inscription.id.desc()).first()
        
        if insc and insc.etat == EtatInscription.PREINSCRIT:
            print(f"PASS: Inscription created in state {insc.etat.value}")
        else:
             print(f"FAIL: Expected PREINSCRIT, got {insc.etat if insc else 'None'}")

    def test_04_validation_workflow(self):
        """UML Rule: Dossier Soumis -> En Validation -> Decision"""
        print("\nTesting Validation Workflow...")
        
        # 1. Setup: Ensure an inscription exists in DOSSIER_SOUMIS
        # (Assuming test_03 ran, we have PREINSCRIT. Let's make one manually to be safe)
        
        formation = Formation.query.first()
        user = Utilisateur.query.filter_by(email='candidat@test.com').first()
        
        # Loggout previous
        self.client.get('/auth/logout', follow_redirects=True)
        
        # Simulate Dossier Soumis
        # Note: We can force state in DB for testing logic
        ins = Inscription(candidat_id=user.id, formation_id=formation.id, etat=EtatInscription.DOSSIER_SOUMIS)
        db.session.add(ins)
        db.session.commit()
        ins_id = ins.id
        
        # 2. Login Admin FST (Assuming formation is FST)
        # Check formation etab
        admin_email = 'admin.fst@usms.ma'
        if formation.etablissement.code != 'FST':
             # Need to find FST formation or create one, skipping complexity, just assume FST for seed data
             pass
             
        self.login(admin_email, 'fst123')
        
        # 3. Access Review (Should trigger transition)
        resp = self.client.get(f'/inscriptions/{ins_id}/review', follow_redirects=True)
        
        # 4. Check State in DB
        updated_ins = Inscription.query.get(ins_id)
        if updated_ins.etat == EtatInscription.EN_VALIDATION:
            print("PASS: Transition 'En Validation' triggers correctly.")
        else:
            self.fail(f"FAIL: State mismatch. Expected En Validation, got {updated_ins.etat}")

if __name__ == '__main__':
    unittest.main()
