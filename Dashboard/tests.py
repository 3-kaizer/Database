from django.test import TestCase, Client
from django.urls import reverse
from .models import Student
from django.contrib.auth.models import User


class DashboardUpdateTest(TestCase):
    def setUp(self):
        """Set up test data"""
        self.client = Client()
        # Create a test user
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        # Create a test student
        self.student = Student.objects.create(
            name='John Doe',
            course='Computer Science',
            age=20,
            gender='Male',
            email='john@example.com'
        )

    def test_dashboard_displays_students(self):
        """Test that dashboard displays students"""
        # Login required
        self.client.login(username='testuser', password='testpass123')
        
        # Access dashboard
        response = self.client.get(reverse('dashboard'))
        
        # Check response
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'John Doe')
        self.assertContains(response, 'Computer Science')
        self.assertContains(response, 'john@example.com')

    def test_update_student(self):
        """Test updating a student's information"""
        # Login required
        self.client.login(username='testuser', password='testpass123')
        
        # Get the update URL
        update_url = reverse('update_student', args=[self.student.id])
        
        # Submit updated data
        response = self.client.post(update_url, {
            'name': 'Jane Doe',
            'course': 'Information Technology',
            'age': 21,
            'gender': 'Female',
            'email': 'jane@example.com'
        })
        
        # Check redirect to dashboard
        self.assertEqual(response.status_code, 302)
        
        # Verify the student was updated in database
        self.student.refresh_from_db()
        self.assertEqual(self.student.name, 'Jane Doe')
        self.assertEqual(self.student.course, 'Information Technology')
        self.assertEqual(self.student.age, 21)
        self.assertEqual(self.student.gender, 'Female')
        self.assertEqual(self.student.email, 'jane@example.com')

    def test_dashboard_shows_updated_data(self):
        """Test that dashboard displays updated student information"""
        # Login required
        self.client.login(username='testuser', password='testpass123')
        
        # Update the student
        self.student.name = 'Updated Name'
        self.student.course = 'Updated Course'
        self.student.save()
        
        # Access dashboard
        response = self.client.get(reverse('dashboard'))
        
        # Check that updated data is displayed
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Updated Name')
        self.assertContains(response, 'Updated Course')
        self.assertNotContains(response, 'John Doe')  # Old name should not be there

    def test_update_requires_login(self):
        """Test that update_student view requires login"""
        # Don't login
        update_url = reverse('update_student', args=[self.student.id])
        response = self.client.get(update_url)
        
        # Should redirect to login (302) or return 403
        self.assertIn(response.status_code, [302, 403])

    def test_delete_requires_login(self):
        """Test that delete_student view requires login"""
        # Don't login
        delete_url = reverse('delete_student', args=[self.student.id])
        response = self.client.get(delete_url)
        
        # Should redirect to login (302) or return 403
        self.assertIn(response.status_code, [302, 403])
