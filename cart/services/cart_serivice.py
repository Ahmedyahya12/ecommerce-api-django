from rest_framework.response import Response

class CouponError(Exception):
     pass

def apply_coupon_to_cart(cart,coupon):
    
    #verified coupon

    if not coupon.is_active or coupon.used_count >=coupon.usage_limit :
         raise CouponError("Coupon expired or used out usage limit")
    
    original_subtotal=cart.subtotal

    if coupon.discount_type == 'percent':
         discount_amount=cart.subtotal*(coupon.discount/100)
    else:
         discount_amount=cart.discount
    
    new_subtotal=max(original_subtotal-discount_amount,0)

    cart.subtotal=new_subtotal
    cart.save()
    coupon.used_count+=1
    if coupon.used_count >= coupon.usage_limit :
         coupon.is_active=False

    coupon.save()

    return {
        "original_subtotal": original_subtotal,
        "discount": discount_amount,
        "new_subtotal": new_subtotal
    }