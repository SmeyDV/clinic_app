import mongoengine
from mongoengine import Document, StringField

mongoengine.connect(
    db='clinic_db',
    host='mongodb+srv://reaksmeyrin15:Paragon2026@cluster0.jnwyamf.mongodb.net/clinic_db'
)

class Test(Document):
    name = StringField()

# Write
t = Test(name='hello atlas').save()
print('Write OK:', t.id)

# Read
result = Test.objects.first()
print('Read OK:', result.name)

# Cleanup
Test.objects.all().delete()
print('Connection working perfectly.')