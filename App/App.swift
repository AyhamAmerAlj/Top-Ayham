import SwiftUI
import WebKit

@main
struct TopAyhamApp: App {
    @AppStorage("theme") private var theme = "brown"

    private var background: Color {
        switch theme {
        case "dark": return .black
        case "light": return Color(red: 247/255, green: 245/255, blue: 242/255)
        default: return Color(red: 36/255, green: 19/255, blue: 10/255)
        }
    }

    var body: some Scene {
        WindowGroup {
            ZStack {
                background.ignoresSafeArea()
                WebView().ignoresSafeArea(.container)
            }
            .preferredColorScheme(theme == "light" ? .light : .dark)
        }
    }
}

struct WebView: UIViewRepresentable {
    final class Haptics: NSObject, WKScriptMessageHandler {
        func userContentController(_ controller: WKUserContentController, didReceive message: WKScriptMessage) {
            if message.name == "theme", let value = message.body as? String {
                UserDefaults.standard.set(value, forKey: "theme")
                return
            }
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
        let bridge = Haptics()
        config.userContentController.add(bridge, name: "haptic")
        config.userContentController.add(bridge, name: "theme")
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
