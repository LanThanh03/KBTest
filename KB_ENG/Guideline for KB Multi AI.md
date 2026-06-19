## **MỤC ĐÍCH:** 

Chuyển đổi toàn bộ các định dạng tài liệu hiện có (Excel, PowerPoint, Hình ảnh...) về định dạng **văn bản** để tối ưu hóa khả năng đọc hiểu và trích xuất thông tin của hệ thống AI.

## 

## **CHƯƠNG 1: QUY CHUẨN ĐỊNH DẠNG VĂN BẢN** 

***Mục đích:** Chương này quy định cách định dạng các thành phần văn bản nhỏ nhằm giúp AI phân biệt rõ ràng giữa **Nội dung mô tả** và các **Đối tượng cụ thể** (Tên phòng ban, Mã số, Tên hồ sơ) trong các văn bản hành chính, quy trình vận hành và hợp đồng.*

### **1.1. Định dạng Thành phần Giao diện & Hành động**

**Nguyên tắc chung:** Để AI trích xuất chính xác cấu trúc *"Ai \- Làm gì \- Với cái gì"* trong mọi loại văn bản, các thành phần mang tính định danh hoặc quyết định phải được làm nổi bật bằng **In đậm (Bold)**.

**Phạm vi áp dụng:** áp dụng cho toàn bộ các văn bản nội bộ, quy trình, hướng dẫn và báo cáo được nạp vào hệ thống Knowledge Base.

**Các nhóm đối tượng In đậm:**

* **Nhóm Chủ thể (Actors \- Ai làm?):**  
  * Tên các Phòng ban, Bộ phận, Chức danh, Nhóm làm việc hoặc Hệ thống chịu trách nhiệm thực hiện.  
  * *Ví dụ:* **Kế toán**, **Ban Giám đốc**, **IT Helpdesk**, **Hệ thống AI**, **Khách hàng**.  
* **Nhóm Hành động/Trạng thái (Làm gì/Ra sao?):**  
  * Các động từ chỉ hành động quyết định, chốt chặn quy trình hoặc trạng thái cuối cùng.  
  * *Ví dụ:* **Phê duyệt**, **Từ chối**, **Đã hoàn thành**, **Đang treo**, **Xác nhận**, **Gửi yêu cầu**.  
* **Nhóm Đối tượng tác động (Cái gì?):**  
  * Tên các văn bản cụ thể, biểu mẫu, công cụ, nút bấm hoặc màn hình phần mềm.  
  * *Ví dụ:* **Biên bản đối soát** , **Hợp đồng nguyên tắc**, nút **Lưu**, file **Báo cáo tháng**.

### 

| Trạng thái | Ví dụ minh họa | Giải thích cơ chế đọc của AI |
| :---- | :---- | :---- |
| ✅ **ĐÚNG** | Sau khi **Nhân sự** gửi **Offer Letter**, ứng viên phải bấm **Xác nhận** trong 24h. | AI trích xuất được luồng: *Nhân sự (Actor) \-\> Gửi \-\> Offer Letter (Object) \-\> Ứng viên \-\> Xác nhận (Action).* |
| ❌ **SAI** | Sau khi nhân sự gửi offer letter, ứng viên phải bấm xác nhận trong 24h. | AI hiểu đây là một câu văn xuôi bình thường, khó vẽ lại sơ đồ quy trình tự động. |

### 

### **1.2. Định dạng Mã định danh, Tên file và Dữ liệu kỹ thuật**

**Nguyên tắc:** Các dữ liệu mang tính duy nhất, mã số hoặc tên tệp tin phải được tách biệt hoàn toàn với văn bản thường để AI dễ nhận diện các thông tin quan trọng.

**Quy định:**

* Sử dụng định dạng **Quote** cho các dữ liệu này.  
  **Cách thực hiện:**  
* **Bước 1:** Ngắt dữ liệu xuống một dòng riêng biệt.  
* **Bước 2:** Bôi đen dòng thông tin  
* **Bước 3:** Trên thanh công cụ, nhấn **icon Quote**.

![][image1]

**Phạm vi áp dụng:**

* **Mã định danh (ID):** Mã nhân viên, Mã số thuế, Mã đơn hàng, Mã Voucher, Số Hợp đồng...  
* **Tên tệp tin/Đường dẫn:** Tên file đính kèm, tên thư mục lưu trữ.  
* **Dữ liệu chính xác:** Email, Số tài khoản ngân hàng, Đường link website (URL).  
  * ***Lưu ý:*** Đối với đường link, phải ghi đầy đủ (Ví dụ: https://urbox.vn) thay vì chèn [link](%20https://urbox.vn) ẩn (Hyperlink) vào văn bản.


  


### 

| Trạng thái | Ví dụ Minh họa | Giải thích cơ chế đọc của AI |
| :---- | :---- | :---- |
| ✅ **ĐÚNG** | Vui lòng gửi báo cáo vào thư mục: T:\\KeToan\\2025 | Dữ liệu được tách dòng và định dạng Quote tạo thành một khối thông tin riêng biệt, AI nhận diện chính xác đường dẫn. |
| ✅ **ĐÚNG** | Tra cứu hợp đồng số: HĐ\_URBOX\_001 | AI phân biệt được đây là mã định danh, không bị nhầm lẫn với các từ viết tắt trong câu. |
| ✅ **ĐÚNG** | Vui lòng truy cập tại: https://urbox.vn | AI đọc được link đầy đủ, không đọc được link được chèn trong chữ |
| ❌ **SAI** | Tra cứu hợp đồng số HĐ URBOX 001\. | AI có thể đọc nhầm thành 3 từ riêng biệt: "HĐ", "URBOX", "001". |

### 

### 

### **1.3. Quy tắc Viết hoa và Biến dữ liệu**

**Nguyên tắc:** Đối với các tài liệu mẫu (Template) dùng để tái sử dụng (Hợp đồng mẫu, Email mẫu, Thông báo), các vị trí cần điền thông tin thay thế phải được chuẩn hóa.

**Quy định:**

* Viết hoa toàn bộ.  
* Nối các từ bằng dấu gạch dưới `_`.  
* Không sử dụng dấu ba chấm `...` hoặc khoảng trắng để chừa chỗ.

### 

| Trạng thái | Ví dụ Minh họa | Giải thích cơ chế đọc của AI |
| :---- | :---- | :---- |
| ✅ **ĐÚNG** | Căn cứ Hợp đồng số \<SỐ\_HỢP\_ĐỒNG\> ký ngày \<NGÀY\_KÝ\>. | AI hiểu đây là các trường cần lấy dữ liệu từ hệ thống để điền vào tự động. |
| ❌ **SAI** | Căn cứ Hợp đồng số ...... ký ngày ...... | AI không biết nội dung gì cần điền vào chỗ chấm. |

**1.4. Các quy định hạn chế**

Để đảm bảo tính nhất quán khi xử lý dữ liệu đầu vào, yêu cầu các phòng ban **KHÔNG** thực hiện các định dạng sau:

1. **Không dùng màu sắc để phân loại:**  
   * Ví dụ: Không quy định "Dòng màu đỏ là nợ xấu", "Màu xanh là đã duyệt". AI chỉ đọc văn bản thuần túy, không "nhìn" thấy màu sắc.  
2. **Không dùng gạch chân cho văn bản:**  
   * *Lý do:* Gạch chân chỉ dành riêng cho **Liên kết**. Việc gạch chân văn bản thường khiến người đọc và AI nhầm lẫn là link bấm được.  
3. **Không In nghiêng:**  
   * *Lý do:* Chữ in nghiêng dễ gây lỗi nhận diện ký tự trên các tài liệu scan hoặc ảnh chụp. Chỉ dùng in nghiêng cho chú thích ngắn.  
4. **Không dùng Table/File Excel: chi tiết tại 4.2.2**  
5. **Không hình ảnh/file scan/sơ đồ quy trình**  
   * Lý do: AI xử lý văn bản không thể đọc nội dung bên trong hình ảnh/sơ đồ.  
   * Giải pháp: Phải diễn giải lại sơ đồ/hình ảnh thành lời văn (Bước 1, Bước 2...).

## 

## **CHƯƠNG 2: QUY CHUẨN CẤU TRÚC TÀI LIỆU & LƯU TRỮ**

**Mục đích:** Chương này quy định cách đặt tên, phân chia và tổ chức file tài liệu. Việc tuân thủ chương này đảm bảo AI có thể **Tìm kiếm** chính xác văn bản cần thiết và **Trích xuất** đúng ngữ cảnh mà không bị nhầm lẫn giữa các phiên bản cũ/mới.

### **2.1. Quy tắc Đặt tên Tài liệu**

**Nguyên tắc:** Tên file phải đóng vai trò là **Dữ liệu mô tả**, cung cấp đủ ngữ cảnh cho AI ngay cả khi chưa mở file.

**Công thức đặt tên tài liệu:**

\[YYYYMMDD\]\_\[MãPhòngBan\]\_\[LoạiTàiLiệu\]\_\[TênNộiDung\].docx

**Giải thích thành phần:**

1. **\[YYYYMMDD\]:** Ngày ban hành/cập nhật (Ví dụ: 20251225). Giúp AI luôn lấy được thông tin mới nhất.  
2. **\[MãPhòngBan\]:** Viết tắt in hoa

**Quy định mã phòng ban:**

| Tên phòng ban | Mã phòng ban |
| :---- | :---- |
| Partnership | PRT |
| Nhân sự | HR |
| Truyền thông nội bộ | IC |
| Kinh doanh | BD |
| Customer Service | CS |

3. **\[LoạiTàiLiệu\]:** Quy định loại tài liệu:

| Tên loại tài liệu | Ý nghĩa |
| :---- | :---- |
| QuyTrinh | Dùng cho các quy trình vận hành (SOP), luồng phối hợp, sơ đồ các bước (Ví dụ: Quy trình Onboard, Quy trình API). |
| ChinhSach | Dùng cho các quy định, chính sách phúc lợi, điều khoản hợp tác (Ví dụ: Chính sách Partnership, Chính sách Lương thưởng). |
| HDSD | Dành cho các tài liệu viết hướng dẫn sử dụng chức năng/phần mềm, hướng dẫn follow theo bước làm nào đó |
| BaoCao | Dùng cho các file tổng kết số liệu, báo cáo tháng/quý (Ví dụ: Báo cáo Doanh thu, Báo cáo Vận hành). |
| BieuMau | Dùng cho các file Template mẫu, form điền thông tin, biểu mẫu xin nghỉ phép/thanh toán. |
| ThongBao | Dùng cho các văn bản thông báo nội bộ, thông báo nghỉ lễ. |
| DanhSach | Danh sách về 1 dữ liệu/thông tin cụ thể: danh sách Merchant, danh sách các điểm chấp nhận thanh toán, danh sách chương trình khuyến mãi,... |
| DuAn | Dùng cho các tài liệu mô tả yêu cầu, phạm vi, kế hoạch và thông tin chi tiết của một dự án cụ thể |
| GioiThieu | Dùng cho các tài liệu mang tính chất giới thiệu, quảng bá thông tin về công ty, sản phẩm hoặc dịch vụ |
| DaoTao | Dùng cho các tài liệu giáo trình, bài giảng, training nội bộ nhằm nâng cao kỹ năng hoặc kiến thức chuyên môn. (Ví dụ: Đào tạo kỹ năng bán hàng, Tài liệu Onboarding văn hóa,...) |

4. **\[TênNộiDung\]:** Mô tả ngắn gọn, **Tiếng Việt không dấu**, nối bằng gạch dưới `_`.

**Ví dụ:**

| Tên file cũ | Tên file mới (Đề xuất) |
| :---- | :---- |
| QUY TRÌNH API \- MERCHANT.docx | 20251223\_PRT\_Quy\_trinh\_API\_Merchant.docx |
| \[Tag Hiển Thị\] Danh sách Tag.xlsx | 20251223\_PRT\_DanhSach\_Danh\_sach\_tag.docx |

### **2.2. Quy tắc Phân chia Nội dung**

**Nguyên tắc "Một Chủ đề \- Một File":** AI hoạt động hiệu quả nhất với các file văn bản ngắn gọn, tập trung vào một nội dung duy nhất.

**Quy định:**

* Không gộp nhiều quy trình vào 1 file lớn.  
* *Ví dụ:* Tách QuyTrinh\_TongHop.docx thành QuyTrinh\_A.docx, QuyTrinh\_B.docx.  
* Khuyến khích mỗi file văn bản có độ dài **dưới 10 trang A4**.

## 

## **CHƯƠNG 3: QUY CHUẨN VIẾT QUY TRÌNH VẬN HÀNH**

**Mục đích:** Chương này quy định cách diễn giải các bước thực hiện công việc và các điểm rẽ nhánh. Mục tiêu là giúp AI tái hiện lại được sơ đồ luồng chính xác từ văn bản Word mà không cần nhìn hình ảnh.

**Quy định:**

1. ***Công thức:*** **\[Bước X\]: Nội dung bước.**  
2. **Tách ý:** Nếu một bước có quá nhiều thao tác nhỏ, hãy dùng gạch đầu dòng (Bullet points) cho các thao tác phụ.

| Cách viết CŨ | Cách viết MỚI  |
| :---- | :---- |
| Sau khi nhận được yêu cầu thì nhân viên kiểm tra thông tin trên hệ thống xem có đúng không rồi mới bấm duyệt, nếu sai thì trả lại. | **Bước 1:** Nhân viên **Kiểm tra** thông tin yêu cầu trên hệ thống. **Bước 2:** Xử lý kết quả kiểm tra: \- Nếu đúng: Bấm nút **Duyệt**. \- Nếu sai: Bấm nút **Trả lại**. |

### 

### **3.2. Quy tắc "Nếu \- Thì"**

**Vấn đề:** Các quy trình thường chứa các điều kiện rẽ nhánh (Ví dụ: Duyệt hay Từ chối). Nếu viết liền mạch, AI thường bỏ sót các trường hợp ngoại lệ.

**Quy định:**

Sử dụng cấu trúc phân cấp rõ ràng cho các điểm ra quyết định. Không dùng các từ nối mơ hồ như "tùy trường hợp", "linh động xử lý".

**Mẫu trình bày:**

* **Bước X:** Kiểm tra điều kiện \[A\].  
  * **Trường hợp 1 (Đạt):** Nếu \[A\] đúng thì Thực hiện \[Hành động 1\].  
  * **Trường hợp 2 (Không đạt):** Nếu \[A\] sai thì Thực hiện \[Hành động 2\].

**Ví dụ Minh họa (Quy trình Hoàn Voucher):**

**Bước 3:** Operation kiểm tra lý do hoàn tiền.

* **TH1:** Nếu lỗi do hệ thống UrBox thì UrBox **Chấp nhận** hoàn tiền 100%.  
* **TH2:** Nếu lỗi do khách hàng (User) thì UrBox **Từ chối** hoàn tiền và gửi email thông báo.

### **3.3. Quy tắc Tham chiếu & Liên kết**

**Vấn đề:** AI xử lý văn bản theo từng đoạn cắt nhỏ. Các tham chiếu tắt như *"như đã nói ở trên"* hoặc *"xem mục 5"* sẽ trở nên vô nghĩa nếu "mục 5" nằm ở một file khác hoặc đoạn khác mà AI không đọc tới.

**Quy định:**

1. Không viết *"Như bước trên"*, *"Theo quy định cũ"*.  
2. **Tham chiếu đầy đủ:** Phải ghi rõ Tên văn bản hoặc Tên mục cần xem.  
   * *Mẫu:* "Xem chi tiết tại \[Tên Mục\] trong tài liệu \[Tên File\]": link

**Bảng so sánh:**

| Cách viết CŨ | Cách viết MỚI |
| :---- | :---- |
| Xử lý vi phạm theo quy định của công ty. | Xử lý vi phạm theo **Quy định Kỷ luật Lao động 2025**. |
| Nếu gặp lỗi này, thực hiện như mục 4\. | Nếu gặp lỗi này, thực hiện quy trình **Báo cáo sự cố (Mục 4\)**. |

## 

## 

## **CHƯƠNG 4: CÁCH TRÌNH BÀY NỘI DUNG**

**Yêu cầu:** Mọi file Excel/CSV khi chuyển đổi sang văn bản (Word/Text) cần theo cấu trúc **4 PHẦN** dưới đây để đảm bảo cung cấp đủ ngữ cảnh phân tích cho hệ thống AI.

### **4.1. Đối với tài liệu Excel (xlsx, csv)**

#### **4.1.1 Cấu trúc Tổng thể**

Tài liệu chuyển đổi phải bao gồm đầy đủ 4 mục lớn theo thứ tự:

* **A. Tài liệu gốc:** Dán link tài liệu gốc khi chưa chuyển đổi vào đây   
* **B. Summary Overview:** Tóm tắt mục đích và nội dung chính của danh sách.  
* **C. Key Metrics:** Các thống kê cơ bản (Tổng số dòng, Các nhóm phân loại chính).  
* **D. Insights:** Các nhận xét về chất lượng dữ liệu, tính nhất quán hoặc các điểm bất thường.   
* **E. Structured Output:** Dữ liệu chi tiết được trình bày theo dạng khối.

#### **4.1.2 Quy định chi tiết từng mục**

**A. Tài liệu gốc** 

**B. Summary Overview**

* Mô tả ngắn gọn (3-5 dòng) về nội dung của file.  
* *Ví dụ:* "Tài liệu này cung cấp danh sách các thẻ (tags) E-voucher, phân loại theo nhóm ngành hàng để hiển thị trên App UrBox."

**C. Key Metrics**

* Liệt kê các số liệu thống kê quan trọng để AI nắm quy mô dữ liệu. Liệt kê càng nhiều & càng đầy đủ các số liệu có trong file sheet càng giúp cho AI có đầy đủ thông tin hơn để trả lời  
* *Ví dụ:*  
  * Tổng số dòng: 31 thẻ.  
  * Phân phối: 20 thẻ E-voucher, 4 thẻ Quà vật lý.

**D. Insights**

* Ghi chú các điểm đặc biệt cần lưu ý về dữ liệu (nếu có).  
* *Ví dụ:* "Lưu ý: Các Merchant có mã bắt đầu bằng "OFF\_" là các đơn vị đang tạm ngưng hợp tác nhưng vẫn lưu record để đối soát. \* Dữ liệu cột "Phí dịch vụ" của nhóm Retail đang được áp dụng theo biểu phí cũ từ năm 2024.”

**E. Structured Output**

* Đây là phần chứa thông tin đuợc viết theo các quy tắc của guideline.  
* **Quy tắc:** Mỗi dòng Excel chuyển thành một khối, ngăn cách bằng `—`  
* Nếu ô dữ liệu gốc bị trống, bắt buộc phải ghi là **"N/A"**. Không để dòng trắng hoặc bỏ qua dòng đó.  
* **Cú pháp:** Tên cột: Giá trị của cột

Ví dụ tài liệu viết mẫu: [20251225\_PRT\_DanhSach\_Danh\_sach\_MC\_final](https://docs.google.com/document/d/1nYMf6nWmP7qtBSCT3iI3BMn0mIsNw114ZeTOZUMPKVI/edit?usp=sharing)

#### **4.1.3. Quy định Tách file Danh sách theo Nhóm**

**Mục đích:** Đối với các file dạng DanhSach” người dùng có nhu cầu tra cứu danh sách (Ví dụ: "Danh sách Thương hiệu Tier 1", "Danh sách Chiến dịch Tháng 12")

**Giải pháp:** Tách các nhóm dữ liệu quan trọng ra thành file văn bản riêng biệt, vẫn tuân thủ cấu trúc 4 phần (A-B-C-D).

**Quy định thực hiện:**

1. **Quy tắc tách file:** Mỗi nhóm phân loại quan trọng (Tier 1, Tier 2, Ngành hàng F\&B...) nên được tách thành 1 file riêng.  
2. **Cấu trúc nội dung:**  
   * **Phần A, B, C, D:** Viết tóm tắt, số liệu và insight như bình thường (để AI hiểu ngữ cảnh danh sách này là gì).  
   * **Phần E (Structured Output):**  
     * Chỉ liệt kê **Tên định danh**, loại bỏ toàn bộ các cột thông tin phụ.

### **4.2. Đối với tài liệu văn bản (Word, Docs)**

#### **4.2.1 Cấu trúc Tổng thể**

* **A. Tài liệu gốc**  
* **B. Summary Overview:** Tổng quan mục đích văn bản.  
* **C. Key Points:** Các ý quan trọng nhất cần ghi nhớ.  
* **D. Deep Summary:** Phân tích sâu về bối cảnh, số liệu, rủi ro.  
* **E.  Structured Output:** Nội dung chi tiết của văn bản được trình bày lại cho dễ đọc.

#### **4.2.2 Quy định chi tiết từng mục**

**A. Tài liệu gốc**

**B. Summary Overview**

* Viết 1 đoạn văn (khoảng 3-5 câu) tóm tắt văn bản này nói về cái gì, hiệu lực khi nào và dành cho ai.  
* *Mục đích:* Giúp AI (và người đọc) nắm bắt nội dung trong 5 giây.

**C. Key Points**

* Liệt kê từ 5-10 gạch đầu dòng các thông tin cốt lõi.  
* Tập trung vào: Hiệu lực, Phạm vi áp dụng, Các con số quan trọng, Trách nhiệm chính.

**D. Deep Summary** Đây là phần quan trọng để AI "hiểu sâu" vấn đề. Cần chia nhỏ thành các mục:

* **Bối cảnh:** Tại sao ban hành tài liệu này?  
* **Nội dung cốt lõi:** Diễn giải chi tiết các điều khoản.  
* **Dữ liệu đáng chú ý:** Liệt kê các con số, tỷ lệ % (Ví dụ: *OT tối đa 40h/tháng, BHXH 10.5%*).  
* **Rủi ro / Lưu ý:** Các điểm cần cảnh báo.

**E. Structured Output**

* Đây là nội dung gốc của tài liệu, nhưng được trình bày lại có cấu trúc để tối ưu cho AI.

**—**

**Yêu cầu chung:**

* Sử dụng Heading rõ ràng.  
* Sử dụng Bullet points cho các danh sách.  
* Bôi đậm các thực thể quan trọng (Theo như Chương 1).

**Quy tắc về Từ viết tắt:**

* Đối với các từ viết tắt chuyên ngành hoặc nội bộ (Ví dụ: THQLVT, LCB, OT...), ở lần xuất hiện đầu tiên trong văn bản, bắt buộc phải viết đầy đủ kèm từ viết tắt trong ngoặc đơn.  
* *Ví dụ:* "Tiền lương bao gồm Thưởng hiệu quả làm việc tháng (THQLVT) và Lương cơ bản (LCB)."

**QUY ĐỊNH VỀ BẢNG BIỂU:**

* **Nguyên tắc:** không dùng bảng để trình bày dữ liệu trong Word.  
* **Phương pháp chuyển đổi:** Đối với các bảng dữ liệu có nhiều dòng/cột, yêu cầu chuyển đổi sang dạng **Danh sách liệt kê** như nguyên tắc xử lý file Excel (tại Mục 4.1).  
* **Cú pháp:** Tên cột: Giá trị của cột  
* **Ví dụ Minh họa:**

**Cũ:**

| Họ và tên | Email | SĐT |
| :---- | ----- | ----- |
| Nguyễn Đức Ninh | [ninh.nd@urbox.vn](mailto:ninh.nd@urbox.vn) | 0906009618 |
| Trương Hải Nam | [nam.th@urbox.vn](mailto:nam.th@urbox.vn) | 0934445619 |
| Phạm Hồng Hạnh | [hanh.ph@urbox.vn](mailto:hanh.ph@urbox.vn) | 0393309830 |

**Mới:**

Họ và tên: Nguyễn Đức Ninh

Email: ninh.nd@urbox.vn

SĐT: 0906009618

—

Họ và tên: Trương Hải Nam

Email: nam.th@urbox.vn

SĐT: 0934445619

\---

Họ và tên: Phạm Hồng Hạnh

Email: hanh.ph@urbox.vn

SĐT: 0393309830

\---

**Ví dụ:** [20251016\_HR\_QuyTrinh\_Hoi\_nhap\_nhan\_vien\_moi](https://docs.google.com/document/d/1jX0IMrFulfrosTrX9sZAARjcAMwpDiae3IpC93mrc4w/edit?usp=sharing)

[image1]: <data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAdMAAAA+CAYAAABwU/FFAAAZX0lEQVR4Xu2dd5QUxb7Hef+/e84714RPvZhFUYKKmAUFFQQEgSUjK0FBWFZAEBV2CYuggESVS5K8IPD0SliRtIgoiAS9pvdAwZxBMAGu9eZba/VW/7p7prtmumd25/c95wszVdVV1d1T/ekK3VutrKxM6D5+/Lg4ceKE+PPPPwWLFZU+PPAZDWJlqfi3kHnic1IucBGMhCk7q+lfAFGYxYpa3FhZSvxbyDzxObFLsdIVpn/88Yf4/fffuUfKSou4sbKU+LeQeeJzYhc4CV6CmzaYIuDkyZPi119/pduwWJGIG2sahBvnfXuEKF4kxPSnhRg/RoiiwpgLInJheZkoG3VAXWJ14t9C5onPiVPgJbipgFoNHxRMf/nlF5qexYpE3Fgj1gfvC9GgthD/+R+Z5VidPt6wmdaWlWZx+3QKvFQwhSVMEYDx359//pmmZ7EiETfWCIUeaSaC9C//Vu/S8jqyMkbcPp0CL8FNBVQLpliddOzYMZqexYpE3FgjFIZTFbyq/02IoQ8J8dTY9A3zouwh+eV1UfVCHVkZI26fToGX4KYFU9UrReDRo0dpehYrEnFjjVCYn1TQAkgzRQCqqhfqyMoYcft0CrxUj5KCoxZMsTKJYcpKl7ixRqhpkyqghV5hpgh1UfXCoiRWxojbp1PgJbhpgynoisCffvqJpq9UeuGFlaJdu47yf1blEjfWCIWhVQUtfM4UjRudmfVicft0EXgJbqqhXhtMjxw5QtP7UsHIMaLhrXc4nNOhi5g4cUpkC5sAUpSL/8PWt99+J8aMecIqk3rYsOF0k5QK+T889FEabClRfLIa9PAj4pFHHqfBxuLGGqEwV6mghc+ZokytFyu09nngwMfyWtWyVTvRsWNXMWHC0zEOJdep27fvHfFA3zzHNTmRsQ229Svw0gZTNcSLZ2ZMYdrotjsdFdPdrXtPWUbYiqpnCpDi5NP91B02TFU5XkoUn4wOx+7IkHfLVm1plLHCaqwsFxUVaNAqoLHpUwrq9cknB0Vuj940OBThwf3tb+6QjvplN7v37hOdOnWjwaEpjPa5YdMW0fj2uxzXzpycTkkB1QSkytjWr8BLcFMN9VZbu7bEgumMZ2fS9L6kKrJjx06bZ82ZJ1q0aC3j5j6/gG5WaYUeKfYpL3+w+PDDj2h0JFLH3EuJ4pPRe++9L/O+v09/GmWsMBory0MpgFYoMqzX/v0HxAcffCh+++03kZvbS5SUrJfhuKGlF0s3m974AqIqD3xWCrtcCDcMyENXmOWmun0ejoGoSZNmsj7Tn3lOwvPzz78QffsNkGFPTphEN/EttZ9BFXS7w4cPWzBF77QahmLxBct8r6x/HU3vS/EqsWZNiYzr2bsvjaq0UkO76QIpFO+YQ4ni/Qo/GEBz4OChVljJ+g0yb9xUQIhDGqQ1lUljxUXB7cLgFq72o19e8qtX3fJ3C6fDTUGHkaho/l7hGN5XZSoXFY2r2MAQWnRqg9YlUXxCGdbr3/9+X9zTtoN4bHihGD9+ohUeJlygdMIUQh66wizXpH3GEx4lGTmyyDGKuGfPXlnH9h272sKDSO1nUAXdzhOmCDS9GMarxA8//CDj7mx2N41KmfQf0YgRI2l0ytX0rlayLOxbuhTvmEOJ4v0Iv4fcHvfLfPr3r4DQnHnzZRj+hxCH70hr+hsyaaxe+0jD9f1wSx9UXvnQcLfhpiDDSFQ0f69wN5g+2D+/YgMDaLlNbegX5UTxvmRQL6XVq9fKG3b0TqNSOod5u3TLlccY/0chk/bppqNHj4ldu96Wc6VuOnToU7lfLZKYQqLtId5Nhv4bpdslUlyY3tmsJU3vS/EqsXlzaegnXT9Yrdt0oNFVUvRH4WVT6QDC/zok1TA3eqiJ0vqVSWP12kcarmBPw03llQ8NT/Q9qLy29wrHcCfCcSN78OChiggDaCWa2kgU70sG9WJFI5P2SVVaulU0b3mP9XtFx6esrMyWZuLEyTIumcWNtD2kBaa169an6X1JVeKLL76wed26V+QkOeKmTJtBN0uptm7dJssJcwVrJqlTl+6OHwY10pgoERwxXIo4zJ0qJdomkUwaq9pPKhquhqFpuKm88qHhaKiqse7Zt0/GNbmjuRUfVDT/eOGAJyCKcDWHaMkAWommNhLF+5JBvaiyZQEShkdb3N1GTJ3+DI0KRSbtU9fGjZvFbU2ayt9IXt5A0bp1jvyuj+4tXLhYxmNR0oEDB6zwoHJrD34UdLtQYRrP7777Ht0spcJiJ5SD/8NSvDscLwce6vKphYuXyvxHFIyiUTIMcUhjokTDturuEqt6dXkNC/uRSWOlx5qayis8qGg51FR4Hq1d+84yTg2Nm4iWQ60Lw7oIu7VxU7F46TJ7D8AAWrQsOv+bKN6XDOoF7d+ffQuQej/QTy7Y0afPwizXpH0qbdxYAdL588vfbIUFRx/9334rjQIp0r26cZMVbiK1n0EVdLsff/zRHaZ4A36YMMXjMRgvD0tqngg91LDk98eq2+SH60e4o2t8ezNp/e7OKzyI4sFUPRYDoFIxTJ35o8eChTEIxzHBwgtT0XKodWHBkR63YMFiLbIgMLRoWbA+/0vjaLwvGdQLysYFSBh56H5fbzFz5mwrLMxyTdontHGjE6QQQKoef0klSCG1n0pux8XtGNDtEgkwBTdtMMUdXSpgSod56VDvzJmz6KYpE4YNUMbXX39Do6qs3Hqg8XqsfhVvyNbrsZh42/iRSWP1+vEHDQ8qr3zcwle9+JIMw5Bcsr9Nt/zjhUM7d+6ScR063VsRaAAtVQa133hfMqiXUrYtQOrZ8wF5fMNci6LLpH1ikZF6jlQHKSAEcOKaPWDAIBmfKpBC9LcXNkzxm5Mwbdc+dTD1klqE1OfBgHeqPoWLFPLHyckmqQulmxGXjLzgSB+LiZc2iEwaq9pXqqDhQeWVDw3HxeT2O1vIMCy+SFY0/0ThkOo9YVjQkgG0VBnUfuN9yaBerGhk0j4VxCZMsL9nuaysTC4+Ur8RjHJt2VJqS5OMjH57Ivh2OkzRO40EpurxmGbNW9OolCiTFh+pfcXjM2ELP0p68VJGXLJyG7alj8VA8YaF/cqksXr97mi43ztTv6L5e4Wru+6oy3V7NOall9dUbGAArUSP+SSK9yWDelFlywIk9WgM5oijkEn7VI9KHTp0iEZJ4WbzrbfeFj/9lNo/sELbg18F3S4tMA37xQ3Fy1fI/P85ey6NilxYzYi6RPF+YIgee/o9WQGO+ksb6GMxUKa/tCHVMKX5e4WPGTs+LeXq+3vvXwty8O5QSwbQSvQCikTxvmRQL2j//uxbgPTRR/8rFx+tXPk/VliY5Zq0T7xrF+Xt3r3HFr5ixSr5woZk1g/Ek9uNHYaRN20qtdLgs5rL1R3kBtABU/yjYIpIE6mK0NcJRvVKQZSD/B95dLg4fvwEjY5MACmes0Nd9GHQMKWOvdf3VMvtsZhUyKSxsgxlCK3QZVivbFyAhJcbYPER3mOrFGa5Ju0Tw7soD68IxMpjrGqfMWOmDMMCyWRuvuOJ3tgpK6DGA2mQG8C4MDVd/ZnoRfdwmC+7x3sescBDlWXyYwmiRD9aDG/gjTCpkNuQnR+HJbzcHvnTx2KSlUljZRnKEFqhK4l6ZdsCJAzzAgiZ/Jyp/kiYbixKStViI796PtaRQ9k4ZgqkCEtG4KUrTPFn0kxh6vUn2OCo/gzb99//IHumAHu6YIqhXfRIUwVSyKuseA5z7hhvJsGfX0u1TBory1BJQCtUZWq9WMbtE4+/oIeKIV90MnA9S+aFDMlo0ZJlFkzxOVmBl+CaDaZ48DQZmLJYycq0sbIMlKnQytR6sapM+0RvGU6FFEzVixuqgaoMU1a6VVUaa6VQpkIrU+vF4vbpIh2m4CjDlJUR4sYaoTIVWplaLxa3TxcxTFkZKW6sEaqoUINWIY1Nn/R6jR1JY1lpFLdPp+LC9Pvvv6fpWaxIxI01Qo0fUwEtfM4UjRudmfVicft0EXjJMGVlnLixRqhpkyqg9dRYGps+oS6qXtPtr6BjpVfcPp0CL48dO1YBU7WaF4E8zMtKl7ixRqjiRRXQGhrsr/uEqiH5FfVCHVkZI26fToGXCqbWozF48BQ9U7yRoqysjG7DYoUubqwRat+eCmhV/1s5UNErxNAq5i2LCiJyYXmZKBsgRV1UvVBHVsaI26dd4CR4CW6qP8Nme870yJEjkrQsVtTixhqh8LaeBrUrwJVh/q3epeV1ZGWMuH3aBU6Cl57PmSIB3jd49OhR+4uxWayQxY01Yn3wfmYCNVanjzdsprVlpVncPstfH3nixAn50gc1xOu6AAldVUSqhN9995345ptvxJdffin/yPfnn38u/dlnn4lPP/3UYfyZHS8fPHiQzWYn8FdffUXbb0JhG5qPb3/yifiiZK34bvpk8cOo4eLHYYPF4SH54vDDETlWFspE2agD6oI6OerJZidpyiRlyjFlcE4xD/wDB8FDcBF8BCfBS3DTtgAJH9S8KXql6L5iPBi9VKxYQgbwt99+KzOk/vrrrz2Nxh7PqCSbzS53kBX1SEu3Z7Oz1ZQt1JRNypRnyuCdYh/aGngILoKP4KSaL7W9m5cO9YK62AAbg8IwMtPBquDqZVoxarpDpqYHjM2u7PYDVKSh27HZld30+m5iyhpqyirdOt8U8xQDwUNwUfVK9SFeC6a0d4qEeg9V9VIpWClcUwFZNpv9Tdy/LYw4mp7NZttN2eMFTQpPClDFQNUjVSDVe6USpsePH5cfQFg1d6qGe9Ub9ilUlVWB1HqlEoHXzXTH2exstNsfT0YYTcdmZ5MpL+KZMsgNmLp1vukQVSzUh3cVM8FPcFTCFFZDvfpiJNVDpWBVVoXp1ivjB7x+IMxmZ6vRptSdLz7TeDY7W0354WXKIgpL3TrfdICqHqm+6EgN8SqGWjBVQ7366l4QWFllSOGqW69IIuhS0x1ls/367bffZldy03PKZvs1ZYmbKZMoMHVT1ukc1FfvqiFeV5jqi5EUUClU9TlValqpeIANCls228u7d+9mV3LTc8pmBzXlCjVlkxs4YTUnSiFKe6SKmRZM8RCqCnQDqg5VL7gqwLqZVpSa7lwqTQ8mu2p6z549gT33+fli1uw5jvCq5DFjx4mX16xxhCtv3bpVvPzy6ljPcLcjTndJSYnYuXOnI1w34l988SXxxhtvOOL8mJ5TdtU1vU6nypQt1JRNypRlOjwpRClIlcFRCVO33qluPSOYFuwFU7oz1PRgmJqeLHZ2ec6ceeK//l49rkeOHmO7eA8b9ri4vPZVjot6z559xBV1rnaE5+UNFKeeepYsi8bpNqlLWL7u+ptF//75jnDAsd5VDaz6/PfZ54lx4550pHvqqYnyWCDN2bE0OTmdxVtvvWVLgyHanI5dxSlnnCPTnXLqmeKetu1t6bZte91xDJTnzi0/nvScsrPL9JpuasoYasooL5hS5lEm0l6pA6bKdEOaMaV20N6qH9D6NT2Y7Ozzpk2bxYQJkyzfdMttMVBeaQtbs2at2Lt3r+UlS5bKi/mWLVts4b169RG1615tC5v49BSZtqjoCVu4m03qEpZ73d9X3NKoiS0MkKtZs46s16pVL4r1618Vnbt2F38/pbqYv3CRlW7Dhg2i+lnnivbtO8veK/YdQB3yyGO2/HJ79Jbhzz77XOxYlsYAPEmcdto58jiqNKvXrpXHDz3lCZMm27x582aZhp5TdvaZXttNTDlDTRkFU5bRnqgbTCkzPWFKu7AUrLTgdMCUngh29ppCJKdDF3HjzY0c4bp37dolqlevIaZPf8YWTmG6dOkycUb1c8QDffs78vBjP3UJy9g37CP2VYXNn79Qgu3VVzdYYbt37xE1zrtY9Os3wAoDRC+ueYWErwrLzx8oAasACJ9/QU0x7LERtnK7dcsVtWrVs74vWrREnHraWbIHqqfTTc8pOztNr/MmpqwxhalbT5T2SJOCqVtPNQhg/YDWj+kBZGev9+3bZ3NOx3KA0fDt27eLWbMwT7pXfkevrdf9D9rS9OrVV8IUnzds2CguuOgy0bJVG3nBp/mNGFEoy6lx3iWiTZv24oUXVjjSeNUFPeLc3J7iijpXiUsurS06d75XrF27zpZm3rznxc033yp7fqhTnz79JJAQh31BGNJ0vfc+Wc8LL75MAlGlQRkA55LiZVae+Dx4yDBHfa67oaFom9PJ+g5I0nSvvfaazA+Qxvc333wzBthBYt26Elu6x2JwPf2Ms61jNmPGs7J+tEzd9Jyys9P0Om9iyho/4KSmzKNMpMys1DBVpieDnX2mF2YvgAE0gMHs2XPLv+c9FIPILbY0CqY7duwQ9RvcKOcdsbiG5gVgoNeX/9BgObTZ5I67JIAA4ER1QW/v+hsbynIKCkbKIVSUc9kV9eSiIKRZuXKVHHrNiQFuypSpov+AgXJuE0BF/LZt2+S+1Kl3jRxqnTBpiri7dbvyecjn51tlYYgZdaX1140y0ePEzQG+YxGRDk3d555fUwwZ9rgjXPddLVrJmwD1fXTRWHksV65cKW8aWrfJkfuMclQaek7Z2Wd6bTcx5Qw1ZVSVgCkDlZ0q04u5G8Dg5ctfEB06dbWAhV7qaaefI8Gp0gCmNS+rI1rFeqMAyojCUY58Sku3yoU2Y8c9aYVhKPXKq68T9+b2SFiXkSPHiNNj8Fq3rqInijqh99a3X578DpgCkHqPGHkDnvisYAo46Xmjp3tfz/ut7506dRPNW7a2paFu066j7B2rm4blK1bKvN162oA+5lhpuDJ6oRTogx4eKoeMYRwP9PQB74YNG8sbC6Sh55SdXabXdFNTxlBTRlUamEYJVDfTE8aumqYXdDeAufn117fL3p9+4QdMAQP0MjH0eVaNC0TJ+vW27WbPmSvTADoAojKgdVX96xPWBQBseOsdjvp07NhVNG7c1BGORU3/+tfLEnooF2EKphMnTralxZAveoHqe9ET4+UwNM1TGb1MzAkvXVpsheEz8l6x6kVHeuwL9omGw6tWvSQhiRXEejiG0tHrxn6oMBw7pFVDyfScsquu6XU6VaZsoaZsCgWmFKh0Q5pxEKDSHXIzPShsdhC/8847NuNRDVz0abibr77mejFo0BDre+/e5TAtLl4eg+3rsjd1w02N5DykSvP4iEKZxs2YK0xUF+TXpVt3R11QjwsvriU/79ixU3Ts3E2ce+5FMl8s4FFlIB51w+eZs2bb8ujTp7/cJ/UdK4eRbvXqNY7ypkyZJnvYkyZPtYWrudGZM2c5trnoksvF4MFDHeGbNm2Sca3uyZFwpPFuRtrbm7aQn+k5ZbODmnKFmrLJL0gTwVQx1BWmfoBKK+AFUwYqO2zTi7QbwLycm9tLNLmjufUdMK1dt771fcGCRbHe65myt6XCMJcICKkhSmo9f7e6oIfZ9C+I6O7WvYeca8RnDKWef+Gl4plnnpM9aISNKBwpFyPhs1+YwpjnRA9VD1u4eIkE/2PDCxz1gM+ucaGcz9XDMJSNYzF58jRbOOY+r6x/next47lTmheGxZGGhuNY129wg/xMzymb7deUJW6mTAoCU8pCysqkYcpAZWeK6UXaDWBexjOkABTmJtUFXocpnJeXLyEyb958+f2VV9ZLkM2ZO8+WDr3A4uJltjC3ujz66HD5KAqAqMIAIZSLxUT4XrfuNRKu+nbt23cxgmmLu9vIXq76jl7qP2I9XuyXnk53s+Z3izr1GsSOS8XNAXrkmGPG/qswvArwtiZ3iWuuvVGu7qX5wDgGjRo1sYXhpuPaa2+SNzP4Ts8pm53IlB9epiwKAtK0wjRZoML0oLHZ8ex28aYAg8c/NVHOhWL+UYVh9S2ghAU/+O4GUwzxYtUvFgihlyXLyOks85o6dbp8NARQloDKH5iwLqWlpXKREyC0aNFisWzZctG2bXvZG1TDsei9In88+oL8MbeI/E1g+ujjBaLWFfXkZzwuc2mtuhLmzz33TzmUq4yy1DYo84wza4gevR6QQ7hTY71xzL3iURg9b0Aa9cBiLD0vWN0szJu/QN6M9O03QOZVUvKKvFHAXO2SJcUyDT2nbLaXKS/imTIoEpimEqi00iZApaYHlM1W1i/usBvA4FGjiuSiFyx+0cOxkrWwcJT87AZTeM26dXJbDM+iV4WeJEACKAEmZ8bAA5CpHm6iugDo6K1hqBXzoVjshCFlFY8XI2A7QAj5t2zVVj7iYgJTzP8iLUA6enSRNfdKjTlPfTvcfFx+eT0Zh33Hc6j6MK6aW/VycXE5KGHcdOBmQcVhbhirqVU8Padstm7KAz+m7AkTpIFhmiqgJgNVanrQ2dlnHQCJTGEHAxL3tM1xhPsxwIpVqm75+jHmIb2GR2HMl27f7pxvDGIMxQL26F3SOD8G+PHYDA0PahwrvJoQPVMaR88pOztNr+8mpqyhpqzyC9JAMPUDVFqgF0yjhio7e/3uu+8m5dGjx8Z6ZbUc4VXJjW67U/a6aXimmJ5TNjuoKVuoKZvigdQNppSNlJ2BYRoGUGF6YNhsv6YX5qDGPCVWlW7d+pojrqoYw9gdOnVzhGeK6Tlls/2assTNlElBQWoE07CA6hequulBY7PZbHZ2m3IinimDUgVSV5iePHnSEUg3CgLUMKDqZnqA2Ww2m101TK/3QU2ZQ02ZlSxIwdH/BzdMcprwQitTAAAAAElFTkSuQmCC>