#import "remote_catalogue.h"
#include <assert.h>

int main(int argc, const char *argv[]) {
    @autoreleasepool {
        assert(argc == 2);
        NSURL *origin = [NSURL URLWithString:@"https://catalogue.example.invalid/catalogue.json"];
        NSData *data = [NSData dataWithContentsOfFile:[NSString stringWithUTF8String:argv[1]]];
        NSArray *items = LRParseCatalogue(data, origin);
        assert(items.count == 3);
        assert([items[0][@"video"] isEqual:[NSURL URLWithString:@"https://catalogue.example.invalid/media/480p.mp4"]]);
        assert([items[2][@"thumbnail"] isEqual:[NSURL URLWithString:@"https://catalogue.example.invalid/media/1080p.jpg"]]);
        assert([items[0][@"description"] length] > 0);
        NSString *json = [[NSString alloc] initWithData:data encoding:NSUTF8StringEncoding];
        for (NSString *badPath in @[@"http://example.invalid/480p.mp4", @"//example.invalid/480p.mp4",
                                     @"/media/../480p.mp4", @"/media/480p.mp4?token=x"]) {
            NSData *bad = [[json stringByReplacingOccurrencesOfString:@"/media/480p.mp4" withString:badPath]
                          dataUsingEncoding:NSUTF8StringEncoding];
            assert(!LRParseCatalogue(bad, origin));
        }
        assert(!LRParseCatalogue([@"[]" dataUsingEncoding:NSUTF8StringEncoding], origin));
        assert(!LRParseCatalogue(data, [NSURL URLWithString:@"http://catalogue.example.invalid"]));
        assert(!LRMatchesOrigin([NSURL URLWithString:@"https://catalogue.example.invalid:8443"], origin));
        assert(!LRMatchesOrigin([NSURL URLWithString:@"https://other.example.invalid"], origin));
        assert(LRMatchesOrigin([NSURL URLWithString:@"https://catalogue.example.invalid:443/media/480p.mp4"], origin));
    }
}
