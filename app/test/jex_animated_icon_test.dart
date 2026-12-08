import 'dart:convert';
import 'dart:io';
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
    await tester.pumpWidget(_homeIconFixture(dark: true));
    await tester.pump();
    await _expectHomeIconGolden(tester, dark: true);
  });

  testWidgets('Home status icon family matches the light theme golden', (
    tester,
  ) async {
    await tester.pumpWidget(_homeIconFixture(dark: false));
    await tester.pump();
    await _expectHomeIconGolden(tester, dark: false);
  });

  testWidgets('Home metric and action icons fit compact and standard sizes', (
    tester,
  ) async {
    for (final size in <double>[26, 32]) {
      await tester.pumpWidget(_homeIconFixture(dark: true, glyphSize: size));
      await tester.pump();

      expect(find.byType(JexAnimatedIcon), findsNWidgets(8));
      expect(find.byType(JexAnimatedGlyph), findsOneWidget);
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
    'Voltage bolt raster meets compact optical occupancy without clipping',
    (tester) async {
      await tester.pumpWidget(_voltageGlyphRasterSurface());
      await tester.pump();

      final previousComparator = goldenFileComparator;
      goldenFileComparator = _VoltageOccupancyComparator(_homeIconTestUri());
      try {
        // This custom comparator measures the real 38 dp tile raster; the
        // separate Home icon tests continue to use pixel-perfect reference goldens.
        await expectLater(
          find.byKey(const ValueKey<String>('voltage-glyph-raster-boundary')),
          matchesGoldenFile(Uri.parse('je-voltage-raster://compact-home-tile')),
        );
      } finally {
        goldenFileComparator = previousComparator;
      }
      expect(tester.takeException(), isNull);
    },
  );

  test(
    'Voltage accent mapping and unknown-value level remain unchanged',
    () {
      expect(jexVoltageIndicatorColor('5V'), const Color(0xFFFF4D5A));
      expect(jexVoltageIndicatorColor('9V'), const Color(0xFF52E6A2));
      expect(jexVoltageIndicatorColor('12V'), const Color(0xFF4D8CFF));
      expect(jexVoltageEnergyLevel('--'), 0);
    },
  );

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


Uri _homeIconTestUri() =>
    Uri.file('${Directory.current.path}/test/jex_animated_icon_test.dart');

Future<void> _expectHomeIconGolden(
  WidgetTester tester, {
  required bool dark,
}) async {
  final previousComparator = goldenFileComparator;
  goldenFileComparator = _ExportingGoldenFileComparator(
    _homeIconTestUri(),
    theme: dark ? 'DARK' : 'LIGHT',
  );
  try {
    await expectLater(
      find.byKey(const ValueKey<String>('home-status-icon-family')),
      matchesGoldenFile(
        dark
            ? 'goldens/home_status_icons_dark.png'
            : 'goldens/home_status_icons_light.png',
      ),
    );
  } finally {
    goldenFileComparator = previousComparator;
  }
}

class _ExportingGoldenFileComparator extends LocalFileComparator {
  _ExportingGoldenFileComparator(
    super.testFile, {
    required this.theme,
  });

  final String theme;

  @override
  Future<bool> compare(Uint8List imageBytes, Uri golden) async {
    // ignore: avoid_print
    print('JE_GOLDEN_${theme}_BASE64:${base64Encode(imageBytes)}:JE_GOLDEN_END');
    return super.compare(imageBytes, golden);
  }
}

class _VoltageOccupancyComparator extends LocalFileComparator {
  _VoltageOccupancyComparator(super.testFile);

  @override
  Future<bool> compare(Uint8List imageBytes, Uri golden) async {
    // GoldenFileComparator runs inside the test binding's real async zone. Reuse
    // its Flutter-rendered PNG bytes rather than starting a second manual toImage.
    final codec = await ui.instantiateImageCodec(imageBytes);
    try {
      final frame = await codec.getNextFrame();
      final raster = frame.image;
      try {
        final data = await raster.toByteData(
          format: ui.ImageByteFormat.rawRgba,
        );
        if (data == null) {
          throw StateError('Voltage raster pixel decoding returned no bytes.');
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

        expect(maxX, greaterThanOrEqualTo(minX));
        expect(maxY, greaterThanOrEqualTo(minY));
        expect(raster.width, raster.height);
        final pixelsPerDp = raster.width / 38.0;
        final left = minX / pixelsPerDp;
        final right = (maxX + 1) / pixelsPerDp;
        final top = minY / pixelsPerDp;
        final bottom = (maxY + 1) / pixelsPerDp;
        final horizontalOccupancy = (right - left) / 26.0;
        final verticalOccupancy = (bottom - top) / 26.0;

        expect(
          horizontalOccupancy,
          greaterThanOrEqualTo(.76),
          reason: 'The painted bolt must visibly occupy at least 19.76 dp.',
        );
        expect(
          ((left + right) / 2 - 19).abs(),
          lessThanOrEqualTo(.5),
          reason: 'The visible bolt must remain centered in the 38 dp tile.',
        );
        expect(left, greaterThan(0), reason: 'The left edge must not clip.');
        expect(right, lessThan(38), reason: 'The right edge must not clip.');
        expect(top, greaterThan(0), reason: 'The top edge must not clip.');
        expect(bottom, lessThan(38), reason: 'The bottom edge must not clip.');
        expect(
          verticalOccupancy,
          inInclusiveRange(.80, .93),
          reason: 'The bolt must retain its existing vertical proportion.',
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



Widget _voltageGlyphRasterSurface() {
  return Directionality(
    textDirection: TextDirection.ltr,
    child: MediaQuery(
      data: const MediaQueryData(
        size: Size(100, 100),
        devicePixelRatio: 1,
        disableAnimations: true,
      ),
      child: Center(
        child: SizedBox(
          width: 38,
          height: 38,
          child: RepaintBoundary(
            key: const ValueKey<String>('voltage-glyph-raster-boundary'),
            child: SizedBox(
              width: 38,
              height: 38,
              child: Center(
                child: SizedBox(
                  width: 26,
                  height: 26,
                  child: const JexAnimatedIcon(
                    kind: JexAnimatedIconKind.voltage,
                    color: Color(0xFFFF4D5A),
                    size: 26,
                    connected: false,
                    active: false,
                    continuousLoop: true,
                    valueKnown: false,
                  ),
                ),
              ),
            ),
          ),
        ),
      ),
    ),
  );
}


Widget _homeIconFixture({required bool dark, double glyphSize = 26}) {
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
      size: glyphSize,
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
