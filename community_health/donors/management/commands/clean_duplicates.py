from django.core.management.base import BaseCommand
from donors.models import BloodDonor
from django.db.models import Count

class Command(BaseCommand):
    help = "Clean duplicate BloodDonor entries based on contact"

    def handle(self, *args, **options):
        duplicates = (
            BloodDonor.objects
            .values("contact")
            .annotate(count=Count("id"))
            .filter(count__gt=1)
        )

        if not duplicates:
            self.stdout.write(self.style.SUCCESS("✅ No duplicates found."))
            return

        for dup in duplicates:
            donors = BloodDonor.objects.filter(contact=dup["contact"]).order_by("id")
            keep = donors.first()
            self.stdout.write(self.style.WARNING(f"Keeping donor: {keep}"))

            # Delete all extras
            for extra in donors[1:]:
                self.stdout.write(f"Deleting duplicate donor: {extra}")
                extra.delete()

        self.stdout.write(self.style.SUCCESS("🎉 Duplicate cleanup completed!"))
