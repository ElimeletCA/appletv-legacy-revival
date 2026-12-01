#import <AVFoundation/AVFoundation.h>
#import <dispatch/dispatch.h>
#import "PXBackRow.h"
#import "PXScreen.h"
#include "catalogue.h"

static NSString *const LRTitle = @"Legacy Revival";

@interface LRScreen : PXScreen
@end

@implementation LRScreen {
    Catalogue _catalogue;
    AVPlayer *_player;
    AVPlayerLayer *_video;
    NSString *_error;
}

- (instancetype)init {
    self = [super init];
    if (self) {
        _catalogue = (Catalogue){CATALOGUE_LIST, 0};
        [self drawCatalogue];
    }
    return self;
}

- (void)addText:(NSString *)text at:(CGFloat)y size:(CGFloat)size color:(UIColor *)color {
    CATextLayer *label = [CATextLayer layer];
    label.frame = CGRectMake(128, y, 1664, size * 1.4);
    label.contentsScale = 2;
    label.string = text;
    label.fontSize = size;
    label.foregroundColor = color.CGColor;
    [self.layer addSublayer:label];
}

- (void)drawCatalogue {
    self.layer.sublayers = nil;
    self.layer.backgroundColor = [UIColor colorWithRed:.05 green:.09 blue:.14 alpha:1].CGColor;
    [self addText:LRTitle at:105 size:80 color:[UIColor whiteColor]];

    if (_catalogue.page == CATALOGUE_DETAIL) {
        NSString *title = [NSString stringWithUTF8String:catalogue_current(&_catalogue)->title];
        [self addText:title at:295 size:64 color:[UIColor whiteColor]];
        [self addText:@"Seleccionar para reproducir · Menú para regresar"
                   at:415 size:40 color:[UIColor lightGrayColor]];
        if (_error) [self addText:_error at:520 size:38 color:[UIColor orangeColor]];
        return;
    }

    Catalogue row = {CATALOGUE_LIST, 0};
    for (;;) {
        UIColor *color = row.index == _catalogue.index
            ? [UIColor colorWithRed:.44 green:.91 blue:.85 alpha:1] : [UIColor whiteColor];
        NSString *title = [NSString stringWithUTF8String:catalogue_current(&row)->title];
        [self addText:title at:305 + row.index * 122 size:62 color:color];
        unsigned previous = row.index;
        catalogue_handle(&row, CATALOGUE_NEXT);
        if (row.index == previous) break;
    }
}

- (void)releasePlayback {
    if (_player.currentItem) {
        [[NSNotificationCenter defaultCenter] removeObserver:self name:nil object:_player.currentItem];
    }
    [_player pause];
    _video.player = nil;
    [_video removeFromSuperlayer];
    _video = nil;
    _player = nil;
}

- (void)playbackFinished:(NSNotification *)notification {
    dispatch_async(dispatch_get_main_queue(), ^{
        if (notification.object != self->_player.currentItem) return;
        if ([notification.name isEqualToString:AVPlayerItemFailedToPlayToEndTimeNotification]) {
            self->_error = @"No se pudo reproducir la muestra.";
        }
        [self releasePlayback];
        catalogue_handle(&self->_catalogue, CATALOGUE_END);
        [self drawCatalogue];
    });
}

- (void)playSample {
    NSString *file = [NSString stringWithUTF8String:catalogue_current(&_catalogue)->media];
    NSBundle *bundle = [NSBundle bundleForClass:[LRScreen class]];
    NSURL *url = [bundle URLForResource:file.stringByDeletingPathExtension
                          withExtension:file.pathExtension subdirectory:@"Media"];
    if (!url) {
        _error = @"Falta el vídeo de prueba en el bundle.";
        catalogue_handle(&_catalogue, CATALOGUE_END);
        [self drawCatalogue];
        return;
    }
    AVPlayerItem *item = [AVPlayerItem playerItemWithURL:url];
    _player = [AVPlayer playerWithPlayerItem:item];
    _video = [AVPlayerLayer playerLayerWithPlayer:_player];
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
    [_player play];
}

- (BOOL)handleKey:(PXKey)key {
    if (_catalogue.page == CATALOGUE_PLAYBACK && (key == PXKeyPlayPause || key == PXKeySelect)) {
        if (_player.rate == 0) [_player play];
        else [_player pause];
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
    [self releasePlayback];
    [super didPop];
}

- (void)dealloc {
    [[NSNotificationCenter defaultCenter] removeObserver:self];
    [_player pause];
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
