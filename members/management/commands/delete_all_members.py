from django.core.management.base import BaseCommand
from members.models import Member

class Command(BaseCommand):
    help = 'Delete all members from the database'

    def handle(self, *args, **options):
        count = Member.objects.count()
        Member.objects.all().delete()
        self.stdout.write(self.style.SUCCESS(f'Successfully deleted {count} members'))
