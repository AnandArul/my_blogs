from fastapi import APIRouter
from controllers.blog_controller import get_blogs

router=APIRouter()

@router.get('/blogs')
def all_blogs():
    return get_blogs()