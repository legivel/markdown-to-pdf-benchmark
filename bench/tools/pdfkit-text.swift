// Text of every page as macOS PDFKit (the framework Preview uses) extracts it; pages separated by a form feed.
// Build: swiftc -O tools/pdfkit-text.swift -o .build/pdfkit-text   Usage: pdfkit-text <file.pdf>
import Foundation
import PDFKit

guard CommandLine.arguments.count == 2, let doc = PDFDocument(url: URL(fileURLWithPath: CommandLine.arguments[1])) else {
    FileHandle.standardError.write("usage: pdfkit-text <file.pdf>\n".data(using: .utf8)!)
    exit(2)
}
var out = ""
for i in 0..<doc.pageCount {
    out += (doc.page(at: i)?.string ?? "") + "\u{0C}"
}
FileHandle.standardOutput.write(out.data(using: .utf8)!)
