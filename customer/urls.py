from django.urls import path
from .views import *
from . import views




urlpatterns=[
    path('home',CustomerHomeView.as_view(),name='home'),
    path('plist/<str:cat>',ProductListView.as_view(),name='plist'),
    path('pdetail/<int:pid>',ProductDetailView.as_view(),name='pdetail'),
    path('addtocart/<int:pid>',addToCart,name='addtocart'),
    path('cartlist',CartListView.as_view(),name='cartlist'),
    path('inc/<int:id>',increaseQuantity,name='inc'),
     path('dec/<int:id>',decreaseQuantity,name='dec'),
      path('deleteitem/<int:id>',deleteCartItem,name='deleteitem'),
      path('porder/<int:id>',placeOrderView,name='porder'),
       path('orderlist',OrderListView.as_view(),name='orders'),
       path('corder/<int:id>',cancelOrder,name='corder'),
     path('search',searchproduct,name='search'),
     path('aboutus',AboutUsView.as_view(),name='aboutus'),
     path('randr',ReturnView.as_view(),name='randr'),
     path('contact',ContactView.as_view(),name='contact'),
      path('terms',TermView.as_view(),name='terms'),
       path('privacy',PrivacyView.as_view(),name='privacy'),
        path('booknow',BookNowView.as_view(),name='booknow'),
         path('place_order/<int:product_id>/', views.place_order, name='place_order'),
    path('order_confirmation/<int:order_id>/', views.order_confirmation, name='order_confirmation'),
    # path('product/<int:id>/review/', add_review, name='add_review'),
    path('add_review/<int:id>/', add_review, name='add_review'),
    path('review/<int:review_id>/update/', update_review, name='update_review'),
    path('product/<int:pk>/reviews/', view_reviews, name='view_reviews'),
    path('review/<int:id>/delete/', delete_review, name='delete_review'),
    path('reviews/<int:pk>/',view_reviews, name='view_reviews'),

   
    


]
