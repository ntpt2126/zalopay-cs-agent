# Zalopay Knowledge Base — FAQ & Policy Nội Bộ

> File này là sample. Bạn có thể thêm/sửa nội dung theo tài liệu thực tế của Zalopay.

---

## PHẦN 1: NẠP TIỀN & RÚT TIỀN

### FAQ-001: Khách không nạp được tiền vào ví Zalopay
**Triệu chứng:** Giao dịch nạp tiền bị từ chối / báo lỗi
**Nguyên nhân thường gặp:**
- Thẻ ngân hàng chưa đăng ký Internet Banking / SMS OTP
- Số dư tài khoản ngân hàng không đủ
- Thẻ bị khóa hoặc hết hạn
- Vượt hạn mức nạp trong ngày

**Hướng xử lý:**
1. Kiểm tra số dư thẻ nguồn
2. Kiểm tra hạn mức nạp tiền còn lại trong ngày (tối đa 50 triệu/ngày với ví thường, 100 triệu/ngày với ví đã xác thực)
3. Thử đổi sang phương thức nạp khác (ATM nội địa, Visa/Mastercard, ngân hàng liên kết)
4. Nếu vẫn lỗi → chuyển lên team kỹ thuật kèm mã giao dịch

**Nguồn:** Policy Nạp Tiền v2.3 / Mục 4.1

---

### FAQ-002: Khách muốn rút tiền về tài khoản ngân hàng
**Điều kiện rút tiền:**
- Ví Zalopay đã được xác thực eKYC (định danh điện tử)
- Số dư ví ≥ số tiền muốn rút
- Tài khoản ngân hàng đã được liên kết và xác minh

**Hạn mức rút:**
- Ví chưa xác thực: KHÔNG rút được
- Ví đã xác thực: Tối đa 100 triệu/lần, 200 triệu/ngày

**Thời gian xử lý:** 1–3 ngày làm việc (thường trong ngày với ngân hàng đối tác)

**Phí rút tiền:** Miễn phí với lần rút đầu trong tháng; từ lần 2 trở đi: 1.100đ/giao dịch

**Nguồn:** Policy Rút Tiền v3.1 / Mục 2

---

### FAQ-003: Giao dịch nạp tiền bị trừ tiền nhưng ví không cộng
**Xử lý khẩn:**
1. Xác nhận giao dịch với khách: số tiền, ngân hàng, thời gian giao dịch
2. Tra cứu transaction ID trên hệ thống CRM
3. Nếu trạng thái "Pending > 30 phút": escalate lên team Finance
4. Thời gian hoàn tiền tối đa: 5–7 ngày làm việc
5. Gửi email xác nhận cho khách ngay khi nhận được claim

**Nguồn:** SOP Xử Lý Khiếu Nại Giao Dịch / Bước 3.2

---

## PHẦN 2: XÁC THỰC TÀI KHOẢN (eKYC)

### FAQ-004: Khách xác thực eKYC không thành công
**Lý do thường gặp:**
- Ảnh CCCD/CMND bị mờ, chói sáng, bị che khuất
- Selfie không khớp với ảnh trên giấy tờ
- CCCD/CMND đã hết hạn
- Tên/ngày sinh không khớp với thông tin đã đăng ký số điện thoại

**Hướng dẫn khách:**
1. Chụp ảnh CCCD trong điều kiện ánh sáng tốt, không chói
2. Đặt CCCD thẳng, không nghiêng, không che góc
3. Khi selfie: không đeo kính, không đội mũ, nhìn thẳng
4. Thử lại tối đa 3 lần/ngày

**Nếu vẫn thất bại sau 3 lần:** Hướng dẫn khách ra điểm giao dịch Zalopay gần nhất để xác thực trực tiếp

**Nguồn:** Hướng Dẫn eKYC v1.5 / Mục 6

---

### FAQ-005: Khách hỏi về nâng hạn mức ví
**Hạn mức theo mức xác thực:**

| Loại ví | Số dư tối đa | Nạp/ngày | Chuyển/ngày |
|---------|-------------|----------|-------------|
| Ví cơ bản (chưa xác thực) | 20 triệu | 20 triệu | 5 triệu |
| Ví đã xác thực eKYC | 100 triệu | 100 triệu | 100 triệu |

**Để nâng hạn mức:** Khách cần hoàn thành xác thực eKYC trong ứng dụng Zalopay

**Nguồn:** Chính Sách Hạn Mức Ví / Phụ lục A

---

## PHẦN 3: THANH TOÁN & CHUYỂN TIỀN

### FAQ-006: Chuyển tiền nhầm người
**Chính sách:**
- Zalopay KHÔNG thể tự động hoàn tiền trong trường hợp chuyển nhầm
- Đây là giao dịch hợp lệ về mặt kỹ thuật

**Hướng xử lý:**
1. Hướng dẫn khách liên hệ trực tiếp người nhận để yêu cầu chuyển lại
2. Nếu người nhận không hợp tác → khách có thể làm đơn trình báo cơ quan chức năng
3. Zalopay hỗ trợ cung cấp bằng chứng giao dịch (lịch sử chuyển tiền) khi có yêu cầu pháp lý

**Lưu ý với CS:** KHÔNG hứa hẹn hoàn tiền, KHÔNG can thiệp tài khoản người nhận

**Nguồn:** Policy Giao Dịch Chuyển Tiền v2.0 / Điều 8.3

---

### FAQ-007: Thanh toán QR thất bại
**Kiểm tra nhanh:**
1. Số dư ví có đủ không?
2. Mã QR có còn hạn không? (QR động hết hạn sau 5 phút)
3. Camera điện thoại có quét được mã không?
4. Merchant có đang trong danh sách đối tác Zalopay không?

**Lỗi hay gặp:** "Merchant không hợp lệ" → Merchant chưa kích hoạt hoặc tạm ngừng dịch vụ → Hướng dẫn thanh toán bằng phương thức khác

**Nguồn:** SOP Hỗ Trợ Thanh Toán QR / Mục 5

---

## PHẦN 4: TÀI KHOẢN & BẢO MẬT

### FAQ-008: Khách quên mã PIN Zalopay
**Hướng dẫn reset PIN:**
1. Mở ứng dụng Zalopay → Màn hình nhập PIN → Chọn "Quên mã PIN"
2. Xác minh qua OTP gửi về số điện thoại đã đăng ký
3. Tạo PIN mới (6 chữ số, không trùng số điện thoại, không liên tiếp 123456)

**Lưu ý:** Nhân viên CS KHÔNG được reset PIN thay khách, KHÔNG được hỏi mã PIN của khách

**Nguồn:** Policy Bảo Mật Tài Khoản / Điều 3.1

---

### FAQ-009: Khách bị mất điện thoại / lo ngại bị xâm nhập tài khoản
**Hành động khẩn cấp (xử lý ngay):**
1. Tạm khóa ví Zalopay: Hotline **1900 545436** (24/7) hoặc CS xử lý trực tiếp nếu có quyền
2. Hướng dẫn khách đăng nhập thiết bị mới và đổi PIN ngay
3. Kiểm tra lịch sử giao dịch gần nhất để phát hiện giao dịch bất thường
4. Nếu có giao dịch lạ → lập ticket khẩn lên team Security

**Nguồn:** SOP Xử Lý Sự Cố Bảo Mật / Quy Trình 1A

---

### FAQ-010: Khách muốn đóng/xóa tài khoản Zalopay
**Điều kiện để đóng tài khoản:**
- Số dư ví = 0 (đã rút hoặc chuyển hết)
- Không có giao dịch đang chờ xử lý
- Không có tranh chấp/khiếu nại đang mở

**Quy trình:**
1. Khách gửi yêu cầu qua: Ứng dụng → Hỗ trợ → Yêu cầu đóng tài khoản
2. CS tạo ticket, team phụ trách xử lý trong 5–7 ngày làm việc
3. Gửi email xác nhận cho khách sau khi hoàn tất

**Lưu ý:** Dữ liệu giao dịch được lưu trữ theo quy định pháp luật (tối thiểu 5 năm)

**Nguồn:** Policy Quản Lý Tài Khoản v1.8 / Chương 7

---

## PHẦN 5: KHUYẾN MÃI & HOÀN TIỀN

### FAQ-011: Khách không nhận được cashback/khuyến mãi
**Kiểm tra các điều kiện:**
1. Khách có đáp ứng điều kiện chương trình không? (tài khoản mới, mã khuyến mãi, giới hạn số lần)
2. Giao dịch có thực hiện trong thời gian khuyến mãi không?
3. Phương thức thanh toán có được áp dụng không?
4. Khách đã nhập mã khuyến mãi đúng chỗ chưa?

**Thời gian cộng cashback:** Thường trong 24–72 giờ sau giao dịch hợp lệ

**Nếu đáp ứng đủ điều kiện mà không nhận được:** Tạo ticket cho team Marketing kèm: transaction ID, thông tin chương trình KM, screenshot

**Nguồn:** Hướng Dẫn Xử Lý Khuyến Mãi v4.2

---

## PHẦN 6: THÔNG TIN CHUNG

### FAQ-012: Hotline và giờ hỗ trợ
- **Hotline:** 1900 545436 (24/7)
- **Email:** support@zalopay.vn
- **Chat trong app:** Ứng dụng Zalopay → Hỗ trợ → Chat với Zalopay
- **Thời gian xử lý qua email:** 1–2 ngày làm việc

### FAQ-013: Ứng dụng Zalopay tương thích thiết bị
- **iOS:** iOS 13.0 trở lên
- **Android:** Android 6.0 (Marshmallow) trở lên
- **Khuyến nghị:** Cập nhật ứng dụng lên phiên bản mới nhất từ App Store / Google Play

---
*Knowledge Base cập nhật lần cuối: 06/2026 | Version: 1.0*
*Mọi thắc mắc về nội dung KB liên hệ: team-cs-knowledge@zalopay.vn*


---

## PHẦN 7: BILLING & TELCO — HƯỚNG DẪN KIỂM TRA GIAO DỊCH

> **Nguồn:** ZION - CS - TT - D.19 & D.18 | Áp dụng cho toàn bộ nhân viên CS Zalopay

---

### FAQ-T01: Quy trình kiểm tra giao dịch Telco (nạp điện thoại, data, thẻ...)

**Bước kiểm tra trước khi vào tool CPS Telco:**
1. Kiểm tra trạng thái giao dịch trên tool CXM_TPE - Thông tin giao dịch trước
2. Nếu GD trên TPE **thất bại**: CS kiểm tra mã lỗi và tư vấn HXL tương ứng. Kiểm tra GD có log refund không:
   - Có log refund: CS tư vấn GD đã được hoàn tiền
   - Không có log refund: CS báo GD chưa trừ tiền nhờ KH kiểm tra lại
3. Nếu GD trên TPE **thành công**: Kiểm tra GD có log refund không
   - Có log refund: CS tư vấn GD thất bại và đã được hoàn tiền
   - Không có log refund: Truy cập tool CPS Telco để kiểm tra tiếp

**Link tool CPS Telco:** https://zlp-telco-cstool.zalopay.vn/vnglogin
**Đăng nhập:** Tài khoản email công ty (domain@vng.com.vn) → Log in 365 → Login with O365
**Lưu ý đăng nhập:** Tool yêu cầu kết nối OpenVPN. Nếu lỗi → kiểm tra OpenVPN trước.

**Thao tác tra cứu CPS Telco:**
- Bước 1: Chọn trường search tương ứng với AppID của giao dịch (TOPUP/TELCO/POSTPAID)
- Bước 2: Vào "CS" → "Search Order" hoặc "Operations" → "Search Log"
- Bước 3: Chọn Loại ID và nhập thông tin:
  - OrderID = Mã đơn hàng = AppTransID trên tool TPE (phổ biến)
  - ZpTransID = Mã giao dịch - TransID trên tool TPE (phổ biến)
  - Provider TransID = Mã nhà cung cấp (ít dùng)
  - ZalopayID = UserID của khách hàng
  - Phone Number = Số điện thoại khách hàng
- Bước 4: Nhấn "Search"
- Bước 5: Đọc kết quả tại cột "Return Code" và "TPE Return Code"

**Danh sách AppID và trường search CPS Telco:**

| Loại dịch vụ | AppID | Trường search | Lưu ý |
|---|---|---|---|
| Nạp tiền điện thoại | 61 - Nạp ĐT | TOPUP | |
| Nạp data điện thoại | 441 - Nạp Data 3G/4G | TELCO | GD sau 14h48 ngày 26/11/2024 |
| Nạp data điện thoại | 3953 - Nạp Data MBF Phương Quân | TELCO | |
| Nạp data điện thoại | 4043 - Nạp Data 4G/5G Vietnamobile | TELCO | |
| Nạp data điện thoại | 4016 - Nạp Data 4G/5G Wintel | TELCO | |
| Nạp data điện thoại | 4105 - Nạp Data MBF IRIS | TELCO | |
| Combo Data | 455 - Nạp điện thoại | TELCO | GD sau 13h48 ngày 5/11/2024 |
| Combo Data | 4307 - Nạp Combo 4G/5G Sann | TELCO | |
| Combo Data | 4099 - Nạp Combo MBF IRIS | TELCO | |
| Nạp data quốc tế | 2960 - Nạp data quốc tế | TELCO | |
| Thẻ data nội địa | 2172 - Thẻ Data | TELCO | GD sau 15h20 ngày 31/03/2025 |
| Thẻ điện thoại | 12 - Thẻ ĐT | TELCO | GD sau 15h20 ngày 31/03/2025 |
| Hóa đơn điện thoại trả sau | 451 - Điện Thoại Trả Sau | POSTPAID | |
| Hóa đơn điện thoại trả sau | 453 - VNPT Postpaid | POSTPAID | |
| Mã thẻ Google Play | 3628 - Thẻ Google Play | TELCO | |
| Mã thẻ App Store Card | 6699 - App Store Card | TELCO | |
| Esim du lịch | 3918 - eSIM du lịch Gohub | TELCO | |

**Nguồn:** ZION - CS - TT - D.18 / Mục 2.1

---

### FAQ-T02: Xử lý theo Return Code trên CPS Telco

**Return Code = 1 (Đối tác đã cung cấp dịch vụ):**
- Xác minh KH đã nhận dịch vụ chưa; nếu chưa: hướng dẫn KH liên hệ trực tiếp nhà mạng kiểm tra (số dư, thẻ đã sử dụng...)
- Nếu KH đã liên hệ nhà mạng nhưng chưa nhận → ghi nhận chuyển LV2 check với NCC
- Tình huống đặc biệt theo đối tác:
  - IMEDIA_ZION (Viettel, Mobifone, Vinaphone, Vietnamobile): Thẻ ĐT/Data lỗi → CS hướng dẫn KH tự kiểm tra với nhà mạng. Nếu cần, thu thập serial + ảnh lỗi, nhu cầu hoàn tiền/thẻ mới → LV2 check với Dev Telco/Thanh Sơn
  - VIETTELVDS_ZION (Viettel): Ưu tiên hướng dẫn KH tự kiểm tra → nếu chưa nhận, LV1 chuyển LV2
  - Provider code khác/IRIS: CS hướng dẫn KH tự liên hệ kiểm tra với NCC qua hotline hoặc kênh chính thức
- SLA: LV2 hẹn KH tối đa 1-3 ngày làm việc kể từ ngày giao dịch

**Return Code khác 1 (Lỗi, chưa cung cấp dịch vụ):**
- Hẹn tra soát T+1 hoặc T+2 ngày làm việc tùy loại dịch vụ
- Đóng case tại LV1/OUT nếu KH đồng ý
- Nếu quá SLA, KH gay gắt, hoặc lỗi nghiêm trọng → LV1 chuyển LV2 phối hợp Dev/NCC
- Mã lỗi cụ thể:
  - -53, -54 (Topup): Tra soát T+1; nếu căng thẳng → chuyển LV2
  - -400, -402 (Data/Combo): Tra soát T+1 (Vinaphone Combo là T+2); quá SLA → chuyển LV2 Thanh Sơn
  - -400 (Postpaid): Phối hợp Dev Viettel hoặc NCC nếu cần
  - -401: Thường auto-refund; nếu fail → LV2 mail OP
  - Hầu hết lỗi khác: auto-refund ngay
- SLA: LV2 hẹn KH tối đa 1-3 ngày làm việc kể từ ngày escalated

**Không có giao dịch trên CPS Telco:**
- Xác minh thông tin tra cứu (AppID, OrderID, TransID)
- Nếu chắc chắn không có GD → CS ghi nhận chuyển LV2 kiểm tra với DEV hoặc Thanh Sơn
- SLA hẹn KH: 1-3 ngày làm việc kể từ ngày escalated

**Lưu ý chung:**
- Đảm bảo tra đúng AppID, ProviderCode, loại dịch vụ
- Hướng dẫn KH tự liên hệ NCC trước khi escalated
- Thông báo SLA rõ ràng cho KH

**Nguồn:** ZION - CS - TT - D.19 / Mục 2.1

---

### FAQ-T03: Ứng dụng CPS Telco kiểm tra điều kiện khuyến mãi nạp điện thoại

**Tình huống:** KH khiếu nại không nhận được KM nạp điện thoại lần đầu, nghi ngờ số điện thoại đã dùng trên tài khoản khác

**Quy trình:**
1. Tool cần tra cứu: CPS Telco → trường search TOPUP (AppID 61)
2. Truy cập CPS Telco → chọn TOPUP → "CS" → "Search Order"
3. Chọn Loại ID là **"Phone Number"** (bước quan trọng)
4. Nhập số điện thoại KH đã nạp tiền
5. Chọn khung thời gian rộng (từ khi bắt đầu chương trình KM)
6. Nhấn "Search"

**Phân tích kết quả:**
- Có GD thành công (Return Code = 1) với số điện thoại này → Tư vấn KH: "Dựa trên kiểm tra của em, số điện thoại này đã từng được nạp tiền thành công trước đó trên tài khoản Zalopay khác, nên không đủ điều kiện nhận khuyến mãi lần đầu." (Không cung cấp UserID của người khác)
- Không có GD thành công trước đó → Xử lý theo quy trình kiểm tra Khuyến mãi

**Lưu ý:**
- Chương trình KM nạp ĐT thường áp dụng theo số điện thoại, không phải theo UserID
- Một số điện thoại chỉ được áp dụng KM lần đầu một lần duy nhất, kể cả trên các tài khoản Zalopay khác nhau
- Chú ý định dạng số điện thoại (có/không có số 0 ở đầu)

**Nguồn:** ZION - CS - TT - D.18 / Mục 2.1.2 & D.19 / Q&A Câu 3

---

### FAQ-B01: Quy trình kiểm tra giao dịch Billing (hóa đơn điện, nước, internet, vay tiêu dùng...)

**Bước kiểm tra trước khi vào tool CPS Billing:**
1. Kiểm tra trạng thái giao dịch trên tool CXM_TPE - Thông tin giao dịch trước
2. Nếu GD trên TPE **thất bại**: CS kiểm tra mã lỗi và tư vấn HXL tương ứng. Kiểm tra GD có log refund không:
   - Có log refund: CS tư vấn GD đã được hoàn tiền
   - Không có log refund: CS báo GD chưa trừ tiền nhờ KH kiểm tra lại
3. Nếu GD trên TPE **thành công**: Kiểm tra GD có log refund không
   - Có log refund: CS tư vấn GD thất bại và đã được hoàn tiền
   - Không có log refund: Truy cập tool CPS Billing để kiểm tra tiếp

**Link tool CPS Billing:** https://zlp-bill-cstool.zalopay.vn/login
**Đăng nhập:** Tài khoản email công ty (domain@vng.com.vn) → Login with O365
**Lưu ý đăng nhập:** Tool yêu cầu kết nối OpenVPN. Nếu lỗi → kiểm tra OpenVPN trước.

**Thao tác tra cứu CPS Billing:**
- Bước 1: Nhấn "OPERATION" → chọn "Search Log"
- Bước 2: Chọn "Loại ID" phù hợp và nhập thông tin tại "ID Search":
  - OrderID = Mã đơn hàng = AppTransID trên tool TPE (phổ biến)
  - ZpTransID = Mã giao dịch - TransID trên tool TPE (phổ biến)
  - Provider TransID = Mã nhà cung cấp (ít dùng)
  - ZalopayID = UserID của khách hàng
  - Customer Code = Mã hóa đơn/Mã KH của đối tác (CS xin từ KH hoặc lấy từ cột Embed data trên tool TPE)
- Bước 3: Nhấn "Search"
- Bước 4: Đọc kết quả tại cột "Return Code" và "TPE Return Code"

**Danh sách AppID cần tra CPS Billing:** Bao gồm các dịch vụ hóa đơn trong miniapp của Zalopay như Điện, Nước, Hóa đơn khoản vay, Internet, Truyền hình...
Ví dụ AppID: 17, 18, 20, 372, 417, 429, 634, 641, 651, 671, 672, 767, 797, 821, 889, 890, 892, 898, 1023, 1057, 1059, 1080, 1109, 1110, 1200, 1403, 1452, 1494, 1506, 1598, 1645, 1650, 1719, 1720, 1820, 1889, 2188, 2437, 3036, 3162, 3267, 3340, 3772, 3869, 4059, 4229, 4276, 4407, 4467... (còn update thêm)

**Phân biệt "Đối tác trong" và "Đối tác ngoài":**
- AppID "Đối tác ngoài" (KH thanh toán trên app/website đối tác, chọn thanh toán bằng Zalopay): Không cần tra CPS Billing, chỉ căn cứ trạng thái tool TPE
- AppID "Đối tác trong" (KH thanh toán qua Miniapp trong app Zalopay): Cần tra thêm CPS Billing sau khi TPE thành công
- Cách phân biệt qua AppTransID: Đối tác ngoài thường có dấu gạch nối (250715-00049678) hoặc format lạ; Đối tác trong có format giống TransID trên TPE (25071500049678)

**Lưu ý quan trọng:** Chỉ khi GD trên TPE thành công, tool CPS Billing mới có thông tin GD.

**Nguồn:** ZION - CS - TT - D.18 / Mục 2.2

---

### FAQ-B02: Xử lý theo Return Code trên CPS Billing

**Return Code = 1 (Đối tác đã cung cấp dịch vụ / gạch nợ):**
- KH khiếu nại chưa nhận dịch vụ → CS xác minh:
  1. Kiểm tra mã khách hàng (CustomerCode) đúng cú pháp chưa
  2. Hướng dẫn KH liên hệ trực tiếp NCC kiểm tra tình trạng gạch nợ
  3. Thời gian NCC gạch nợ tối đa T+1 ngày làm việc
  4. Nếu KH đã kiểm tra NCC & chưa rõ hoặc không đồng ý → Ghi nhận LV2 check với đối tác

- **Đặc biệt - Internet Viettel (AppID 1494):**
  - Bước 1: Xác minh cú pháp mã KH đúng định dạng xxx_gftth_yyy
    - Sai cú pháp → Tư vấn KH thanh toán nhầm, không hỗ trợ hoàn tiền → KH thanh toán lại mã mới → Đóng case
    - Đúng cú pháp → Qua bước 2
  - Bước 2: Thu thập đầy đủ Họ tên chủ hợp đồng + Địa chỉ sử dụng
  - Bước 3: So sánh thông tin KH cung cấp và trên tool CPS Billing:
    - Khác nhau → Tư vấn KH thanh toán nhầm, không hoàn tiền, KH tự thao tác lại
    - Trùng nhau → CS hướng dẫn KH liên hệ Viettel hotline 18008119 (phím 2) kiểm tra. Nếu KH không đồng ý liên hệ → CS ghi nhận, hẹn 1-3 ngày LV → chuyển LV2 liên hệ Viettel kiểm tra
- SLA: 1-3 ngày làm việc kể từ ngày escalated

**Return Code khác 1 (Lỗi/chưa gạch nợ):**
- Mã lỗi -401: GD auto refund → Kiểm tra TPE đã có trạng thái hoàn tiền chưa. Nếu chưa → Chuyển LV2
- Mã lỗi -402: GD manual refund → Kiểm tra TPE, nếu chưa → Chuyển LV2
- Mã lỗi -400: GD đang xử lý → Xem ProviderCode, xử lý theo bảng đối chiếu hoặc chuyển LV2

**Script tư vấn KH khi Return Code khác 1 (hầu hết đối tác):**
> "Em rất xin lỗi vì sự bất tiện mà anh/chị đang gặp phải. Hiện tại, giao dịch anh/chị phản ánh chưa thành công và đang được xử lý trên hệ thống. Trong vòng 1-3 ngày làm việc, bên em sẽ xử lý hoàn tất và cung cấp kết quả của giao dịch này đến anh/chị. Nếu giao dịch thành công, hoá đơn của anh/chị sẽ được nhà cung cấp ghi nhận gạch nợ. Nếu giao dịch không thành công, số tiền sẽ được hoàn về nguồn tiền mà mình đã sử dụng để thanh toán. Em rất mong anh/chị có thể thông cảm và đợi kết quả giúp em ạ."

**Xử lý -400 theo ProviderCode (đối tác vay tiêu dùng: Shinhan, JACCS, FECredit, Mirae, MCredit/SHBFINANCE, HomeCredit, Vietcredit, DEPTCOLLECTOR/ACS):**
- Script tư vấn: "Zalopay kiểm tra giao dịch thanh toán vay tiêu dùng của bạn đã thành công và thông tin thanh toán đã được chuyển đến nhà cung cấp. Thời gian nhà cung cấp đối soát và tiến hành gạch nợ là trong vòng 2 ngày làm việc (không tính thứ Bảy, Chủ Nhật và ngày Lễ). Bạn vui lòng kiểm tra lại tình trạng gạch nợ của hoá đơn này trong ngày [T+2LV]"
- DEV sẽ tự động update trạng thái CPS từ -400 sang mã 1 trong vòng 2-4 ngày LV → Đóng case tại LV1/OUT
- Tình huống phát sinh:
  1. Quá T+2 từ ngày GD, CPS vẫn -400, KH chưa liên hệ đối tác: CS tư vấn GD đã thành công, nhờ KH kiểm tra với đối tác, sau đó chuyển LV2 check DEV
  2. Quá T+2, KH đã liên hệ đối tác, chưa gạch nợ (CPS mã 1 hoặc -400): Ghi nhận chuyển LV2 mail đối tác kiểm tra
  3. GD -400, KH liên hệ ngày T+1 báo cận hạn thanh toán: CS có thể ghi nhận nhờ LV2 mail push đối tác. Vẫn nhắc KH thanh toán trước ngày đến hạn tối thiểu 2 ngày LV để tránh phí trễ hạn

**Xử lý -400 theo ProviderCode (IMEDIA - Lotte Finance, AppID 3162):**
- Nếu giá trị GD <22k: GD không thành công do chưa đạt số tiền tối thiểu → Thông báo KH và hỗ trợ hoàn tiền (3-5 ngày LV). KH có thể thanh toán lại với số tiền >22k
- Nếu giá trị GD >22k: Tư vấn theo script tiêu chuẩn, hẹn 1 ngày LV

**Không có giao dịch trên CPS Billing:**
- Xác minh thông tin tra cứu: AppID, CustomerCode, OrderID
- CS báo KH: "Zalopay đã chuyển thông tin tới NCC kiểm tra, kết quả sẽ phản hồi sau 1-3 ngày làm việc."
- LV2 tiếp nhận → Tạo Jira Dev hoặc mail NCC (Internet Viettel: check Thanh Sơn - HienLTT2)
- Cam kết phương án: Nếu NCC xác nhận thành công → dịch vụ sẽ được cập nhật. Nếu không → Zalopay hoàn tiền cho KH
- SLA: 1-3 ngày làm việc kể từ ngày escalated

**Nguồn:** ZION - CS - TT - D.19 / Mục 2.2

---

### FAQ-B03: Ứng dụng CPS Billing kiểm tra điều kiện khuyến mãi hóa đơn

**Tình huống:** KH khiếu nại không nhận KM hóa đơn điện/nước/internet lần đầu

**Quy trình:**
1. Tool cần tra cứu: CPS Billing (hóa đơn thuộc nhóm Billing)
2. Truy cập CPS Billing → "OPERATION" → "Search Log"
3. Tìm kiếm theo **Customer Code** (mã KH/mã hóa đơn) để kiểm tra xem trước đây đã có GD thành công với mã này chưa

**Phân tích kết quả:**
- Có GD thành công trước đó (Return Code = 1): Tư vấn KH "Dựa trên kiểm tra của em, mã khách hàng này đã từng được thanh toán thành công trước đó (có thể là trên tài khoản Zalopay khác), nên không đủ điều kiện nhận khuyến mãi lần đầu."
- Không có GD thành công trước đó: Kiểm tra các điều kiện KM khác (thời gian áp dụng, hạn mức KM...) → nếu không tìm được nguyên nhân → chuyển LV2 kiểm tra với đội KM

**Lưu ý quan trọng:**
- Chương trình KM thường áp dụng theo Customer Code, không phải theo UserID
- Một Customer Code chỉ được áp dụng KM lần đầu một lần duy nhất, kể cả trên các tài khoản Zalopay khác nhau
- Kiểm tra đúng cú pháp Customer Code (đặc biệt Internet Viettel: xxx_gftth_yyy)

**Nguồn:** ZION - CS - TT - D.18 / Mục 2.2.2 & D.19 / Q&A Câu 2

---

### FAQ-B04: Script mẫu theo từng đối tác (Return Code -400 / Đang xử lý)

**Đối tác nước (HAUGIANGWATER, VINHLONGWATER, HaNoiWater, NamDinhWater, BTWater, HueWater, GLWater, TDWATER, BACNINHWATER, CANTHO, TRUNGANWATER, NhaBeProvider, các Provider kết nối trực tiếp dạng tên_khu_vực_Water):**
- Bộ phận: OP Zalopay | Hướng xử lý: Đóng case tại LV1/OUT
- Script: Tư vấn theo mẫu chuẩn, hẹn 2 ngày làm việc

**Đối tác điện (EVN_HCM, EVN_CPC, EVN_NPC, EVN_HN, EVN_SPC, EVNGateway, EVNGatewayV2, EVNGatewayV3, IMEDIA EVN, IMEDIA_ELECTRIC):**
- Bộ phận: OP Zalopay | Hướng xử lý: Đóng case tại LV1/OUT
- Script: Tư vấn theo mẫu chuẩn, hẹn 2 ngày làm việc

**SCTV:**
- GD đã được gạch nợ thành công nhưng app hiển thị "Đang xử lý"
- Tư vấn: GD đã thành công, anh/chị liên hệ SCTV (19001878) kiểm tra tình trạng gạch nợ. Nếu KH gay gắt → chuyển LV2

**Đối tác kết nối qua Merchant (VTVC, CardStore, KPLUSGateway, VNEdu, SSC, JETPAY/Misa, Yschool/BMC, QUANGICH, Savista, Htvc):**
- Bộ phận: Merchant | Hướng xử lý: Chuyển LV2
- Script: "Giao dịch của anh/chị đã thanh toán thành công số tiền .... Em sẽ báo nhà cung cấp kiểm tra lại giao dịch này. Anh/chị vui lòng kiểm tra tài khoản sau 1-3 ngày làm việc. Nếu có vấn đề phát sinh, em sẽ gọi lại trong thời gian trên."

**VINATTI:**
- Bộ phận: Merchant | Hướng xử lý: Đóng case tại LV1/OUT
- MC đối soát T+1 ngày làm việc (CS hẹn KH T+2)

**Đối tác kết nối qua Thanh Sơn (VNPAY_EVN_NPC, Viettel, VIETTELPRE, VNPAY, Payoo):**
- Bộ phận: Thanh Sơn | Hướng xử lý: Đóng case tại LV1/OUT
- Script: Tư vấn theo mẫu chuẩn, hẹn 2 ngày làm việc

**HomeCredit - Thanh toán trùng 2 lần / KH muốn hủy 1 GD:**
- Tư vấn: GD đã thành công và Zalopay đã chuyển tiền cho Homecredit, anh/chị liên hệ Homecredit 1900633633 để đối tác hướng dẫn hủy GD
- Nếu KH gay gắt không đồng ý → chuyển LV2 check với đối tác

**Nguồn:** ZION - CS - TT - D.19 / Bảng đối chiếu xử lý -400 theo Provider Code

---

## PHẦN 8: DỮ LIỆU GIAO DỊCH MẪU — TRA CỨU THEO ORDERID

> Khi CS cung cấp mã OrderID, tra cứu bảng dưới để xác định trạng thái và hướng xử lý phù hợp.
> **Return Code CPS = 1** → Đối tác đã cung cấp dịch vụ thành công | **Khác 1** → Lỗi từ đối tác

### TELCO — Giao dịch nạp ĐT, mua Data, trả sau, thẻ Game/App

| TransID | Thời gian | SĐT KH | Loại dịch vụ | Nhà mạng | Số ĐT nạp | Số tiền | TPE | Refund | CPS |
|---------|-----------|--------|--------------|----------|-----------|---------|-----|--------|-----|
| 260614001775955 | 14/06/2024 09:15 | 0901234567 | Nạp ĐT (Topup) | Viettel | 0901234567 | 100,000 | Thành công | Không | 1 |
| 260614001781429 | 16/06/2024 10:22 | 0912345678 | Mua Data/Combo | Mobifone | 0912345678 | 150,000 | Thành công | Không | 1 |
| 260614001781338 | 16/06/2024 11:05 | 0923456789 | Nạp ĐT (Topup) | Vinaphone | 0923456789 | 50,000 | Thất bại | Có | -53 |
| 260614000016124 | 15/06/2024 13:30 | 0934567890 | Nạp ĐT (Topup) | Viettel | 0934567891 | 200,000 | Thành công | Không | 1 |
| 260614000012073 | 14/06/2024 14:45 | 0945678901 | Mua thẻ Data | Vietnamobile | 0945678901 | 30,000 | Thất bại | Không | -400 |
| 260614000016027 | 14/06/2024 15:00 | 0956789012 | Trả sau (Postpaid) | Viettel | 0956789012 | 500,000 | Thành công | Không | 1 |
| 260614000008006 | 13/06/2024 16:20 | 0967890123 | Mua thẻ Google Play | N/A | N/A | 100,000 | Thất bại | Có | -401 |
| 260614000008004 | 16/06/2024 17:10 | 0978901234 | Mua Data/Combo | Mobifone | 0978901234 | 10,000 | Đang xử lý | Không | -400 |

**Hướng xử lý theo trạng thái Telco:**
- TPE Thành công + Không refund + CPS=1 → GD thành công, tư vấn KH kiểm tra lại thiết bị/nhà mạng
- TPE Thất bại + Có refund → Tiền đã hoàn, tư vấn KH kiểm tra số dư ví
- TPE Thành công + Không refund + CPS≠1 → Đang tra soát với đối tác, hẹn KH T+1
- TPE Đang xử lý + Quá 30 phút → Escalate lên team kỹ thuật

---

### BILLING — Giao dịch thanh toán hóa đơn điện/nước/internet/truyền hình

| TransID | Thời gian | SĐT KH | Loại hóa đơn | Nhà cung cấp | Mã KH | Số tiền | TPE | Refund | CPS |
|---------|-----------|--------|--------------|-------------|-------|---------|-----|--------|-----|
| 260615001880886 | 14/06/2024 08:00 | 0901234567 | Internet | Viettel (1494) | abc_gftth_001 | 250,000 | Thành công | Không | 1 |
| 260615001879237 | 15/06/2024 09:30 | 0912345678 | Điện | EVN HCMC | PE0123456 | 450,000 | Thành công | Không | 1 |
| 260615001886455 | 14/06/2024 10:15 | 0923456789 | Internet | Viettel (1494) | xyz_gftth | 350,000 | Thành công | Không | 1 |
| 260615001882842 | 16/06/2024 11:00 | 0934567890 | Nước | Sawaco | SW789012 | 85,000 | Thất bại | Có | -401 |
| 260615001886259 | 16/06/2024 12:30 | 0945678901 | Truyền hình | SCTV | SCTV456789 | 120,000 | Thất bại | Không | -402 |
| 260615001882870 | 13/06/2024 13:45 | 0956789012 | Internet | FPT | FPT123456 | 200,000 | Thành công | Không | 1 |
| 260615001882842 | 15/06/2024 15:00 | 0967890123 | Điện | EVN Hà Nội | HN0987654 | 320,000 | Thất bại | Không | -400 |
| 260615001884257 | 14/06/2024 16:30 | 0978901234 | Internet | Viettel (1494) | def_gftth_002 | 250,000 | Thành công | Không | 1 |

**Hướng xử lý theo trạng thái Billing:**
- TPE Thành công + CPS=1 + Thành công → Hóa đơn đã được gạch nợ, tư vấn KH kiểm tra với NCC
- TPE Thành công + CPS=1 + Lỗi → Kiểm tra CustomerCode, nếu sai cú pháp → không hoàn, hướng dẫn KH nhập lại
- TPE Thành công + Đang chờ gạch nợ → NCC đang xử lý, hẹn T+1 và theo dõi
- TPE Thất bại + Có refund → Tiền đã hoàn tự động, tư vấn KH kiểm tra số dư
- TPE Thất bại + Không refund + CPS=-402 → Manual refund, chuyển LV2 xử lý
- TPE Thất bại + Không refund + CPS=-400 → Đang tra soát, hẹn T+2
