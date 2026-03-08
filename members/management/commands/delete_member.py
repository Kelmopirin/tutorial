from django.core.management.base import BaseCommand, CommandError
from members.models import Member

class Command(BaseCommand):
    help = 'Delete a member by ID'

    def add_arguments(self, parser):
        parser.add_argument('member_id', type=int, help='The ID of the member to delete')

    def handle(self, *args, **options):
        member_id = options['member_id']
        try:
            member = Member.objects.get(id=member_id)
            name = f"{member.firstname} {member.lastname}"
            member.delete()
            self.stdout.write(self.style.SUCCESS(f'Successfully deleted member: {name} (ID: {member_id})'))
        except Member.DoesNotExist:
            raise CommandError(f'Member with ID {member_id} does not exist')
