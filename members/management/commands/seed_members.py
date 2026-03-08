from django.core.management.base import BaseCommand
from members.models import Member
import random
import requests

class Command(BaseCommand):
    help = 'Seed the database with 10 random members'

    def handle(self, *args, **options):
        data=requests.get('https://randomuser.me/api/?results=10').json()
        for i in range(10):
            firstname = data['results'][i]['name']['first']
            lastname = data['results'][i]['name']['last']
            email = data['results'][i]['email']
            Member.objects.create(firstname=firstname, lastname=lastname, email=email)
        
        self.stdout.write(self.style.SUCCESS('Successfully seeded 10 members'))