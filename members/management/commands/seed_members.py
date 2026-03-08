from django.core.management.base import BaseCommand
from members.models import Member
import random

class Command(BaseCommand):
    help = 'Seed the database with 10 random members'

    def handle(self, *args, **options):
        firstnames = ['John', 'Jane', 'Bob', 'Alice', 'Charlie', 'Diana', 'Eve', 'Frank', 'Grace', 'Henry']
        lastnames = ['Smith', 'Johnson', 'Williams', 'Brown', 'Jones', 'Garcia', 'Miller', 'Davis', 'Rodriguez', 'Martinez']
        
        for _ in range(10):
            firstname = random.choice(firstnames)
            lastname = random.choice(lastnames)
            Member.objects.create(firstname=firstname, lastname=lastname)
        
        self.stdout.write(self.style.SUCCESS('Successfully seeded 10 members'))