package steps;

import client.ApiClient;
import com.fasterxml.jackson.core.JsonProcessingException;
import com.fasterxml.jackson.databind.DeserializationFeature;
import com.fasterxml.jackson.databind.JsonNode;
import com.fasterxml.jackson.databind.ObjectMapper;
import com.fasterxml.jackson.databind.node.MissingNode;
import com.fasterxml.jackson.databind.node.ObjectNode;
import com.jayway.jsonpath.Configuration;
import com.jayway.jsonpath.JsonPath;
import com.jayway.jsonpath.PathNotFoundException;
import com.jayway.jsonpath.spi.json.JacksonJsonNodeJsonProvider;
import com.jayway.jsonpath.spi.mapper.JacksonMappingProvider;
import com.thoughtworks.gauge.Step;
import com.thoughtworks.gauge.Table;
import com.thoughtworks.gauge.TableRow;
import com.thoughtworks.gauge.datastore.ScenarioDataStore;

import java.math.BigDecimal;
import java.net.URLEncoder;
import java.net.http.HttpResponse;
import java.nio.charset.StandardCharsets;
import java.time.Duration;
import java.time.LocalDate;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Set;
import java.util.concurrent.Callable;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;
import java.util.concurrent.Future;
import java.util.regex.Matcher;
import java.util.regex.Pattern;
import java.util.stream.Collectors;
import java.util.stream.StreamSupport;

import static org.assertj.core.api.Assertions.assertThat;

public class ApiStep {

    private static final String UNDEFINED = "undefined";
    private static final String DAT = "✅";
    private static final String KHONG_DAT = "❌";
    private static final Duration TIMEOUT_MAC_DINH = Duration.ofSeconds(60);
    /** Biến ngày có sẵn, tính theo ngày của máy tính lúc bắt đầu chạy. Số là khoảng cách so với hôm nay. */
    private static final Map<String, Integer> BIEN_NGAY = Map.of(":hom_qua", -1, ":hom_nay", 0, ":ngay_mai", 1);
    private static final LocalDate HOM_NAY = LocalDate.now();
    private static final Pattern BIEN = Pattern.compile("\\$\\{(:\\w+)}");
    private static final Pattern SO_SANH = Pattern.compile("(>=|<=|>|<)\\s*(-?\\d+(?:\\.\\d+)?)");
    private static final Pattern URL_TAO_BOOKING = Pattern.compile(".*/api/booking/?(\\?.*)?");
    private static final int SO_LAN_THU_XOA = 3;
    /** 404 là booking không còn trên server, ví dụ server vừa đặt lại dữ liệu. */
    private static final Set<Integer> STATUS_DA_XOA = Set.of(200, 202, 204, 404);
    private static final ObjectMapper JSON = new ObjectMapper()
            .enable(DeserializationFeature.FAIL_ON_TRAILING_TOKENS);
    private static final Configuration JSONPATH = Configuration.builder()
            .jsonProvider(new JacksonJsonNodeJsonProvider(JSON))
            .mappingProvider(new JacksonMappingProvider(JSON))
            .build();

    private final ApiClient client = new ApiClient();
    private final Map<String, String> headers = new LinkedHashMap<>();
    private final Map<String, String> queryParams = new LinkedHashMap<>();
    private Duration timeout = TIMEOUT_MAC_DINH;
    private String body;
    private HttpResponse<String> response;
    private final List<Callable<HttpResponse<String>>> requestCungLuc = new ArrayList<>();
    private final List<HttpResponse<String>> responseCungLuc = new ArrayList<>();
    /** Mã của mọi booking API đã tạo trong scenario, kể cả khi test mong đợi API từ chối. */
    private final List<String> bookingDaTao = Collections.synchronizedList(new ArrayList<>());
    /** Request tạo booking không rõ kết quả, ví dụ hết thời gian chờ. */
    private final List<String> requestChuaRo = Collections.synchronizedList(new ArrayList<>());

    // ---------- 1. Khởi tạo ----------

    @Step("khởi tạo request")
    public void khoiTaoRequest() {
        headers.clear();
        queryParams.clear();
        timeout = TIMEOUT_MAC_DINH;
        body = null;
        response = null;
    }

    @Step("khởi tạo request với timeout bằng <giay> giây")
    public void khoiTaoRequestVoiTimeout(int giay) {
        khoiTaoRequest();
        timeout = Duration.ofSeconds(giay);
    }

    // ---------- 2. Cấu hình ----------

    @Step("với headers <bang>")
    public void voiHeaders(Table bang) {
        docBangKeyValue(bang, headers);
    }

    @Step("với query params <bang>")
    public void voiQueryParams(Table bang) {
        docBangKeyValue(bang, queryParams);
    }

    /** Nhận bảng path, value hoặc nội dung body (chuỗi, file). */
    @Step("với json body <noiDung>")
    public void voiJsonBody(Object noiDung) {
        if (!(noiDung instanceof Table)) {
            body = thayBien(noiDung.toString());
            return;
        }
        ObjectNode root = JSON.createObjectNode();
        for (TableRow row : ((Table) noiDung).getTableRows()) {
            String value = row.getCell("value");
            if (!UNDEFINED.equals(value)) {
                datGiaTri(root, row.getCell("path"), docGiaTri(value));
            }
        }
        body = root.toString();
    }

    // ---------- 3. Gửi ----------

    @Step("gửi request <method> đến <url>")
    public void guiRequest(String method, String url) {
        String diaChi = thayBien(url);
        if (!queryParams.isEmpty()) {
            diaChi += (diaChi.contains("?") ? "&" : "?") + queryParams.entrySet().stream()
                    .map(e -> maHoa(e.getKey()) + "=" + maHoa(e.getValue()))
                    .collect(Collectors.joining("&"));
        }
        response = guiVaGhiMaBooking(method, diaChi, headers, body, timeout);
    }

    /** Giữ lại request đang cấu hình, chưa gửi. Dùng khi cần gửi nhiều request cùng lúc. */
    @Step("chuẩn bị gửi cùng lúc request <method> đến <url>")
    public void chuanBiGuiCungLuc(String method, String url) {
        String diaChi = thayBien(url);
        Map<String, String> headersDaChon = new LinkedHashMap<>(headers);
        String bodyDaChon = body;
        Duration timeoutDaChon = timeout;
        requestCungLuc.add(() -> guiVaGhiMaBooking(method, diaChi, headersDaChon, bodyDaChon, timeoutDaChon));
    }

    @Step("gửi cùng lúc các request đã chuẩn bị")
    public void guiCungLuc() throws Exception {
        responseCungLuc.clear();
        ExecutorService luong = Executors.newFixedThreadPool(requestCungLuc.size());
        try {
            for (Future<HttpResponse<String>> ketQua : luong.invokeAll(requestCungLuc)) {
                responseCungLuc.add(ketQua.get());
            }
        } finally {
            luong.shutdown();
            requestCungLuc.clear();
        }
    }

    /** Trong các request vừa gửi cùng lúc phải có đúng một response có status này, các bước sau dùng response đó. */
    @Step("lấy response duy nhất có status <status> trong các request gửi cùng lúc")
    public void layResponseCungLuc(int status) {
        List<HttpResponse<String>> phuHop = responseCungLuc.stream()
                .filter(r -> r.statusCode() == status)
                .collect(Collectors.toList());
        assertThat(phuHop)
                .as("Số response có status %s. Các status nhận được: %s", status,
                        responseCungLuc.stream().map(HttpResponse::statusCode).collect(Collectors.toList()))
                .hasSize(1);
        response = phuHop.get(0);
    }

    // ---------- 4. Lưu ----------

    /** Lưu một giá trị có sẵn, dùng khi concept cần ghép tham số vào giữa ô của bảng hoặc giữa url. */
    @Step("lưu giá trị <giaTri> vào <tenBien>")
    public void luuGiaTri(String giaTri, String tenBien) {
        ScenarioDataStore.put(tenBien, docGiaTri(giaTri));
    }

    @Step("lưu giá trị body <path> vào <tenBien>")
    public void luuGiaTriBody(String path, String tenBien) {
        JsonNode giaTri = layTuResponse(path);
        assertThat(giaTri.isMissingNode()).as("Không có %s để lưu. %s", path, moTaResponse()).isFalse();
        ScenarioDataStore.put(tenBien, giaTri);
    }

    /** Lưu giá trị của một cookie mà API trả về trong header Set-Cookie. */
    @Step("lưu giá trị cookie <ten> vào <tenBien>")
    public void luuGiaTriCookie(String ten, String tenBien) {
        String giaTri = layCookie(response, ten);
        assertThat(giaTri).as("Không có cookie %s để lưu. %s", ten, moTaResponse()).isNotEmpty();
        ScenarioDataStore.put(tenBien, JSON.getNodeFactory().textNode(giaTri));
    }

    // ---------- 5. Kiểm tra ----------

    /** Nhận một status, hoặc nhiều status cách nhau bằng chữ "hoặc", ví dụ "413 hoặc 400". */
    @Step("kiểm tra status bằng <status>")
    public void kiemTraStatus(String status) {
        boolean dat = Arrays.asList(status.trim().split("\\s+hoặc\\s+")).contains(String.valueOf(response.statusCode()));
        ghiKetQua(List.of(moTaKetQua(dat, "status", status, String.valueOf(response.statusCode()))));
    }

    @Step("kiểm tra header <ten> chứa <giaTri>")
    public void kiemTraHeader(String ten, String giaTri) {
        String canTim = thayBien(giaTri);
        String thucTe = response.headers().firstValue(ten).orElse("");
        ghiKetQua(List.of(moTaKetQua(thucTe.contains(canTim), "header " + ten, "chứa " + canTim,
                thucTe.isEmpty() ? "không có" : thucTe)));
    }

    /**
     * expression: giá trị JSON (so sánh bằng), not null, > >= < <= số, empty, not empty, not exist,
     * contains X, not contains X, contains all [X, Y], one of [X, Y]. Để trống là không kiểm tra dòng đó.
     * path dùng được biến đã lưu, ví dụ $.bookings[?(@.bookingid==${:SC_bookingid})].
     * Kiểm tra hết các dòng rồi mới báo lỗi, để log có đủ các điều kiện không thỏa.
     */
    @Step("kiểm tra body response thỏa các điều kiện trong bảng <bang>")
    public void kiemTraBody(Table bang) {
        List<String> ketQua = new ArrayList<>();
        for (TableRow row : bang.getTableRows()) {
            String path = thayBien(row.getCell("path"));
            String type = row.getCell("type");
            String expression = row.getCell("expression").trim();
            if (expression.isEmpty()) {
                continue;
            }
            JsonNode thucTe = layTuResponse(path);
            String mongDoi = rutGon(thayBien(expression));
            String giaTri = thucTe.isMissingNode() ? "không có" : rutGon(thucTe.toString());
            if (expression.equals("not exist")) {
                ketQua.add(moTaKetQua(thucTe.isMissingNode(), path, mongDoi, giaTri));
            } else if (!dungKieu(thucTe, type)) {
                ketQua.add(moTaKetQua(false, path, "kiểu " + type + ", " + mongDoi, giaTri));
            } else {
                ketQua.add(moTaKetQua(thoaDieuKien(thucTe, expression), path, mongDoi, giaTri));
            }
        }
        ghiKetQua(ketQua);
    }

    // ---------- 6. Dọn dữ liệu ----------

    /**
     * Xoá mọi booking đã tạo trong scenario, dùng ở teardown. Không có booking nào thì không gửi request.
     * Mỗi booking được thử tối đa 3 lần. Vẫn còn sót thì báo lỗi kèm mã booking.
     */
    @Step("xoá mọi booking đã tạo ở <url> bằng tài khoản <username> và mật khẩu <password>")
    public void xoaMoiBookingDaTao(String url, String username, String password) throws InterruptedException {
        for (int lan = 1; lan <= SO_LAN_THU_XOA && !bookingDaTao.isEmpty(); lan++) {
            if (lan > 1) {
                Thread.sleep(2_000);
            }
            xoaCacBooking(url, username, password);
        }
        List<String> ketQua = new ArrayList<>();
        ketQua.add(moTaKetQua(bookingDaTao.isEmpty(), "dọn booking", "không còn booking nào",
                bookingDaTao.isEmpty() ? "không còn" : "chưa xoá được mã " + bookingDaTao));
        requestChuaRo.forEach(r -> ketQua.add(moTaKetQua(false, "dọn booking", "biết rõ booking đã tạo hay chưa",
                "không rõ, cần kiểm tra tay: " + r)));
        ghiKetQua(ketQua);
    }

    private void xoaCacBooking(String url, String username, String password) {
        try {
            String dangNhap = JSON.createObjectNode().put("username", username).put("password", password).toString();
            String token = layCookie(client.send("POST", url + "/auth/login",
                    Map.of("Content-Type", "application/json"), dangNhap, TIMEOUT_MAC_DINH), "token");
            for (String ma : List.copyOf(bookingDaTao)) {
                xoaBooking(url + "/booking/" + ma, token, ma);
            }
        } catch (IllegalStateException e) {
            ApiClient.inLog("Chưa đăng nhập được để xoá booking: " + e.getMessage());
        }
    }

    private void xoaBooking(String url, String token, String ma) {
        try {
            int status = client.send("DELETE", url, Map.of("Cookie", "token=" + token), null, TIMEOUT_MAC_DINH).statusCode();
            if (STATUS_DA_XOA.contains(status)) {
                bookingDaTao.remove(ma);
            }
        } catch (IllegalStateException e) {
            ApiClient.inLog("Chưa xoá được booking " + ma + ": " + e.getMessage());
        }
    }

    /** Gửi request. Nếu là request tạo booking thì ghi lại mã booking ngay, trước mọi bước kiểm tra. */
    private HttpResponse<String> guiVaGhiMaBooking(String method, String url, Map<String, String> headers,
                                                   String body, Duration timeout) {
        boolean coTheTaoBooking = Set.of("POST", "PUT", "PATCH").contains(method) && URL_TAO_BOOKING.matcher(url).matches();
        HttpResponse<String> ketQua;
        try {
            ketQua = client.send(method, url, headers, body, timeout);
        } catch (IllegalStateException e) {
            if (coTheTaoBooking) {
                requestChuaRo.add("không có response, body: " + rutGon(String.valueOf(body)));
            }
            throw e;
        }
        if (coTheTaoBooking && ketQua.statusCode() / 100 == 2) {
            String ma = layMaBooking(ketQua.body());
            if (ma.isEmpty()) {
                requestChuaRo.add("status " + ketQua.statusCode() + " nhưng không có bookingid, body: "
                        + rutGon(String.valueOf(body)));
            } else {
                bookingDaTao.add(ma);
            }
        }
        return ketQua;
    }

    private static String layMaBooking(String responseBody) {
        try {
            return JSON.readTree(responseBody).path("bookingid").asText();
        } catch (JsonProcessingException e) {
            return "";
        }
    }

    // ---------- Hàm hỗ trợ ----------

    /** Trả về chuỗi rỗng nếu response không có cookie này. */
    private static String layCookie(HttpResponse<String> response, String ten) {
        return response.headers().allValues("Set-Cookie").stream()
                .map(cookie -> cookie.split(";", 2)[0].trim())
                .filter(cookie -> cookie.startsWith(ten + "="))
                .map(cookie -> cookie.substring(ten.length() + 1))
                .findFirst().orElse("");
    }

    private static String moTaKetQua(boolean dat, String ten, String mongDoi, String thucTe) {
        return String.format("%s [%s] mong đợi: %s, thực tế: %s", dat ? DAT : KHONG_DAT, ten, mongDoi, thucTe);
    }

    /** Ghi mọi điều kiện ra log, sau đó báo lỗi nếu có điều kiện không thỏa. */
    private static void ghiKetQua(List<String> ketQua) {
        ApiClient.inLog(String.join("\n", ketQua));
        List<String> khongDat = ketQua.stream().filter(k -> k.startsWith(KHONG_DAT)).collect(Collectors.toList());
        if (!khongDat.isEmpty()) {
            throw new AssertionError(khongDat.size() + "/" + ketQua.size() + " điều kiện không thỏa: "
                    + String.join("; ", khongDat));
        }
    }

    private static boolean dungKieu(JsonNode giaTri, String type) {
        switch (type) {
            case "bool": return giaTri.isBoolean();
            case "string": return giaTri.isTextual();
            case "number": return giaTri.isNumber();
            case "array": return giaTri.isArray();
            case "object": return giaTri.isObject();
            default: throw new IllegalArgumentException("type không hỗ trợ: " + type);
        }
    }

    private static boolean thoaDieuKien(JsonNode giaTri, String expression) {
        Matcher soSanh = SO_SANH.matcher(expression);
        if (soSanh.matches()) {
            int ketQua = giaTri.decimalValue().compareTo(new BigDecimal(soSanh.group(2)));
            switch (soSanh.group(1)) {
                case ">": return ketQua > 0;
                case ">=": return ketQua >= 0;
                case "<": return ketQua < 0;
                default: return ketQua <= 0;
            }
        }
        switch (expression) {
            case "not null": return !giaTri.isNull();
            case "empty": return rong(giaTri);
            case "not empty": return !rong(giaTri);
            default:
        }
        if (expression.startsWith("not contains ")) {
            return !chua(giaTri, docGiaTri(expression.substring("not contains ".length())));
        }
        if (expression.startsWith("contains all ")) {
            return StreamSupport.stream(docGiaTri(expression.substring("contains all ".length())).spliterator(), false)
                    .allMatch(p -> coPhanTu(giaTri, p));
        }
        if (expression.startsWith("contains ")) {
            return chua(giaTri, docGiaTri(expression.substring("contains ".length())));
        }
        if (expression.startsWith("one of ")) {
            return coPhanTu(docGiaTri(expression.substring("one of ".length())), giaTri);
        }
        return giaTri.equals(docGiaTri(expression));
    }

    private static boolean rong(JsonNode giaTri) {
        return giaTri.isTextual() ? giaTri.asText().isEmpty() : giaTri.isEmpty();
    }

    /** Chuỗi: có chứa đoạn chữ, không phân biệt hoa thường. Danh sách: có phần tử bằng, hoặc phần tử chuỗi chứa đoạn chữ. */
    private static boolean chua(JsonNode giaTri, JsonNode canTim) {
        if (giaTri.isTextual()) {
            return giaTri.asText().toLowerCase().contains(canTim.asText().toLowerCase());
        }
        return coPhanTu(giaTri, canTim) || (canTim.isTextual() && StreamSupport.stream(giaTri.spliterator(), false)
                .anyMatch(p -> p.isTextual() && chua(p, canTim)));
    }

    private static boolean coPhanTu(JsonNode danhSach, JsonNode canTim) {
        return StreamSupport.stream(danhSach.spliterator(), false).anyMatch(canTim::equals);
    }

    /** $text là toàn bộ response dạng chữ, dùng được cả khi response không phải JSON. */
    private JsonNode layTuResponse(String path) {
        if (path.equals("$text")) {
            return JSON.getNodeFactory().textNode(response.body());
        }
        try {
            JsonNode ketQua = JsonPath.using(JSONPATH).parse(docJson(response.body())).read(path);
            return ketQua == null ? JSON.nullNode() : ketQua;
        } catch (PathNotFoundException e) {
            return MissingNode.getInstance();
        }
    }

    private static void datGiaTri(ObjectNode root, String path, JsonNode giaTri) {
        String[] fields = path.replaceFirst("^\\$\\.", "").split("\\.");
        ObjectNode cha = root;
        for (int i = 0; i < fields.length - 1; i++) {
            cha = cha.withObject("/" + fields[i]);
        }
        cha.set(fields[fields.length - 1], giaTri);
    }

    private static void docBangKeyValue(Table bang, Map<String, String> ketQua) {
        for (TableRow row : bang.getTableRows()) {
            String value = row.getCell("value");
            if (!UNDEFINED.equals(value)) {
                ketQua.put(row.getCell("key"), thayBien(value));
            }
        }
    }

    /**
     * Ô chỉ có một biến thì giữ nguyên kiểu dữ liệu đã lưu, còn lại đọc như JSON.
     * Ngày không có dấu nháy (truyền qua tham số concept) được hiểu là chuỗi.
     */
    private static JsonNode docGiaTri(String giaTri) {
        Matcher bien = BIEN.matcher(giaTri.trim());
        if (bien.matches()) {
            return layBien(bien.group(1));
        }
        if (giaTri.trim().matches("\\d{4}-\\d{2}-\\d{2}")) {
            return JSON.getNodeFactory().textNode(giaTri.trim());
        }
        return docJson(thayBien(giaTri)
                .replace("{{longText}}", "a".repeat(10_000))
                .replace("{{bigText}}", "a".repeat(1_000_000)));
    }

    private static String thayBien(String text) {
        return BIEN.matcher(text).replaceAll(m -> {
            JsonNode giaTri = layBien(m.group(1));
            return Matcher.quoteReplacement(giaTri.isTextual() ? giaTri.asText() : giaTri.toString());
        });
    }

    private static JsonNode layBien(String tenBien) {
        Integer soNgay = BIEN_NGAY.get(tenBien);
        if (soNgay != null && ScenarioDataStore.get(tenBien) == null) {
            String ngay = HOM_NAY.plusDays(soNgay).toString();
            ScenarioDataStore.put(tenBien, JSON.getNodeFactory().textNode(ngay));
            ApiClient.inLog("📅 Ngày tự động theo máy tính: " + tenBien + " = " + ngay);
        }
        JsonNode giaTri = (JsonNode) ScenarioDataStore.get(tenBien);
        assertThat(giaTri).as("Biến %s chưa được lưu", tenBien).isNotNull();
        return giaTri;
    }

    private static JsonNode docJson(String json) {
        try {
            return JSON.readTree(json);
        } catch (JsonProcessingException e) {
            throw new AssertionError("Không phải JSON hợp lệ: " + rutGon(json), e);
        }
    }

    private static String maHoa(String text) {
        return URLEncoder.encode(text, StandardCharsets.UTF_8);
    }

    private String moTaResponse() {
        return "Status: " + response.statusCode() + ", response: " + rutGon(response.body());
    }

    private static String rutGon(String text) {
        return text.length() > 500 ? text.substring(0, 500) + "..." : text;
    }
}
