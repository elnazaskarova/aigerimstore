import os
import django


os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'my_shop.settings')
django.setup()

from store.models import Product, Category

def populate():
    
    print("Cleaning database...")
    Product.objects.all().delete()

   
    shoes, _ = Category.objects.get_or_create(name="Shoes")
    bags, _ = Category.objects.get_or_create(name="Accessories")
    clothes, _ = Category.objects.get_or_create(name="Clothing")

    
    items = [
        {
            "name": "Nike Heritage Backpack Black", 
            "price": 2340, "cat": bags, 
            "desc": "Dense fabric. Lightweight material.",
            "img": "products/nike.png"
        },
        {
            "name": "Dr Martens 1461 Bex Shoes", 
            "price": 13590, "cat": shoes, 
            "desc": "Smooth leather upper. Natural materials.",
            "img": "products/boots.png"
        },
        {
            "name": "ASOS DESIGN Navy Wide Trousers", 
            "price": 2890, "cat": clothes, 
            "desc": "Lightweight stretch fabric. Textured seersucker.",
            "img": "products/trouserss.png" 
        }
    ]

    
    for item in items:
        Product.objects.create(
            name=item['name'],
            price=item['price'],
            category=item['cat'],
            description=item['desc'],
            image=item['img']
        )
    
    print("Success: Fashion products with images added!")


if __name__ == '__main__':
    populate()