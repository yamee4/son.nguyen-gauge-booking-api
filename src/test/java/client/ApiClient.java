package client;

import com.thoughtworks.gauge.Gauge;

import java.io.IOException;
import java.net.URI;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.time.Duration;
import java.time.LocalTime;
import java.time.format.DateTimeFormatter;
import java.util.Map;
import java.util.stream.Collectors;

/**
 * Dùng HttpClient của Java thay cho REST Assured vì REST Assured luôn tự thêm Content-Type khi có body,
 * nên không gửi được request thiếu Content-Type (case 4 của Tạo booking).
 */
public class ApiClient {

    private static final int DO_DAI_LOG_TOI_DA = 1_000;
    private static final DateTimeFormatter GIO = DateTimeFormatter.ofPattern("HH:mm:ss");

    // API chuyển hướng 308 từ /api/booking/ sang /api/booking, giữ nguyên method và body.
    private static final HttpClient HTTP = HttpClient.newBuilder()
            .followRedirects(HttpClient.Redirect.NORMAL)
            .connectTimeout(Duration.ofSeconds(30))
            .build();

    public HttpResponse<String> send(String method, String url, Map<String, String> headers, String body, Duration timeout) {
        HttpRequest.Builder request = HttpRequest.newBuilder(URI.create(url))
                .timeout(timeout)
                .method(method, body == null
                        ? HttpRequest.BodyPublishers.noBody()
                        : HttpRequest.BodyPublishers.ofString(body));
        headers.forEach(request::header);
        String gio = LocalTime.now().format(GIO);
        long batDau = System.currentTimeMillis();
        try {
            HttpResponse<String> response = HTTP.send(request.build(), HttpResponse.BodyHandlers.ofString());
            ghiLog("[" + gio + "] → " + method + " " + url, headers, body, batDau, response.statusCode() + "", response);
            return response;
        } catch (IOException e) {
            ghiLog("[" + gio + "] → " + method + " " + url, headers, body, batDau, "Không có response: " + e, null);
            throw new IllegalStateException("Không gọi được " + method + " " + url, e);
        } catch (InterruptedException e) {
            Thread.currentThread().interrupt();
            throw new IllegalStateException("Bị ngắt khi gọi " + method + " " + url, e);
        }
    }

    /** Ghi một lần cho cả request lẫn response để không lẫn dòng khi gửi cùng lúc. */
    private static void ghiLog(String dongDau, Map<String, String> headers, String body,
                               long batDau, String ketQua, HttpResponse<String> response) {
        StringBuilder log = new StringBuilder(rutGon(dongDau));
        headers.forEach((ten, giaTri) -> log.append("\n").append(ten).append(": ").append(
                ten.equalsIgnoreCase("Cookie") ? rutGon(giaTri).replaceAll("(token=)[^;]+", "$1***") : rutGon(giaTri)));
        themBody(log, body);
        log.append("\n← ").append(ketQua).append(" (").append(System.currentTimeMillis() - batDau).append(" ms)");
        if (response != null) {
            response.headers().firstValue("Content-Type").ifPresent(loai -> log.append("\nContent-Type: ").append(loai));
            themBody(log, response.body());
        }
        inLog(log.toString());
    }

    /** In ra console và HTML report. */
    public static synchronized void inLog(String log) {
        System.out.println(log);
        // Report đọc log như Markdown, bọc từng dòng bằng dấu ` để giữ nguyên JSON và HTML.
        Gauge.writeMessage(log.replace('`', '\'').lines()
                .map(dong -> "`" + dong + "`")
                .collect(Collectors.joining("\n")));
    }

    /** Luôn có chữ "body:" đứng trước vì Gauge không in ra console những dòng bắt đầu bằng dấu {. */
    private static void themBody(StringBuilder log, String body) {
        if (body != null && !body.isEmpty()) {
            log.append("\nbody: ").append(rutGon(body)
                    .replaceAll("(\"(?:password|token)\"\\s*:\\s*\")[^\"]*", "$1***"));
        }
    }

    private static String rutGon(String text) {
        String ngan = text.length() > DO_DAI_LOG_TOI_DA
                ? text.substring(0, DO_DAI_LOG_TOI_DA) + "... (tổng " + text.length() + " ký tự)"
                : text;
        return ngan.replaceAll("\\s*\\R\\s*", " ");
    }
}
