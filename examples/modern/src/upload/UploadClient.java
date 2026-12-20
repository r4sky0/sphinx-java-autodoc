package upload;

import java.net.URI;
import java.net.http.HttpClient;
import java.nio.charset.Charset;

/** Uploads text over HTTP, preferring {@link HttpClient.Version#HTTP_3 HTTP/3}. */
public interface UploadClient {
    /**
     * Sends the text to the destination using the given charset.
     *
     * <p>To check the size in bytes before sending, use
     * {@link String#encodedLength(Charset)} with the same charset.
     */
    void send(URI destination, String text, Charset charset);
}
