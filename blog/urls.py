from django. urls import path
from  .  import views

urlpatterns = [
    # path("", views.blogHome,name="blogHome"),
    # path("blogdetails/", views.blogdetails,name="blogdetails"),
    # path("addblog", views.addblog,name="addblog"),
    
    path("",views.blogHome,name="blogHome"),
    path("new/",views.blogNew,name="blogNew"),
    path('<int:pk>/', views.blogDetails,  name="blogDetails"),
    path("delete/<int:id>/", views.deleteBlog, name="deleteBlog")

]
