from django.test import TestCase

from .models import students


class ContactFormTests(TestCase):
    def test_post_saves_name_and_email(self):
        response = self.client.post(
            '/',
            {'name': 'Ada Lovelace', 'email': 'ada@example.com'},
            follow=True,
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            students.objects.values_list('name', 'email').get(),
            ('Ada Lovelace', 'ada@example.com'),
        )

    def test_post_without_email_does_not_save(self):
        response = self.client.post('/', {'name': 'Ada Lovelace'})

        self.assertEqual(response.status_code, 400)
        self.assertEqual(students.objects.count(), 0)

    def test_post_deletes_selected_students_only(self):
        selected = students.objects.create(
            name='Ada Lovelace',
            email='ada@example.com',
        )
        unselected = students.objects.create(
            name='Grace Hopper',
            email='grace@example.com',
        )

        response = self.client.post(
            '/delete-selected/',
            {'student_ids': [str(selected.pk)]},
            follow=True,
        )

        self.assertEqual(response.status_code, 200)
        self.assertFalse(students.objects.filter(pk=selected.pk).exists())
        self.assertTrue(students.objects.filter(pk=unselected.pk).exists())

    def test_delete_requires_post_and_a_selection(self):
        student = students.objects.create(
            name='Ada Lovelace',
            email='ada@example.com',
        )

        get_response = self.client.get('/delete-selected/')
        empty_post_response = self.client.post('/delete-selected/', {})

        self.assertEqual(get_response.status_code, 405)
        self.assertEqual(empty_post_response.status_code, 400)
        self.assertTrue(students.objects.filter(pk=student.pk).exists())
