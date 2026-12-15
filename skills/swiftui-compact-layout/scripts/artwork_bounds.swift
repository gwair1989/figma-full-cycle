// Read-only macOS probe. Compare alpha or contrast against a clear left edge.
import Foundation
import ImageIO
import CoreGraphics

func fail(_ message: String) -> Never {
    FileHandle.standardError.write(Data((message + "\n").utf8))
    exit(2)
}

struct Bounds {
    var left = Int.max, top = Int.max, right = 0, bottom = 0

    mutating func include(_ x: Int, _ y: Int) {
        left = min(left, x)
        top = min(top, y)
        right = max(right, x + 1)
        bottom = max(bottom, y + 1)
    }

    var result: String {
        right == 0 ? "empty" : "[\(left), \(top), \(right), \(bottom)]"
    }
}

let args = CommandLine.arguments
guard args.count == 2 || args.count == 6 else {
    fail("Usage: swift artwork_bounds.swift FILE [X Y WIDTH HEIGHT]  (pixels)")
}
let url = URL(fileURLWithPath: args[1])
guard let source = CGImageSourceCreateWithURL(url as CFURL, nil),
      let image = CGImageSourceCreateImageAtIndex(source, 0, nil) else {
    fail("Cannot read image")
}
let contrast = args.count == 6
let rect = contrast ? args.dropFirst(2).compactMap { Int($0) } : [0, 0, image.width, image.height]
guard rect.count == 4, rect[0] >= 0, rect[1] >= 0, rect[2] > 0, rect[3] > 0,
      rect[2] <= image.width - rect[0], rect[3] <= image.height - rect[1],
      rect[2] <= 32_000_000 / rect[3] else {
    fail("Expected an in-bounds pixel region up to 32 megapixels")
}
let x0 = rect[0], y0 = rect[1], w = rect[2], h = rect[3]
guard let region = image.cropping(to: CGRect(x: x0, y: y0, width: w, height: h)),
      let space = CGColorSpace(name: CGColorSpace.sRGB),
      let context = CGContext(data: nil, width: w, height: h, bitsPerComponent: 8,
                              bytesPerRow: 4 * w, space: space,
                              bitmapInfo: CGImageAlphaInfo.premultipliedLast.rawValue |
                                CGBitmapInfo.byteOrder32Big.rawValue),
      let pixels = context.data?.assumingMemoryBound(to: UInt8.self) else {
    fail("Cannot inspect pixel data")
}
context.draw(region, in: CGRect(x: 0, y: 0, width: w, height: h))
defer { withExtendedLifetime(context) {} }
var faint = Bounds(), strong = Bounds()
var opaque = true
for y in 0..<h {
    let row = pixels.advanced(by: 4 * w * y)
    for x in 0..<w {
        let pixel = row.advanced(by: 4 * x)
        let alpha = Int(pixel[3])
        if alpha != 255 { opaque = false }
        var signal = alpha
        if contrast {
            signal = 0
            for channel in 0..<3 {
                signal = max(signal, abs(Int(pixel[channel]) - Int(row[channel])))
            }
        }
        if signal > 15 { faint.include(x + x0, y + y0) }
        if signal > 60 { strong.include(x + x0, y + y0) }
    }
}
if contrast && !opaque { fail("Contrast mode requires an opaque region") }
if !contrast && opaque { fail("Opaque image. Supply a region with a clear left edge.") }
print(contrast ? "row contrast" : "alpha", "bounds in px [left, top, right, bottom)")
print(">15", faint.result)
print(">60", strong.result)
