import 'dart:convert';
import 'dart:io';
import 'dart:typed_data';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:jexfyz_cooler/jex_animated_glyph.dart';
import 'package:jexfyz_cooler/jex_animated_icon.dart';
import 'package:phosphor_icons/phosphor_icons.dart';

void main() {
  testWidgets('captures deterministic compact Home icon-family baselines', (
    tester,
  ) async {
    final originalComparator = goldenFileComparator;
    addTearDown(() => goldenFileComparator = originalComparator);

    Future<void> capture({required bool dark, required String label}) async {
      goldenFileComparator = _CaptureGoldenComparator(label);
      await tester.pumpWidget(_homeIconFixture(dark: dark));
      await tester.pump();

      await expectLater(
        find.byKey(const ValueKey<String>('home-status-icon-family')),
        matchesGoldenFile(
          'goldens/home_status_icons_${label.toLowerCase()}.png',
        ),
      );
    }

    await capture(dark: true, label: 'DARK');
    await capture(dark: false, label: 'LIGHT');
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

class _CaptureGoldenComparator extends GoldenFileComparator {
  _CaptureGoldenComparator(this.label);

  final String label;

  @override
  Future<bool> compare(Uint8List imageBytes, Uri golden) async {
    final encoded = base64Encode(imageBytes);
    stdout.writeln('HOME_ICON_GOLDEN_${label}_BEGIN');
    for (
      var offset = 0, chunk = 0;
      offset < encoded.length;
      offset += 3000, chunk++
    ) {
      final end = offset + 3000 < encoded.length
          ? offset + 3000
          : encoded.length;
      stdout.writeln(
        'HOME_ICON_GOLDEN_${label}_${chunk.toString().padLeft(3, '0')}:'
        '${encoded.substring(offset, end)}',
      );
    }
    stdout.writeln('HOME_ICON_GOLDEN_${label}_END');
    return true;
  }

  @override
  Future<void> update(Uri golden, Uint8List imageBytes) async {}

  @override
  Uri getTestUri(Uri key, int? version) => key;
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
