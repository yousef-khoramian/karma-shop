function SendComment(ProductId){
    var message=$('#comment').val()
    $.get('/products/add-comment/',{
        'message':message,
        'product_id':ProductId,
    }).then(res=>{
        $('#comment').val('')
        $('#comment_component').html(res)
    })
}


function AddToOrder(ProductId,Status){
    var count=$('#count').val()
    if(Status === 'list'){
        count=1
    }
    $.get('/user-basket/add-to-order/',{
        'product_id':ProductId,
        'count':count
    })
}


function DeleteItemOrder(ProductId){
    $.get('/user-basket/delete-order/',{
        'product_id':ProductId,
    }).then(res=>{
        $('#user_basket_component').html(res)
    })
}


function ChangeCountOrder(ProductId,Status){
    $.get('/user-basket/change-count-order/',{
        'product_id':ProductId,
        'status':Status
    }).then(res=>{
        $('#user_basket_component').html(res)
    })
}


function ArticleComment(ArticleId){
    var message=$('#message').val()
    var parent_id=$('#parent_id').val()
    $.get('/articles/add-comment/',{
        'message':message,
        'parent_id':parent_id,
        'article_id':ArticleId
    }).then(res=>{
        $('#message').val('')
        $('#comment_component').html(res)
    })
}


function ArticleReplyComment(ParentId){
    $('#parent_id').val(ParentId)
    document.getElementById('scroll').scrollIntoView({behavior:'smooth'})
}