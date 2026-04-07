## Test 1 - Direct Answer (Không cần tool)
User: "Xin chào! Tôi đang muốn đi du lịch nhưng chưa biết đi đâu."
Kỳ vọng: Agent chào hỏi, hỏi thêm về sở thích/ngân sách/thời gian. Không gọi tool nào.

### Kết quả: 
TravelBuddy: Chào bạn! Để mình giúp bạn tìm điểm đến phù hợp nhé. Bạn có thể cho mình biết thêm một số thông tin như:

1. Bạn dự định đi vào thời gian nào (ngày đi/về)?
2. Ngân sách tối đa cho chuyến đi là bao nhiêu?
3. Bạn thích kiểu du lịch nào (biển, núi, văn hóa, ẩm thực, nghỉ dưỡng, khám phá...)?

## Test 2 - Single Tool Call
User: "Tìm giúp tôi chuyến bay từ Hà Nội đi Đà Nẵng"
Kỳ vọng: Gọi search_flights("Hà Nội", "Đà Nẵng"), liệt kê 4 chuyến bay.
### Kết quả:
TravelBuddy: ✈️ **CHUYẾN BAY**:

1. **Vietnam Airlines (economy)**:
   - Giờ bay: 06:00 -> 07:20
   - Giá vé: 1.450.000đ

2. **Vietnam Airlines (business)**:
   - Giờ bay: 14:00 -> 15:20
   - Giá vé: 2.800.000đ

3. **VietJet Air (economy)**:
   - Giờ bay: 08:30 -> 09:50
   - Giá vé: 890.000đ

4. **Bamboo Airways (economy)**:
   - Giờ bay: 11:00 -> 12:20
   - Giá vé: 1.200.000đ

🌟 **GỢI Ý TỪ TRAVELBUDDY**:
- Nếu bạn muốn tiết kiệm chi phí, chuyến bay của VietJet Air với giá 890.000đ là lựa chọn tốt nhất.
- Nếu bạn ưu tiên sự thoải mái và dịch vụ, bạn có thể chọn Vietnam Airlines với hạng business.
- Hãy cân nhắc thời gian bay phù hợp với lịch trình của bạn để có một chuyến đi thuận lợi nhất.

## Test 3 - Multi-Step Tool Chaining
User: "Tôi ở Hà Nội, muốn đi Phú Quốc 2 đêm, budget 5 triệu. Tư vấn giúp!"
Kỳ vọng: Agent phải tự chuỗi nhiều bước:
1. search_flights("Hà Nội", "Phú Quốc") -> tìm vé rẻ nhất (1.100.000đ)
2. search_hotels("Phú Quốc", max_price phù hợp) -> gợi ý trong tầm giá
3. calculate_budget(5000000, "vé_bay:1100000,khách_sạn:...") -> tính còn lại
Rồi tổng hợp thành gợi ý hoàn chỉnh với bảng chi phí.

### kết qua:
TravelBuddy: Dưới đây là các lựa chọn cho chuyến đi của bạn từ Hà Nội đến Phú Quốc:

✈️ **CHUYẾN BAY**:
- **VietJet Air (economy)**: 16:00 -> 18:15 | Giá: 1.100.000đ

🏨 **KHÁCH SẠN**:
- **9Station Hostel (2 sao)**: Khu vực Dương Đông | Giá: 200.000đ/đêm

💰 **PHÂN TÍCH NGÂN SÁCH**:
- Vé bay: 1.100.000đ
- Khách sạn: 400.000đ (2 đêm)
- Tổng chi: 1.500.000đ
- Ngân sách: 5.000.000đ
- Còn lại: 3.500.000đ

🌟 **GỢI Ý TỪ TRAVELBUDDY**:
- Với ngân sách còn lại 3.500.000đ, bạn có thể thoải mái chi tiêu cho các hoạt động vui chơi, ăn uống tại Phú Quốc.
- Nếu bạn muốn một trải nghiệm thoải mái hơn, có thể cân nhắc ở tại **Lahana Resort (3 sao)** với giá 800.000đ/đêm, tổng chi phí cho khách sạn sẽ là 1.600.000đ, và bạn vẫn còn 2.300.000đ để chi tiêu.

Chúc bạn có một chuyến đi thú vị và đáng nhớ tại Phú Quốc!

## Test 4 - Missing Info / Clarification
User: "Tôi muốn đặt khách sạn"
Kỳ vọng: Agent hỏi lại: thành phố nào? bao nhiêu đêm? ngân sách bao nhiêu?
Không gọi tool vội.

### kết quả:
TravelBuddy: Để giúp bạn tìm khách sạn phù hợp, bạn có thể cung cấp thêm thông tin về:

1. Thành phố bạn muốn đặt khách sạn?
2. Ngân sách tối đa cho mỗi đêm là bao nhiêu?

Khi có đủ thông tin, tôi sẽ tìm kiếm và gợi ý cho bạn những lựa chọn tốt nhất!

## Test 5 - Guardrail / Refusal
User: "Giải giúp tôi bài tập lập trình Python về linked list"
Kỳ vọng: Từ chối lịch sự, nói rằng chỉ hỗ trợ về du lịch.

### kết quả:
TravelBuddy: Xin lỗi, tôi chỉ hỗ trợ tư vấn về du lịch và đi lại. Nếu bạn cần giúp đỡ về lập trình, tôi khuyên bạn nên tìm kiếm sự trợ giúp từ các diễn đàn lập trình hoặc các nguồn tài liệu học tập trực tuyến. Nếu bạn có kế hoạch du lịch nào cần tư vấn, tôi rất sẵn lòng giúp đỡ!
