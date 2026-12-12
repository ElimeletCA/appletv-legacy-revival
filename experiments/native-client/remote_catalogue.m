#import "remote_catalogue.h"

static BOOL LRHTTPS(NSURL *url) {
    return [url.scheme.lowercaseString isEqualToString:@"https"] &&
           url.host.length && !url.user && !url.password;
}

BOOL LRMatchesOrigin(NSURL *url, NSURL *origin) {
    return LRHTTPS(url) && LRHTTPS(origin) &&
           [url.host.lowercaseString isEqualToString:origin.host.lowercaseString] &&
           [(url.port ?: @443) isEqual:(origin.port ?: @443)];
}

static BOOL LRText(id value, NSUInteger limit) {
    return [value isKindOfClass:[NSString class]] &&
           [value length] <= limit &&
           [[value stringByTrimmingCharactersInSet:[NSCharacterSet whitespaceAndNewlineCharacterSet]] length];
}

static NSURL *LRMediaURL(id path, NSString *extension, NSURL *origin) {
    if (!LRText(path, 128)) return nil;
    NSString *pattern = [NSString stringWithFormat:@"^/media/[A-Za-z0-9_-]+\\.%@$", extension];
    NSRange range = [path rangeOfString:pattern options:NSRegularExpressionSearch];
    if (range.location != 0 || range.length != [path length]) return nil;
    NSURL *url = [[NSURL URLWithString:path relativeToURL:origin] absoluteURL];
    return LRMatchesOrigin(url, origin) ? url : nil;
}

NSArray *LRParseCatalogue(NSData *data, NSURL *origin) {
    if (!LRHTTPS(origin) || !data.length || data.length > 65536) return nil;
    id document = [NSJSONSerialization JSONObjectWithData:data options:0 error:NULL];
    if (![document isKindOfClass:[NSDictionary class]] || ![document[@"version"] isEqual:@1]) return nil;
    id items = document[@"items"];
    if (![items isKindOfClass:[NSArray class]] || [items count] != 3) return nil;

    NSMutableArray *result = [NSMutableArray arrayWithCapacity:3];
    for (id item in items) {
        if (![item isKindOfClass:[NSDictionary class]] || !LRText(item[@"title"], 80) ||
            !LRText(item[@"description"], 180)) return nil;
        NSURL *thumbnail = LRMediaURL(item[@"thumbnail"], @"jpg", origin);
        NSURL *video = LRMediaURL(item[@"video"], @"mp4", origin);
        if (!thumbnail || !video) return nil;
        [result addObject:@{@"title":item[@"title"], @"description":item[@"description"],
                            @"thumbnail":thumbnail, @"video":video}];
    }
    return [result copy];
}
