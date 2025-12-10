from .views import home, token, pay, stk, test_token
from . import views
from stkpush import views


app_name = "stkpush"

urlpatterns = [
    path('', views.home, name="home"),
    path('token', views.token, name='token'),
    path('pay', views.pay, name='pay'),
    path('stk', views.stk, name="stk")
    # path('test-token/', test_token, name='test_token'),

]