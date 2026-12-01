from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("login", views.login_redirect, name="login"),
    path("oauth/callback", views.oauth_callback, name="oauth_callback"),
    path("logout", views.logout_view, name="logout"),
    path("vote", views.vote, name="vote"),
    path("my-ballot", views.my_ballot, name="my_ballot"),
    path("my-ballot/edit", views.edit_ballot, name="edit_ballot"),
    path("api/players/search", views.search_players, name="search_players"),
    path("my-ballot/comment", views.submit_comment, name="submit_comment"),
    path("my-ballot/comment/<int:comment_id>/edit", views.edit_comment, name="edit_comment"),
    path("my-ballot/comment/<int:comment_id>/delete", views.delete_comment, name="delete_comment"),
    path("my-ballot/share", views.create_share, name="create_share"),
    path("s/<str:token>", views.public_share, name="public_share"),
    path("my-ballot/share/revoke", views.revoke_share, name="revoke_share"),
    path("about", views.about, name="about"),
    path("my-ballot/delete", views.delete_ballot, name="delete_ballot"),
    path("s/<str:token>/og-image.png", views.share_og_image, name="share_og_image"),
]
