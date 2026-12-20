import CoreGraphics
import CoreText
import Foundation

// Read display type from the local macOS font installation and export only the
// outlines used in the artwork. No font files are copied into the kit.
struct Request: Decodable {
    let content: String
    let font: String
    let size: Double
    let x: Double
    let y: Double
    let tracking: Double
}
func num(_ n: CGFloat) -> String {
    String(format: "%.2f", locale: Locale(identifier: "en_US_POSIX"), n)
}
let input = FileHandle.standardInput.readDataToEndOfFile()
let requests = try JSONDecoder().decode([Request].self, from: input)
let paths: [String] = requests.map { item in
    let font = CTFontCreateWithName(item.font as CFString, item.size, nil)
    let attributes: [NSAttributedString.Key: Any] = [
        NSAttributedString.Key(kCTFontAttributeName as String): font,
        NSAttributedString.Key(kCTKernAttributeName as String): item.tracking
    ]
    let line = CTLineCreateWithAttributedString(NSAttributedString(string: item.content, attributes: attributes))
    var path = ""
    for run in CTLineGetGlyphRuns(line) as! [CTRun] {
        let runFont = (CTRunGetAttributes(run) as NSDictionary)[kCTFontAttributeName] as! CTFont
        let count = CTRunGetGlyphCount(run)
        var glyphs = [CGGlyph](repeating: 0, count: count)
        var positions = [CGPoint](repeating: .zero, count: count)
        CTRunGetGlyphs(run, CFRange(location: 0, length: 0), &glyphs)
        CTRunGetPositions(run, CFRange(location: 0, length: 0), &positions)
        for index in 0..<count {
            let position = positions[index]
            guard let outline = CTFontCreatePathForGlyph(runFont, glyphs[index], nil) else { continue }
            func point(_ p: CGPoint) -> String {
                num(item.x + position.x + p.x) + " " + num(item.y - position.y - p.y)
            }
            outline.applyWithBlock { pointer in
                let command = pointer.pointee
                switch command.type {
                case .moveToPoint: path += "M" + point(command.points[0])
                case .addLineToPoint: path += "L" + point(command.points[0])
                case .addQuadCurveToPoint: path += "Q" + point(command.points[0]) + " " + point(command.points[1])
                case .addCurveToPoint: path += "C" + point(command.points[0]) + " " + point(command.points[1]) + " " + point(command.points[2])
                case .closeSubpath: path += "Z"
                @unknown default: break
                }
            }
        }
    }
    return path
}
FileHandle.standardOutput.write(try JSONEncoder().encode(paths))
