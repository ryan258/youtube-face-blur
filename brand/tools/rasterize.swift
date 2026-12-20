import AppKit
import ImageIO
import UniformTypeIdentifiers

struct RasterJob: Decodable {
    let source: String
    let destination: String
    let width: Int
    let height: Int
    let opaque: Bool
}

enum ExportError: Error {
    case unreadableSVG(String)
    case invalidCanvas(String)
    case failedPNG(String)
}

func rasterize(_ job: RasterJob) throws {
    let source = URL(fileURLWithPath: job.source)
    let destination = URL(fileURLWithPath: job.destination)
    guard let image = NSImage(contentsOf: source), image.isValid else {
        throw ExportError.unreadableSVG(job.source)
    }

    let alpha = job.opaque ? CGImageAlphaInfo.noneSkipLast : .premultipliedLast
    guard let space = CGColorSpace(name: CGColorSpace.sRGB),
          let context = CGContext(data: nil, width: job.width, height: job.height,
                                  bitsPerComponent: 8, bytesPerRow: 0, space: space,
                                  bitmapInfo: alpha.rawValue) else {
        throw ExportError.invalidCanvas(job.destination)
    }

    let bounds = CGRect(x: 0, y: 0, width: job.width, height: job.height)
    if job.opaque {
        context.setFillColor(CGColor(red: 1, green: 1, blue: 1, alpha: 1))
        context.fill(bounds)
    }

    // Draw the native SVG representation in an offscreen bitmap context.
    NSGraphicsContext.saveGraphicsState()
    NSGraphicsContext.current = NSGraphicsContext(cgContext: context, flipped: false)
    image.draw(in: bounds, from: .zero, operation: .sourceOver, fraction: 1,
               respectFlipped: false, hints: [.interpolation: NSImageInterpolation.high])
    NSGraphicsContext.restoreGraphicsState()

    guard let bitmap = context.makeImage(),
          let writer = CGImageDestinationCreateWithURL(destination as CFURL,
                                                       UTType.png.identifier as CFString, 1, nil) else {
        throw ExportError.failedPNG(job.destination)
    }
    CGImageDestinationAddImage(writer, bitmap, nil)
    guard CGImageDestinationFinalize(writer) else {
        throw ExportError.failedPNG(job.destination)
    }
}

do {
    let jobs = try JSONDecoder().decode([RasterJob].self, from: FileHandle.standardInput.readDataToEndOfFile())
    for job in jobs {
        try rasterize(job)
    }
} catch {
    FileHandle.standardError.write(Data("Cuehush raster export failed: \(error)\n".utf8))
    exit(EXIT_FAILURE)
}
