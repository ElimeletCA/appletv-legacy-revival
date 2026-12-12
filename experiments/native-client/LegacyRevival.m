#import <AVFoundation/AVFoundation.h>
#import <dispatch/dispatch.h>
#import "PXBackRow.h"
#import "PXScreen.h"
#include "catalogue.h"
#import "remote_catalogue.h"

static NSString *const LRTitle = @"Legacy Revival";
static char LRItemStatusContext;

@interface LRScreen : PXScreen
@end

@implementation LRScreen {
    Catalogue _catalogue;
    AVPlayer *_player;
    AVPlayerLayer *_video;
    NSString *_error;
    BOOL _observingStatus;
    BOOL _wantsPlayback;
    NSURL *_catalogueURL;
    NSURLSession *_session;
    NSURLSessionDataTask *_catalogueTask;
    NSURLSessionDataTask *_imageTask;
    NSArray *_remote;
    NSArray *_pendingRemote;
    BOOL _hasPendingCatalogue;
    NSString *_catalogueStatus;
    CALayer *_thumbnailLayer;
}

- (instancetype)init {
    self = [super init];
    if (self) {
        _catalogue = (Catalogue){CATALOGUE_LIST, 0};
        NSBundle *bundle = [NSBundle bundleForClass:[LRScreen class]];
        NSString *url = [bundle objectForInfoDictionaryKey:@"LRCatalogueURL"];
        if ([url isKindOfClass:[NSString class]]) _catalogueURL = [NSURL URLWithString:url];
        NSURLSessionConfiguration *config = [NSURLSessionConfiguration ephemeralSessionConfiguration];
        config.timeoutIntervalForRequest = 8;
        config.timeoutIntervalForResource = 12;
        _session = [NSURLSession sessionWithConfiguration:config];
        if (LRMatchesOrigin(_catalogueURL, _catalogueURL)) [self requestCatalogue];
        else [self drawCatalogue];
    }
    return self;
}

- (void)applyPendingCatalogue {
    if (_catalogue.page != CATALOGUE_LIST || !_hasPendingCatalogue) return;
    _remote = _pendingRemote;
    _pendingRemote = nil;
    _hasPendingCatalogue = NO;
}

- (void)requestCatalogue {
    if (!_catalogueURL || _catalogueTask) return;
    _catalogueStatus = @"Cargando catálogo HTTPS…";
    [self drawCatalogue];
    NSURL *url = _catalogueURL;
    __weak LRScreen *weakScreen = self;
    _catalogueTask = [_session dataTaskWithURL:url completionHandler:^(NSData *data, NSURLResponse *response, NSError *error) {
        NSHTTPURLResponse *http = (NSHTTPURLResponse *)response;
        NSArray *items = !error && [http isKindOfClass:[NSHTTPURLResponse class]] &&
            http.statusCode == 200 && LRMatchesOrigin(response.URL, url) ? LRParseCatalogue(data, url) : nil;
        dispatch_async(dispatch_get_main_queue(), ^{
            LRScreen *screen = weakScreen;
            if (!screen || !screen->_catalogueTask) return;
            screen->_catalogueTask = nil;
            screen->_pendingRemote = items;
            screen->_hasPendingCatalogue = YES;
            screen->_catalogueStatus = items ? @"Catálogo HTTPS · Izquierda: local · Play/Pausa: actualizar"
                : @"Sin catálogo HTTPS · Play/Pausa para reintentar";
            [screen applyPendingCatalogue];
            if (screen->_catalogue.page == CATALOGUE_LIST) [screen drawCatalogue];
        });
    }];
    [_catalogueTask resume];
}

- (void)loadThumbnail:(NSURL *)url into:(CALayer *)layer {
    NSURL *origin = _catalogueURL;
    __weak LRScreen *weakScreen = self;
    _imageTask = [_session dataTaskWithURL:url completionHandler:^(NSData *data, NSURLResponse *response, NSError *error) {
        NSHTTPURLResponse *http = (NSHTTPURLResponse *)response;
        UIImage *image = !error && [http isKindOfClass:[NSHTTPURLResponse class]] &&
            http.statusCode == 200 && LRMatchesOrigin(response.URL, origin) && data.length <= 524288
            ? [UIImage imageWithData:data] : nil;
        dispatch_async(dispatch_get_main_queue(), ^{
            LRScreen *screen = weakScreen;
            if (screen && screen->_thumbnailLayer == layer && image) layer.contents = (__bridge id)image.CGImage;
        });
    }];
    [_imageTask resume];
}

- (void)addText:(NSString *)text at:(CGFloat)y size:(CGFloat)size color:(UIColor *)color {
    CATextLayer *label = [CATextLayer layer];
    label.frame = CGRectMake(128, y, 1664, size * 1.4);
    label.contentsScale = 2;
    label.string = text;
    label.fontSize = size;
    label.truncationMode = kCATruncationEnd;
    label.foregroundColor = color.CGColor;
    [self.layer addSublayer:label];
}

- (void)drawCatalogue {
    [_imageTask cancel];
    _imageTask = nil;
    _thumbnailLayer = nil;
    self.layer.sublayers = nil;
    self.layer.backgroundColor = [UIColor colorWithRed:.05 green:.09 blue:.14 alpha:1].CGColor;
    [self addText:LRTitle at:105 size:80 color:[UIColor whiteColor]];

    if (_catalogue.page == CATALOGUE_DETAIL) {
        NSDictionary *entry = _remote[_catalogue.index];
        NSString *title = entry[@"title"] ?: [NSString stringWithUTF8String:catalogue_current(&_catalogue)->title];
        [self addText:title at:295 size:64 color:[UIColor whiteColor]];
        [self addText:@"Seleccionar para reproducir · Menú para regresar"
                   at:415 size:40 color:[UIColor lightGrayColor]];
        if (_error) [self addText:_error at:520 size:38 color:[UIColor orangeColor]];
        if (entry) {
            [self addText:entry[@"description"] at:625 size:36 color:[UIColor lightGrayColor]];
            _thumbnailLayer = [CALayer layer];
            _thumbnailLayer.frame = CGRectMake(128, 715, 320, 180);
            _thumbnailLayer.contentsGravity = kCAGravityResizeAspect;
            [self.layer addSublayer:_thumbnailLayer];
            [self loadThumbnail:entry[@"thumbnail"] into:_thumbnailLayer];
        }
        return;
    }

    if (_catalogueStatus) [self addText:_catalogueStatus at:780 size:38 color:[UIColor lightGrayColor]];
    if (!_remote) [self addText:@"Catálogo local" at:850 size:36 color:[UIColor lightGrayColor]];
    Catalogue row = {CATALOGUE_LIST, 0};
    for (;;) {
        UIColor *color = row.index == _catalogue.index
            ? [UIColor colorWithRed:.44 green:.91 blue:.85 alpha:1] : [UIColor whiteColor];
        NSString *title = _remote[row.index][@"title"] ?: [NSString stringWithUTF8String:catalogue_current(&row)->title];
        [self addText:title at:305 + row.index * 122 size:62 color:color];
        unsigned previous = row.index;
        catalogue_handle(&row, CATALOGUE_NEXT);
        if (row.index == previous) break;
    }
}

- (void)releasePlayback {
    if (_observingStatus) {
        [_player.currentItem removeObserver:self forKeyPath:@"status" context:&LRItemStatusContext];
        _observingStatus = NO;
    }
    if (_player.currentItem) {
        [[NSNotificationCenter defaultCenter] removeObserver:self name:nil object:_player.currentItem];
    }
    [_player pause];
    _video.player = nil;
    [_video removeFromSuperlayer];
    _video = nil;
    _player = nil;
}

- (void)finishItem:(AVPlayerItem *)item error:(NSString *)error {
    dispatch_async(dispatch_get_main_queue(), ^{
        if (item != self->_player.currentItem) return;
        self->_error = error;
        [self releasePlayback];
        catalogue_handle(&self->_catalogue, CATALOGUE_END);
        [self drawCatalogue];
    });
}

- (void)playbackFinished:(NSNotification *)notification {
    BOOL failed = [notification.name isEqualToString:AVPlayerItemFailedToPlayToEndTimeNotification];
    [self finishItem:notification.object error:failed ? @"No se pudo reproducir la muestra." : nil];
}

- (void)observeValueForKeyPath:(NSString *)keyPath ofObject:(id)object
                       change:(NSDictionary *)change context:(void *)context {
    if (context != &LRItemStatusContext) {
        [super observeValueForKeyPath:keyPath ofObject:object change:change context:context];
        return;
    }
    AVPlayerItem *item = object;
    if (item.status == AVPlayerItemStatusFailed) {
        [self finishItem:item error:@"No se pudo abrir el vídeo de prueba."];
    }
}

- (void)playSample {
    NSString *file = [NSString stringWithUTF8String:catalogue_current(&_catalogue)->media];
    NSBundle *bundle = [NSBundle bundleForClass:[LRScreen class]];
    NSURL *url = _remote[_catalogue.index][@"video"] ?: [bundle URLForResource:file.stringByDeletingPathExtension
                          withExtension:file.pathExtension subdirectory:@"Media"];
    if (!url) {
        _error = @"Falta el vídeo de prueba en el bundle.";
        catalogue_handle(&_catalogue, CATALOGUE_END);
        [self drawCatalogue];
        return;
    }
    [_imageTask cancel];
    _thumbnailLayer = nil;
    AVPlayerItem *item = [AVPlayerItem playerItemWithURL:url];
    _player = item ? [AVPlayer playerWithPlayerItem:item] : nil;
    _video = _player ? [AVPlayerLayer playerLayerWithPlayer:_player] : nil;
    if (!_video) {
        [self releasePlayback];
        _error = @"No se pudo inicializar el reproductor.";
        catalogue_handle(&_catalogue, CATALOGUE_END);
        [self drawCatalogue];
        return;
    }
    _video.frame = self.layer.bounds;
    _video.videoGravity = AVLayerVideoGravityResizeAspect;
    self.layer.sublayers = nil;
    self.layer.backgroundColor = [UIColor blackColor].CGColor;
    [self.layer addSublayer:_video];
    NSNotificationCenter *center = [NSNotificationCenter defaultCenter];
    [center addObserver:self selector:@selector(playbackFinished:)
                   name:AVPlayerItemDidPlayToEndTimeNotification object:item];
    [center addObserver:self selector:@selector(playbackFinished:)
                   name:AVPlayerItemFailedToPlayToEndTimeNotification object:item];
    _observingStatus = YES;
    [item addObserver:self forKeyPath:@"status" options:NSKeyValueObservingOptionInitial
              context:&LRItemStatusContext];
    _wantsPlayback = YES;
    [_player play];
}

- (BOOL)handleKey:(PXKey)key {
    if (_catalogue.page == CATALOGUE_PLAYBACK && (key == PXKeyPlayPause || key == PXKeySelect)) {
        _wantsPlayback = !_wantsPlayback;
        if (_wantsPlayback) [_player play];
        else [_player pause];
        return YES;
    }
    if (_catalogue.page == CATALOGUE_LIST && key == PXKeyLeft && _remote && !_catalogueTask) {
        _remote = nil;
        _catalogueStatus = @"Play/Pausa para volver al catálogo HTTPS";
        [self drawCatalogue];
        return YES;
    }
    if (_catalogue.page == CATALOGUE_LIST && key == PXKeyPlayPause && _catalogueURL) {
        [self requestCatalogue];
        return YES;
    }
    CatalogueInput input;
    switch (key) {
        case PXKeyUp: input = CATALOGUE_PREVIOUS; break;
        case PXKeyDown: input = CATALOGUE_NEXT; break;
        case PXKeySelect: input = CATALOGUE_SELECT; break;
        case PXKeyMenu:
            if (_catalogue.page == CATALOGUE_LIST) return NO;
            input = CATALOGUE_BACK;
            break;
        default: return NO;
    }
    CataloguePage previous = _catalogue.page;
    catalogue_handle(&_catalogue, input);
    [self applyPendingCatalogue];
    if (_catalogue.page == CATALOGUE_PLAYBACK) {
        if (previous != CATALOGUE_PLAYBACK) [self playSample];
        return YES;
    }
    if (previous == CATALOGUE_PLAYBACK) [self releasePlayback];
    _error = nil;
    [self drawCatalogue];
    return YES;
}

- (void)didPop {
    [_catalogueTask cancel];
    _catalogueTask = nil;
    [_imageTask cancel];
    _thumbnailLayer = nil;
    [_session invalidateAndCancel];
    [self releasePlayback];
    [super didPop];
}

- (void)dealloc {
    [_session invalidateAndCancel];
    [self releasePlayback];
}
@end

@interface LRApplianceTemplate : NSObject
@end

@implementation LRApplianceTemplate
- (id)rootController {
    if (!objc_getClass("BRController")) return nil;
    return PXHostControllerForScreen([[LRScreen alloc] init]);
}
- (id)applianceController { return [self rootController]; }
- (id)controllerForIdentifier:(id)identifier args:(id)args {
    (void)identifier;
    (void)args;
    return [self rootController];
}
- (id)applianceCategories {
    id category = [PXCls("BRApplianceCategory") categoryWithName:LRTitle
                                                    identifier:@"legacy-revival" preferredOrder:0.0f];
    return category ? @[category] : @[];
}
@end

__attribute__((constructor)) static void LRRegisterAppliance(void) {
    @autoreleasepool {
        const char *base = objc_getClass("BRBaseAppliance") ? "BRBaseAppliance" : "BRAppliance";
        if (objc_getClass(base)) PXCreateSubclass("LRAppliance", base, [LRApplianceTemplate class]);
    }
}
