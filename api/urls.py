from rest_framework_nested import routers
from django.urls import path, include
from rent import views
from api.views import CustomJWTCreateView

router = routers.DefaultRouter()

router.register("rents", views.HouseRentViewSet, basename="rents")
router.register("category", views.CategoryViewSet, basename="category")

houseRentRouter = routers.NestedDefaultRouter(router,"rents",lookup="rent")
houseRentRouter.register("images",views.RentImageViewSet,basename="images")
houseRentRouter.register("reviews", views.ReviewViewSet, basename="reviews")


urlpatterns = [
    path("auth/", include("djoser.urls")),
    path("auth/", include('djoser.urls.jwt')),
    path("auth/jwt/create/", CustomJWTCreateView.as_view(), name="jwt-create"),
    path("", include(router.urls)),
    path("", include(houseRentRouter.urls)),
]
