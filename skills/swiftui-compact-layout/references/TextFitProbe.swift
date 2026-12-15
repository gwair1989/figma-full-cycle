#if DEBUG
import SwiftUI

@available(iOS 18, macOS 15, tvOS 18, watchOS 11, visionOS 2, *)
struct TextFitProbe: ViewModifier {
    let label: String

    func body(content: Content) -> some View {
        content.overlayPreferenceValue(Text.LayoutKey.self) { layouts in
            let summary = layouts.map {
                "lines=\($0.layout.count) truncated=\($0.layout.isTruncated)"
            }.joined(separator: ", ")
            Color.clear
                .allowsHitTesting(false)
                .accessibilityHidden(true)
                .onChange(of: summary, initial: true) { _, value in
                    print("[TextFit] \(label) \(value)")
                }
        }
    }
}
#endif
