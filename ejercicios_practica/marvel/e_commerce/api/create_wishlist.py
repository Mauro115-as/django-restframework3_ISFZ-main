from django.contrib.auth.models import User
from e_commerce.models import Comic, WishList

# Obtener el usuario
user = User.objects.first()
print(f"User ID: {user.id}, Username: {user.username}")

# Verificar si existe el comic de Spider-Man
spiderman = Comic.objects.filter(marvel_id=1001).first()

if spiderman:
    print(f"✅ Comic encontrado: {spiderman.title}")
    
    # Crear o actualizar en WishList con AMBOS flags en True
    wishlist_item, created = WishList.objects.update_or_create(
        user=user,
        comic=spiderman,
        defaults={
            'favorite': True,
            'cart': True,
            'wished_qty': 2,
            'buied_qty': 0
        }
    )
    
    if created:
        print(f"✅ WishList creado para {spiderman.title}")
    else:
        print(f"✅ WishList actualizado para {spiderman.title}")
    
    check = WishList.objects.filter(user=user, comic=spiderman).first()
    print(f"Favorite: {check.favorite}, Cart: {check.cart}")
    
else:
    print("❌ No existe el comic. Creándolo...")
    spiderman = Comic.objects.create(
        marvel_id=1001,
        title='Spider-Man Vol 1',
        description='Amazing Spider-Man adventures',
        price=15.99,
        stock_qty=10,
        picture='https://i.annihil.us/u/prod/marvel/i/mg/3/50/526548a343e4b.jpg'
    )
    print(f"✅ Comic creado: {spiderman.title}")
    
    WishList.objects.create(
        user=user,
        comic=spiderman,
        favorite=True,
        cart=True,
        wished_qty=2
    )
    print(f"✅ WishList creado para {spiderman.title}")

# Crear más comics
iron_man = Comic.objects.filter(marvel_id=1002).first()
if iron_man:
    WishList.objects.update_or_create(
        user=user,
        comic=iron_man,
        defaults={'favorite': True, 'cart': True, 'wished_qty': 1}
    )
    print(f"✅ Iron Man agregado a wishlist")

print("\n🎯 Resultado final:")
wishlist_count = WishList.objects.filter(user=user, favorite=True, cart=True).count()
print(f"Total de comics favoritos Y en carrito: {wishlist_count}")