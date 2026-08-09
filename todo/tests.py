from django.test import TestCase
from .models import Todo
from .forms import TodoForm

# Create your tests here.
class TodoTest(TestCase):

    def test_create_todo(self):
        todo = Todo.objects.create(
            title = "Pythonを勉強する",
            priority = "高"
        )

        self.assertEqual(Todo.objects.count(),1)
        self.assertEqual(todo.title , "Pythonを勉強する")
        self.assertEqual(todo.priority , "高")

    def test_update_todo(self):
        todo = Todo.objects.create(
            title = "Pythonを勉強する",
            priority = "高"
        )

        todo.is_completed = True
        todo.save()

        todo.refresh_from_db()

        self.assertTrue(todo.is_completed)

    def test_delete_todo(self):
        todo = Todo.objects.create(
            title = "Pythonを勉強する",
            priority = "高"
        )

        self.assertEqual(Todo.objects.count(),1)

        todo.delete()

        self.assertEqual(Todo.objects.count(),0)

    def test_invalid_priority(self):
        form = TodoForm(data={
            "title": "Pythonを勉強する",
            "priority": "超高",
        })

        self.assertFalse(form.is_valid())
        self.assertEqual(Todo.objects.count(), 0)
        self.assertIn("priority", form.errors)

    def test_invalid_title(self):
        form = TodoForm(data={
            "title" : "",
            "priority" : "低"
        })

        self.assertFalse(form.is_valid())
        self.assertEqual(Todo.objects.count(), 0)
        self.assertIn("title", form.errors)

    def test_invalid_title_and_priority(self):
        form = TodoForm(data={
            "title" : "",
            "priority" : "超高"
        })

        self.assertFalse(form.is_valid())
        self.assertEqual(Todo.objects.count(), 0)
        self.assertIn("title", form.errors)
        self.assertIn("priority", form.errors)