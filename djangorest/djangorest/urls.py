
from django.contrib import admin
from django.urls import path, include

from drapi import views


from rest_framework.routers import DefaultRouter

# create router object
router = DefaultRouter()

# Register
router.register('model_view', views.model_view_set, basename='teacher')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api-auth/', include('rest_framework.urls')),
    path('aiinfo/', views.aiquest_info),
    path('aiinfo/<int:pk>', views.aiquest_ins),
    path('aicreate/', views.aiquest_create, name = 'aicreate'),
    path('aimodelcreate/<int:pk>', views.aimodelquest_create, name = 'aimodelcreate'),
    path('aimodelcreate/', views.aimodelquest_create, name = 'aimodelcreate'),

    path('aiclasscreate/', views.AiquestCreate.as_view(), name = 'aiclasscreate'),
    path('aiclasscreate/<int:pk>', views.AiquestCreate.as_view(), name = 'aiclasscreate'),

    path('ailist/',views.AiquestList.as_view(), name = 'ailist'),
    path('aimodel/',views.AimodelMixinCreate.as_view(), name = 'aimodel'),
    path('airetrive/<int:pk>',views.AimodelMixinRetrive.as_view(), name = 'airetrive'),
    path('aiupdate/<int:pk>',views.AimodelMixinUpdate.as_view(), name = 'aiupdate'),
    path('aidelete/<int:pk>',views.AimodelMixinDelete.as_view(), name = 'aidelete'),

    path('aicl/',views.AiCL.as_view(), name = 'aicrud'),
    path('airud/<int:pk>',views.AiRUD.as_view(), name = 'aicrud'),

    # ListviewAPI

    path('listview_create/',views.Aiquest_List_Create.as_view(), name = 'listview_create'),
    path('listview_rud/<int:pk> ',views.Aiquest_Retrive_Update_Delete.as_view(), name = 'listview_rud'),

    # model view set
    path('', include(router.urls)),





]
