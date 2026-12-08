from email import policy
from email.parser import BytesParser
from pathlib import Path

from django.core.management.base import BaseCommand

class Command(BaseCommand):
    def add_arguments(self, parser):
        parser.add_argument("email_file", type=Path)

    def handle(self, *args, **options):
        with options["email_file"].open("rb") as email_file:
            message = BytesParser(policy=policy.default).parse(email_file)

        self.stdout.write(str(message["Subject"]))