import 'dart:convert';
import 'dart:typed_data';
import 'dart:ui' as ui;

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:jexfyz_cooler/jex_animated_glyph.dart';
import 'package:jexfyz_cooler/jex_animated_icon.dart';
import 'package:phosphor_icons/phosphor_icons.dart';

void main() {
  testWidgets('Home status icon family matches the dark theme golden', (
    tester,
  ) async {
    final previousComparator = goldenFileComparator;
    goldenFileComparator = _HomeGoldenCaptureComparator(
      previousComparator,
      theme: 'DARK',
    );
    try {
      await tester.pumpWidget(_homeIconFixture(dark: true));
      await tester.pump();
      await expectLater(
        find.byKey(const ValueKey<String>('home-status-icon-family')),
        matchesGoldenFile('goldens/home_status_icons_dark.png'),
      );
    } finally {
      goldenFileComparator = previousComparator;
    }
  });

  testWidgets('Home status icon family matches the light theme golden', (
    tester,
  ) async {
    final previousComparator = goldenFileComparator;
    goldenFileComparator = _HomeGoldenCaptureComparator(
      previousComparator,
      theme: 'LIGHT',
    );
    try {
      await tester.pumpWidget(_homeIconFixture(dark: false));
      await tester.pump();
      await expectLater(
        find.byKey(const ValueKey<String>('home-status-icon-family')),
        matchesGoldenFile('goldens/home_status_icons_light.png'),
      );
    } finally {
      goldenFileComparator = previousComparator;
    }
  });

  testWidgets('Home metric and action icons fit compact and standard sizes', (
    tester,
  ) async {
    for (final size in <double>[26, 32]) {
      await tester.pumpWidget(_homeIconFixture(dark: true, glyphSize: size));
      await tester.pump();

      expect(find.byType(JexAnimatedIcon), findsNWidgets(8));
      expect(find.byType(JexAnimatedGlyph), findsOneWidget);
      final voltageWidget = tester.widget<JexAnimatedIcon>(
        find.byWidgetPredicate(
          (widget) =>
              widget is JexAnimatedIcon &&
              widget.kind == JexAnimatedIconKind.voltage,
        ),
      );
      expect(voltageWidget.size, 26);
      for (var index = 0; index < 7; index++) {
        final row = find.byKey(ValueKey<String>('home-metric-$index'));
        expect(row, findsOneWidget);
        expect(tester.getSize(row).height, 45);
      }
      expect(
        tester.takeException(),
        isNull,
        reason: 'All Home icons must render at $size dp without overflow.',
      );
    }
  });

  testWidgets(
    'Voltage 26 dp rendered bounds are centered and preserve the tall bolt optical ratio',
    (tester) async {
      final previousComparator = goldenFileComparator;
      const metricKinds = <JexAnimatedIconKind>[
        JexAnimatedIconKind.battery,
        JexAnimatedIconKind.hotside,
        JexAnimatedIconKind.voltage,
        JexAnimatedIconKind.adaptive,
        JexAnimatedIconKind.peltier,
        JexAnimatedIconKind.fan,
        JexAnimatedIconKind.speed,
      ];
      const peerKinds = <JexAnimatedIconKind>[
        JexAnimatedIconKind.battery,
        JexAnimatedIconKind.hotside,
        JexAnimatedIconKind.adaptive,
        JexAnimatedIconKind.peltier,
        JexAnimatedIconKind.fan,
        JexAnimatedIconKind.speed,
      ];

      try {
        for (final dark in <bool>[true, false]) {
          final boundsByKind = <JexAnimatedIconKind, Rect>{};
          for (final kind in metricKinds) {
            await tester.pumpWidget(
              _homeMetricRasterSurface(kind: kind, dark: dark),
            );
            await tester.pump();

            final rasterTile = find.byKey(
              const ValueKey<String>('home-metric-raster-tile'),
            );
            final rasterBoundary = find.byKey(
              const ValueKey<String>('home-metric-raster-boundary'),
            );
            const viewportSize = 26.0;
            expect(rasterTile, findsOneWidget);
            expect(tester.getSize(rasterTile), const Size(38, 38));
            expect(rasterBoundary, findsOneWidget);
            expect(tester.getSize(rasterBoundary), Size.square(viewportSize));

            goldenFileComparator = _HomeMetricRasterComparator(
              Uri.parse('file:///jex_animated_icon_test.dart'),
              kind: kind,
              dark: dark,
              viewportSize: viewportSize,
              boundsByKind: boundsByKind,
            );
            await expectLater(
              find.byKey(const ValueKey<String>('home-metric-raster-boundary')),
              matchesGoldenFile(Uri.parse('je-home-metric://${kind.name}')),
            );
          }

          final voltageBounds = boundsByKind[JexAnimatedIconKind.voltage]!;
          final peerWidths = peerKinds
              .map((kind) => boundsByKind[kind]!.width)
              .toList(growable: false);
          final peerHeights = peerKinds
              .map((kind) => boundsByKind[kind]!.height)
              .toList(growable: false);
          final medianWidth = _medianMetric(peerWidths);
          final medianHeight = _medianMetric(peerHeights);
          final widthRatio = voltageBounds.width / medianWidth;
          final heightRatio = voltageBounds.height / medianHeight;

          debugPrint(
            'HOME_PEER_RASTER_SUMMARY theme=${dark ? 'dark' : 'light'} '
            'dpr=1.0 voltage_viewport=26dp '
            'voltage=${voltageBounds.width.toStringAsFixed(2)}x'
            '${voltageBounds.height.toStringAsFixed(2)}dp '
            'peer_median=${medianWidth.toStringAsFixed(2)}x'
            '${medianHeight.toStringAsFixed(2)}dp '
            'ratio=${widthRatio.toStringAsFixed(4)}x'
            '${heightRatio.toStringAsFixed(4)}',
          );
          for (final kind in <JexAnimatedIconKind>[
            JexAnimatedIconKind.adaptive,
            JexAnimatedIconKind.peltier,
            JexAnimatedIconKind.fan,
          ]) {
            final peer = boundsByKind[kind]!;
            debugPrint(
              'HOME_PEER_RASTER_DETAIL theme=${dark ? 'dark' : 'light'} '
              'peer=${kind.name} '
              'bounds=${peer.width.toStringAsFixed(2)}x'
              '${peer.height.toStringAsFixed(2)}dp '
              'voltage_ratio=${(voltageBounds.width / peer.width).toStringAsFixed(4)}x'
              '${(voltageBounds.height / peer.height).toStringAsFixed(4)}',
            );
          }

          final voltageTileBounds = voltageBounds.shift(const Offset(6, 6));
          expect(
            voltageTileBounds.center.dx,
            closeTo(19.0, .5),
            reason: 'Voltage must be centered within the 38 dp tile.',
          );
          expect(
            voltageTileBounds.center.dy,
            closeTo(19.0, .5),
            reason: 'Voltage must be centered within the 38 dp tile.',
          );
          expect(voltageBounds.left, greaterThan(0));
          expect(voltageBounds.top, greaterThan(0));
          expect(voltageBounds.right, lessThan(26));
          expect(voltageBounds.bottom, lessThan(26));
          expect(
            widthRatio,
            inInclusiveRange(0.65, 0.95),
            reason:
                'The tall legacy bolt keeps a narrower width than the six-peer median in ${dark ? 'dark' : 'light'} mode.',
          );
          expect(
            heightRatio,
            inInclusiveRange(0.95, 1.30),
            reason:
                'The restored tall bolt remains vertically readable against the six-peer median in ${dark ? 'dark' : 'light'} mode.',
          );
        }
      } finally {
        goldenFileComparator = previousComparator;
      }
      expect(tester.takeException(), isNull);
    },
  );

  test('Voltage bolt restores the tall legacy silhouette and inset relief', () {
    const size = 26.0;
    final bolt = jexVoltageBoltPath(size);
    final bounds = bolt.getBounds();
    expect(bounds.width / size, closeTo(.64, .0001));
    expect(bounds.height / size, closeTo(.855, .0001));
    expect(bounds.width / bounds.height, closeTo(.64 / .855, .0001));

    final relief = jexVoltageBoltCorePath(size);
    final reliefMetric = relief.computeMetrics().single;
    for (var index = 0; index <= 16; index++) {
      final point = reliefMetric
          .getTangentForOffset(reliefMetric.length * index / 16)!
          .position;
      expect(
        bolt.contains(point),
        isTrue,
        reason: 'The inset red relief must remain fully inside the bolt.',
      );
    }
  });

  test('Voltage internal energy pulse advances inside the bolt and wraps continuously', () {
    const size = 26.0;
    final bolt = jexVoltageBoltPath(size);
    final energyPath = jexVoltageEnergyPath(size);
    final sourceMetric = energyPath.computeMetrics().single;
    expect(sourceMetric.isClosed, isFalse);

    final metric = JexVoltageEnergyMetric(
      length: sourceMetric.length,
      extractPath: sourceMetric.extractPath,
    );
    expect(metric.length, greaterThan(0));

    ui.PathMetric pulseMetric(double phase) {
      final pulse = jexVoltageEnergyPulsePath(
        metric: metric,
        progress: phase,
        strength: .8,
      );
      expect(pulse, isNotNull, reason: 'phase=$phase');
      final contours = pulse!.computeMetrics().toList();
      expect(contours, hasLength(1), reason: 'phase=$phase');
      expect(contours.single.length, greaterThan(0), reason: 'phase=$phase');
      for (var index = 0; index <= 8; index++) {
        final offset = contours.single.length * index / 8;
        final tangent = contours.single.getTangentForOffset(offset);
        expect(tangent, isNotNull, reason: 'phase=$phase offset=$offset');
        expect(
          bolt.contains(tangent!.position),
          isTrue,
          reason:
              'The energy filament must stay inside the bolt at phase=$phase',
        );
      }
      return contours.single;
    }

    Offset pulseCenter(double phase) {
      final pulse = pulseMetric(phase);
      return pulse.getTangentForOffset(pulse.length / 2)!.position;
    }

    for (final phase in <double>[0.0, .000001, .25, .5, .75, .999999, 1.0]) {
      pulseMetric(phase);
    }

    final start = pulseCenter(0.0);
    final early = pulseCenter(.25);
    final turnaround = pulseCenter(.5);
    final beforeWrap = pulseCenter(.999999);
    final afterWrap = pulseCenter(.000001);
    final end = pulseCenter(1.0);
    expect((start - early).distance, greaterThan(3));
    expect((early - turnaround).distance, greaterThan(3));
    expect((beforeWrap - afterWrap).distance, lessThan(.001));
    expect((start - end).distance, lessThan(1e-6));

    expect(
      jexVoltageEnergyPulsePath(
        metric: metric,
        progress: double.nan,
        strength: .8,
      ),
      isNull,
    );
    expect(
      jexVoltageEnergyPulsePath(metric: metric, progress: .5, strength: 0),
      isNull,
    );
    expect(
      jexVoltageEnergyPulsePath(
        metric: JexVoltageEnergyMetric(
          length: 0,
          extractPath: (_, _) => Path(),
        ),
        progress: .5,
        strength: .8,
      ),
      isNull,
    );
  });

  test('Voltage accent mapping and unknown-value level remain unchanged', () {
    expect(jexVoltageIndicatorColor('5V'), const Color(0xFFFF4D5A));
    expect(jexVoltageIndicatorColor('9V'), const Color(0xFF52E6A2));
    expect(jexVoltageIndicatorColor('12V'), const Color(0xFF4D8CFF));
    expect(jexVoltageEnergyLevel('--'), 0);
  });

  testWidgets(
    'Voltage phase loop remains state-gated at the compact Home size',
    (tester) async {
      Widget surface({
        required bool connected,
        required bool known,
        bool disableAnimations = false,
      }) {
        return Directionality(
          textDirection: TextDirection.ltr,
          child: MediaQuery(
            data: MediaQueryData(
              size: const Size(100, 100),
              disableAnimations: disableAnimations,
            ),
            child: SizedBox(
              width: 38,
              height: 38,
              child: Center(
                child: JexAnimatedIcon(
                  kind: JexAnimatedIconKind.voltage,
                  color: const Color(0xFF4D8CFF),
                  size: 26,
                  connected: connected,
                  active: connected && known,
                  valueKnown: known,
                  continuousLoop: true,
                ),
              ),
            ),
          ),
        );
      }

      await tester.pumpWidget(surface(connected: true, known: true));
      expect(tester.binding.transientCallbackCount, greaterThan(0));
      await tester.pump(const Duration(milliseconds: 250));
      expect(tester.binding.transientCallbackCount, greaterThan(0));

      await tester.pumpWidget(surface(connected: false, known: false));
      expect(tester.binding.transientCallbackCount, 0);
      await tester.pump(const Duration(seconds: 2));
      expect(tester.binding.transientCallbackCount, 0);

      await tester.pumpWidget(surface(connected: true, known: false));
      // A reconnect may finish its one-shot state settle; the loop must stay stopped.
      await tester.pump(const Duration(milliseconds: 300));
      expect(tester.binding.transientCallbackCount, 0);

      await tester.pumpWidget(
        surface(connected: true, known: true, disableAnimations: true),
      );
      expect(tester.binding.transientCallbackCount, 0);
      await tester.pumpWidget(const SizedBox.shrink());
      expect(tester.takeException(), isNull);
    },
  );
}

class _HomeGoldenCaptureComparator implements GoldenFileComparator {
  _HomeGoldenCaptureComparator(this._delegate, {required this.theme});

  final GoldenFileComparator _delegate;
  final String theme;

  @override
  Uri getTestUri(Uri key, int? version) =>
      _delegate.getTestUri(key, version);

  @override
  Future<bool> compare(Uint8List imageBytes, Uri golden) async {
    final encoded = base64Encode(imageBytes);
    print('JE_HOME_GOLDEN_${theme}_BEGIN');
    for (var offset = 0; offset < encoded.length; offset += 3000) {
      final end = offset + 3000 < encoded.length
          ? offset + 3000
          : encoded.length;
      print('JE_HOME_GOLDEN_${theme}_CHUNK_${offset ~/ 3000}:');
      print(encoded.substring(offset, end));
    }
    print('JE_HOME_GOLDEN_${theme}_END');
    return _delegate.compare(imageBytes, golden);
  }

  @override
  Future<void> update(Uri golden, Uint8List imageBytes) {
    return _delegate.update(golden, imageBytes);
  }
}

class _HomeMetricRasterComparator extends LocalFileComparator {
  _HomeMetricRasterComparator(
    super.testFile, {
    required this.kind,
    required this.dark,
    required this.viewportSize,
    required this.boundsByKind,
  });

  final JexAnimatedIconKind kind;
  final bool dark;
  final double viewportSize;
  final Map<JexAnimatedIconKind, Rect> boundsByKind;

  @override
  Future<bool> compare(Uint8List imageBytes, Uri golden) async {
    // This comparator consumes the actual Flutter-rendered boundary PNG. Each
    // icon is captured alone, so tile borders and tile background cannot inflate
    // the foreground glyph's measured bounds.
    final codec = await ui.instantiateImageCodec(imageBytes);
    try {
      final frame = await codec.getNextFrame();
      final raster = frame.image;
      try {
        final data = await raster.toByteData(
          format: ui.ImageByteFormat.rawRgba,
        );
        if (data == null) {
          throw StateError('Home metric raster decoding returned no bytes.');
        }
        final bytes = data.buffer.asUint8List(
          data.offsetInBytes,
          data.lengthInBytes,
        );
        var minX = raster.width;
        var minY = raster.height;
        var maxX = -1;
        var maxY = -1;
        for (var y = 0; y < raster.height; y++) {
          for (var x = 0; x < raster.width; x++) {
            final alpha = bytes[(y * raster.width + x) * 4 + 3];
            if (alpha <= 12) continue;
            if (x < minX) minX = x;
            if (x > maxX) maxX = x;
            if (y < minY) minY = y;
            if (y > maxY) maxY = y;
          }
        }

        expect(raster.width, viewportSize.round());
        expect(raster.height, viewportSize.round());
        expect(maxX, greaterThanOrEqualTo(minX));
        expect(maxY, greaterThanOrEqualTo(minY));
        final pixelsPerDp = raster.width / viewportSize;
        final bounds = Rect.fromLTRB(
          minX / pixelsPerDp,
          minY / pixelsPerDp,
          (maxX + 1) / pixelsPerDp,
          (maxY + 1) / pixelsPerDp,
        );
        // All Home glyphs use their production 26 dp viewports. The 38 dp tile
        // is measured separately so borders and surface cannot inflate bounds.
        boundsByKind[kind] = bounds;
        debugPrint(
          'HOME_PEER_RASTER theme=${dark ? 'dark' : 'light'} dpr=1.0 '
          'kind=${kind.name} viewport=${viewportSize.toStringAsFixed(0)}dp '
          'pixels=${raster.width}x${raster.height} '
          'bounds=${bounds.width.toStringAsFixed(2)}x'
          '${bounds.height.toStringAsFixed(2)}dp '
          'center=${bounds.center.dx.toStringAsFixed(2)},'
          '${bounds.center.dy.toStringAsFixed(2)}',
        );
      } finally {
        raster.dispose();
      }
    } finally {
      codec.dispose();
    }
    return true;
  }
}

double _medianMetric(List<double> values) {
  final sorted = List<double>.of(values)..sort();
  if (sorted.length.isOdd) return sorted[sorted.length ~/ 2];
  final upper = sorted.length ~/ 2;
  return (sorted[upper - 1] + sorted[upper]) / 2;
}

Widget _homeMetricRasterSurface({
  required JexAnimatedIconKind kind,
  required bool dark,
}) {
  const backgroundDark = Color(0xFF101319);
  const backgroundLight = Color(0xFFF4F6F9);
  final background = dark ? backgroundDark : backgroundLight;
  final glyph = _homeMetricRasterGlyph(kind: kind, dark: dark);

  return Directionality(
    textDirection: TextDirection.ltr,
    child: MediaQuery(
      data: const MediaQueryData(
        size: Size(100, 100),
        devicePixelRatio: 1,
        disableAnimations: true,
      ),
      child: ColoredBox(
        color: background,
        child: Center(
          child: SizedBox(
            key: const ValueKey<String>('home-metric-raster-tile'),
            width: 38,
            height: 38,
            child: Center(
              child: RepaintBoundary(
                key: const ValueKey<String>('home-metric-raster-boundary'),
                child: SizedBox(width: 26, height: 26, child: glyph),
              ),
            ),
          ),
        ),
      ),
    ),
  );
}

JexAnimatedIcon _homeMetricRasterGlyph({
  required JexAnimatedIconKind kind,
  required bool dark,
}) {
  const backgroundLight = Color(0xFFF4F6F9);
  Color accent;
  double level = 1;
  bool continuousLoop = true;

  switch (kind) {
    case JexAnimatedIconKind.battery:
      accent = jexThermalBatteryColor('35°C');
      level = jexThermalBatteryLevel('35°C');
      continuousLoop = false;
    case JexAnimatedIconKind.hotside:
      accent = jexHotsideTemperatureColor('38°C', hotLimit: 55);
      level = jexTemperatureIndicatorLevel(
        '38°C',
        minC: 30,
        maxC: 55,
        fallback: 0,
      );
      continuousLoop = false;
    case JexAnimatedIconKind.voltage:
      accent = jexVoltageIndicatorColor('12V');
      level = jexVoltageEnergyLevel('12V');
    case JexAnimatedIconKind.adaptive:
      accent = const Color(0xFFC05BFF);
    case JexAnimatedIconKind.peltier:
      accent = const Color(0xFF18DFFF);
    case JexAnimatedIconKind.fan:
      accent = const Color(0xFF38E3AD);
      level = .72;
    case JexAnimatedIconKind.speed:
      accent = const Color(0xFFFFCD38);
      level = .72;
    case JexAnimatedIconKind.led:
    case JexAnimatedIconKind.bluetooth:
    case JexAnimatedIconKind.generic:
      throw ArgumentError.value(kind, 'kind', 'Not a Home metric icon.');
  }

  return JexAnimatedIcon(
    kind: kind,
    color: accent,
    size: 26,
    connected: true,
    active: true,
    continuousLoop: continuousLoop,
    level: level,
    voltageLevel: 12,
    lightTheme: !dark,
    lightSurfaceColor: backgroundLight,
    lightOutlineColor: dark ? const Color(0xFF737986) : const Color(0xFF40444D),
  );
}

Widget _homeIconFixture({
  required bool dark,
  double glyphSize = 26,
  double voltageGlyphSize = 26,
}) {
  const backgroundDark = Color(0xFF101319);
  const backgroundLight = Color(0xFFF4F6F9);
  final background = dark ? backgroundDark : backgroundLight;
  final headerForeground = dark
      ? const Color(0xFFF7F8FC)
      : const Color(0xFF16181D);

  Widget animated(
    JexAnimatedIconKind kind,
    Color color, {
    double level = 1,
    int voltageLevel = 12,
    bool continuousLoop = true,
  }) {
    return JexAnimatedIcon(
      kind: kind,
      color: color,
      size: kind == JexAnimatedIconKind.voltage ? voltageGlyphSize : glyphSize,
      connected: true,
      active: true,
      continuousLoop: continuousLoop,
      level: level,
      voltageLevel: voltageLevel,
      lightTheme: !dark,
      lightSurfaceColor: backgroundLight,
      lightOutlineColor: dark
          ? const Color(0xFF737986)
          : const Color(0xFF40444D),
    );
  }

  Widget metric(int index, Color accent, Widget glyph) {
    return SizedBox(
      key: ValueKey<String>('home-metric-$index'),
      width: 104,
      height: 45,
      child: Align(
        alignment: Alignment.centerLeft,
        child: SizedBox(
          width: 41,
          height: 41,
          child: Center(
            child: Container(
              width: 38,
              height: 38,
              decoration: BoxDecoration(
                color: accent.withValues(alpha: .12),
                borderRadius: BorderRadius.circular(9),
                border: Border.all(
                  color: accent.withValues(alpha: dark ? .52 : .50),
                  width: dark ? 1.1 : 1.25,
                ),
              ),
              child: Center(child: glyph),
            ),
          ),
        ),
      ),
    );
  }

  final metrics = <Widget>[
    metric(
      0,
      jexThermalBatteryColor('35°C'),
      animated(
        JexAnimatedIconKind.battery,
        jexThermalBatteryColor('35°C'),
        level: jexThermalBatteryLevel('35°C'),
        continuousLoop: false,
      ),
    ),
    metric(
      1,
      jexHotsideTemperatureColor('38°C', hotLimit: 55),
      animated(
        JexAnimatedIconKind.hotside,
        jexHotsideTemperatureColor('38°C', hotLimit: 55),
        level: jexTemperatureIndicatorLevel(
          '38°C',
          minC: 30,
          maxC: 55,
          fallback: 0,
        ),
        continuousLoop: false,
      ),
    ),
    metric(
      2,
      jexVoltageIndicatorColor('12V'),
      animated(
        JexAnimatedIconKind.voltage,
        jexVoltageIndicatorColor('12V'),
        level: jexVoltageEnergyLevel('12V'),
      ),
    ),
    metric(
      3,
      const Color(0xFFC05BFF),
      animated(JexAnimatedIconKind.adaptive, const Color(0xFFC05BFF)),
    ),
    metric(
      4,
      const Color(0xFF18DFFF),
      animated(JexAnimatedIconKind.peltier, const Color(0xFF18DFFF)),
    ),
    metric(
      5,
      const Color(0xFF38E3AD),
      animated(JexAnimatedIconKind.fan, const Color(0xFF38E3AD), level: .72),
    ),
    metric(
      6,
      const Color(0xFFFFCD38),
      animated(JexAnimatedIconKind.speed, const Color(0xFFFFCD38), level: .72),
    ),
  ];

  return MaterialApp(
    theme: dark
        ? ThemeData.dark(useMaterial3: false)
        : ThemeData.light(useMaterial3: false),
    home: Scaffold(
      backgroundColor: background,
      body: MediaQuery(
        data: const MediaQueryData(
          size: Size(360, 800),
          devicePixelRatio: 1,
          disableAnimations: true,
        ),
        child: Center(
          child: RepaintBoundary(
            key: const ValueKey<String>('home-status-icon-family'),
            child: Container(
              width: 104,
              color: background,
              padding: const EdgeInsets.symmetric(horizontal: 2, vertical: 8),
              child: Column(
                mainAxisSize: MainAxisSize.min,
                children: [
                  SizedBox(
                    height: 48,
                    child: Row(
                      mainAxisAlignment: MainAxisAlignment.spaceBetween,
                      children: [
                        SizedBox(
                          width: 48,
                          height: 48,
                          child: Center(
                            child: JexAnimatedIcon(
                              kind: JexAnimatedIconKind.bluetooth,
                              color: const Color(0xFF4D8CFF),
                              size: 25,
                              connected: true,
                              active: false,
                            ),
                          ),
                        ),
                        SizedBox(
                          width: 48,
                          height: 48,
                          child: Center(
                            child: JexAnimatedGlyph(
                              icon: PhosphorIconsRegular.gear,
                              color: headerForeground,
                              size: 25,
                            ),
                          ),
                        ),
                      ],
                    ),
                  ),
                  const SizedBox(height: 2),
                  ...metrics,
                ],
              ),
            ),
          ),
        ),
      ),
    ),
  );
}
Formatted 1 file (1 changed) in 0.02 seconds.

