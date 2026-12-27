import SwiftUI
import WebKit

@main
struct TopAyhamApp: App {
    var body: some Scene {
        WindowGroup {
            ZStack {
                Color(red: 42/255, green: 23/255, blue: 12/255).ignoresSafeArea()
                WebView().ignoresSafeArea(.container)
            }
            .preferredColorScheme(.dark)
        }
    }
}

struct WebView: UIViewRepresentable {
    final class Haptics: NSObject, WKScriptMessageHandler {
        func userContentController(_ controller: WKUserContentController, didReceive message: WKScriptMessage) {
            switch message.body as? String {
            case "ok": UIImpactFeedbackGenerator(style: .light).impactOccurred()
            case "bad": UINotificationFeedbackGenerator().notificationOccurred(.error)
            case "win": UINotificationFeedbackGenerator().notificationOccurred(.success)
            default: break
            }
        }
    }

    func makeUIView(context: Context) -> WKWebView {
        let config = WKWebViewConfiguration()
        config.userContentController.add(Haptics(), name: "haptic")
        let web = WKWebView(frame: .zero, configuration: config)
        web.scrollView.contentInsetAdjustmentBehavior = .never
        web.isOpaque = false
        web.backgroundColor = .clear
        web.scrollView.backgroundColor = .clear
        if let url = Bundle.main.url(forResource: "index", withExtension: "html", subdirectory: "www") {
            web.loadFileURL(url, allowingReadAccessTo: url.deletingLastPathComponent())
        }
        return web
    }
    func updateUIView(_ uiView: WKWebView, context: Context) {}
}
