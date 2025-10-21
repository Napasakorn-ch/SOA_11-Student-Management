from django.core.management.base import BaseCommand
from students.models import Student

class Command(BaseCommand):
    help = 'Seed database with sample student data'

    def handle(self, *args, **options):
        # ลบข้อมูลเก่าทั้งหมด (optional)
        Student.objects.all().delete()
        self.stdout.write(self.style.WARNING('Cleared all existing student data'))

        # ข้อมูลนักเรียนตัวอย่าง (ไม่มี email)
        sample_students = [
            {
                'student_id': '6631000001',
                'first_name': 'สมชาย',
                'last_name': 'ใจดี',
                'faculty': 'Engineering',
                'gpa': 3.25
            },
            {
                'student_id': '6631000002', 
                'first_name': 'สุนิสา',
                'last_name': 'ศรีสุข',
                'faculty': 'Science',
                'gpa': 3.75
            },
            {
                'student_id': '6631000003',
                'first_name': 'อนุชา', 
                'last_name': 'ทองแท้',
                'faculty': 'Business',
                'gpa': 2.95
            },
            {
                'student_id': '6631000004',
                'first_name': 'มณฑา',
                'last_name': 'เก่งดี', 
                'faculty': 'Engineering',
                'gpa': 3.90
            },
            {
                'student_id': '6631000005',
                'first_name': 'Robert',
                'last_name': 'Johnson',
                'faculty': 'Science', 
                'gpa': 3.10
            }
        ]
        
        created_count = 0
        for student_data in sample_students:
            try:
                student = Student.objects.create(**student_data)
                created_count += 1
                self.stdout.write(
                    self.style.SUCCESS(f'✓ Created student: {student.student_id} - {student.first_name} {student.last_name}')
                )
            except Exception as e:
                self.stdout.write(
                    self.style.ERROR(f'✗ Error creating student {student_data["student_id"]}: {e}')
                )
        
        self.stdout.write(
            self.style.SUCCESS(f'Successfully created {created_count} students!')
        )