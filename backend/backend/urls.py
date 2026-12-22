from django.contrib import admin
from django.urls import include, path
from rest_framework import routers  # сторонние пакеты — вторая группа

from api import views  # локальный импорт — третья группа

router = routers.DefaultRouter()
router.register('tasks', views.TaskView, 'task')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
]
