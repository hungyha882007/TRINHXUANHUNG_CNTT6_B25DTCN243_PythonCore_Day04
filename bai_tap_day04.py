# ==========================================
# 1. DỮ LIỆU ĐẦU VÀO THỰC TẾ
# ==========================================
raw_registers = [ 
    {"name": "  Nguyen Van An  ", "email": "an.nguyen@gmail.com", "phone": "0987654321"}, 
    {"name": "Tran Thi Bich", "email": "bich_gmail.com", "phone": "0912345678"}, 
    {"name": "Le Hoang Cuong", "email": "cuong@rikkei.edu.vn", "phone": "0123456789"}, 
    {"name": "  Pham Minh Dung ", "email": "dung@gmail.com  ", "phone": "0355667788"} 
] 

orders = [ 
    {"id": "DH01", "total": "12500000", "discount_code": "VIP10", "is_vip": True}, 
    {"id": "DH02", "total": "450000", "discount_code": "INVALID", "is_vip": False}, 
    {"id": "DH03", "total": "ABC_ERROR", "discount_code": "", "is_vip": False}, 
    {"id": "DH04", "total": "8500000", "discount_code": "VIP20", "is_vip": True} 
] 


# ==========================================
# BÀI 1: VALIDATE THÔNG TIN ĐĂNG KÝ
# ==========================================
def validate_registration_input(name, email, phone):
    clean_name = name.strip()
    clean_email = email.strip().lower()
    clean_phone = phone.strip()
    
    is_email_valid = "@" in clean_email
    valid_prefixes = ("03", "05", "07", "08", "09")
    
    # Kiểm tra SĐT đầy đủ điều kiện
    is_phone_length_and_digit = len(clean_phone) == 10 and clean_phone.isdigit()
    is_phone_prefix_valid = clean_phone.startswith(valid_prefixes)
    is_phone_valid = is_phone_length_and_digit and is_phone_prefix_valid
    
    # Tìm lý do lỗi chi tiết (phục vụ hiển thị đúng báo cáo)
    reason = ""
    if not is_email_valid:
        reason = "Thiếu '@'"
    elif not is_phone_prefix_valid:
        reason = "Sai đầu số VN"
    elif not is_phone_length_and_digit:
        reason = "Sai định dạng SĐT"
        
    return clean_name, clean_email, is_email_valid, clean_phone, is_phone_valid, reason

print("BÁO CÁO CHUẨN HÓA & VALIDATE THÔNG TIN ĐĂNG KÝ")
for idx, reg in enumerate(raw_registers, start=1):
    c_n, c_e, e_ok, c_p, p_ok, reason = validate_registration_input(reg["name"], reg["email"], reg["phone"])
    
    if e_ok and p_ok:
        status_str = "Trạng thái: HỢP LỆ"
    else:
        status_str = f"Trạng thái: KHÔNG HỢP LỆ ({reason})"
        
    print(f"[{idx}] {c_n} | Email: {c_e} | SĐT: {c_p} -> {status_str}")


# ==========================================
# BÀI 2: TÍNH HÓA ĐƠN THUẾ VAT & TRY-EXCEPT
# ==========================================
def safe_process_invoice(order_id, raw_total, discount_code, is_vip):
    try:
        # Ép kiểu dữ liệu
        subtotal = float(raw_total)
        
        # Tính chiết khấu
        discount_rate = 0.0
        if is_vip and discount_code == "VIP10":
            discount_rate = 0.10
        elif is_vip and discount_code == "VIP20":
            discount_rate = 0.20
            
        discount_amount = subtotal * discount_rate
        subtotal_after_discount = subtotal - discount_amount
        
        # Tính thuế VAT và tổng tiền
        vat = subtotal_after_discount * 0.10
        final_total = subtotal_after_discount + vat
        
        # Phân loại hóa đơn
        tier = "HÓA ĐƠN LỚN (VIP)" if final_total >= 10000000 else "HÓA ĐƠN THƯỜNG"
        
        # Chuẩn bị thông tin mã giảm giá để hiển thị
        ck_text = f"CK ({discount_code}): {discount_amount:,.0f}" if discount_rate > 0 else "CK: 0"
        
        print(f"[{order_id}] Tiền hàng: {subtotal:,.0f} | {ck_text} | VAT 10%: {vat:,.0f} -> Tổng: {final_total:,.0f} VNĐ [{tier}]")
        
    except ValueError:
        print(f"Xử lý lỗi [{order_id}]: Số tiền '{raw_total}' không hợp lệ! Bỏ qua đơn hàng.")

print("\nBÁO CÁO XỬ LÝ HÓA ĐƠN AN TOÀN (TRY-EXCEPT & VAT)")
for order in orders:
    safe_process_invoice(order["id"], order["total"], order["discount_code"], order["is_vip"])