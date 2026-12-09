// AI-MEMORY / FILE CONTRACT
// Owns self-contained status-indicator presentation: policy/value helpers, lifecycle-safe
// animation controllers, fan phase simulation and CustomPainter glyph rendering.
// Inputs are presentation values supplied by the App; this module never reads device state.
//
// Dashboard remains authoritative for connection, command/ACK and telemetry-confirmed state.
// No BLE/GATT transport, P1 parsing, persistence, platform channel or safety authority belongs here.
// Preserve phase continuity, confirmed-state gating, reduced-motion behavior and controller disposal.

import 'dart:async';
import 'dart:math' as math;

import 'package:flutter/material.dart';

enum JexAnimatedIconKind {
  battery,
  hotside,
  voltage,
  adaptive,
  peltier,
  fan,
  speed,
  led,
  bluetooth,
  generic,
}

// JE X FYZ custom motion: every status icon has its own rhythm. Generic action
// glyphs intentionally stay static; only device/status indicators animate.
// Shared active-state gate; the kind-aware policy below handles continuous sensors.
// Battery, Hotside and Voltage loop while connected; outputs require an active known state.
bool jexIndicatorAnimationActive({
  required bool connected,
  required bool stateActive,
}) => connected && stateActive;

/// Controls autonomous phase loops, not event-driven transitions.
/// Battery, Hotside and Voltage loop while BLE is online; output icons otherwise
/// loop only while active. Fan Speed is retargeted by its separate PWM controller.
bool jexIconAnimationPermitted({
  required bool connected,
  required JexAnimatedIconKind kind,
  required bool stateActive,
  bool reduceMotion = false,
  bool continuousLoop = true,
}) {
  if (!continuousLoop ||
      !connected ||
      reduceMotion ||
      kind == JexAnimatedIconKind.generic ||
      kind == JexAnimatedIconKind.bluetooth) {
    return false;
  }
  if (kind == JexAnimatedIconKind.battery ||
      kind == JexAnimatedIconKind.hotside ||
      kind == JexAnimatedIconKind.voltage) {
    return stateActive;
  }
  // Fan Speed interpolates actual BLE PWM updates; it must not run a decorative cycle.
  if (kind == JexAnimatedIconKind.speed) return false;
  return stateActive;
}

int jexVoltageAnimationLevel(String voltage) {
  return switch (voltage.trim().toUpperCase()) {
    '5V' => 5,
    '9V' => 9,
    '12V' => 12,
    _ => 5,
  };
}

/// Visual intensity only; this does not estimate actual surface temperature or ice.
double jexPeltierFrostIntensity(int voltageLevel) {
  return switch (voltageLevel) {
    5 => .25,
    9 => .50,
    12 => 1.0,
    _ => .24,
  };
}

int jexPeltierFrostParticleCount(int voltageLevel) {
  return switch (voltageLevel) {
    5 => 3,
    9 => 6,
    12 => 14,
    _ => 2,
  };
}

Duration jexIconAnimationDuration(
  JexAnimatedIconKind kind, {
  int voltageLevel = 5,
  double fanSpeedLevel = 1.0,
}) {
  if (kind == JexAnimatedIconKind.fan) {
    final baseMilliseconds = switch (voltageLevel) {
      9 => 1250,
      12 => 620,
      _ => 2600,
    };
    // Voltage sets the base rotor class; at 12V, live PWM adjusts angular speed.
    final pwmFactor = voltageLevel == 12
        ? fanSpeedLevel.clamp(.35, 1.0).toDouble()
        : 1.0;
    return Duration(milliseconds: (baseMilliseconds / pwmFactor).round());
  }
  return switch (kind) {
    JexAnimatedIconKind.battery => const Duration(milliseconds: 2400),
    JexAnimatedIconKind.hotside => const Duration(milliseconds: 2300),
    JexAnimatedIconKind.voltage => const Duration(milliseconds: 1800),
    JexAnimatedIconKind.adaptive => const Duration(milliseconds: 3600),
    JexAnimatedIconKind.peltier => const Duration(milliseconds: 3200),
    JexAnimatedIconKind.fan => const Duration(milliseconds: 2600),
    JexAnimatedIconKind.speed => const Duration(milliseconds: 1800),
    JexAnimatedIconKind.led => const Duration(milliseconds: 2800),
    JexAnimatedIconKind.bluetooth => const Duration(milliseconds: 2800),
    JexAnimatedIconKind.generic => const Duration(milliseconds: 2000),
  };
}

/// Smoothstep used for particle entry/exit and angular-rate retargeting.
double jexMotionSmoothStep(double value) {
  final t = value.clamp(0.0, 1.0).toDouble();
  return t * t * (3.0 - 2.0 * t);
}

/// Zero at the cycle edges and one through the fully visible middle. It conceals
/// periodic phase wraps so particles do not teleport while visibly opaque.
double jexParticleBoundaryFade(
  double phase, {
  double fadeIn = .18,
  double fadeOut = .22,
}) {
  if (!phase.isFinite) return 0.0;
  final p = phase.clamp(0.0, 1.0).toDouble();
  final enter = fadeIn <= 0
      ? 1.0
      : jexMotionSmoothStep((p / fadeIn).clamp(0.0, 1.0).toDouble());
  final leave = fadeOut <= 0
      ? 1.0
      : jexMotionSmoothStep(((1.0 - p) / fadeOut).clamp(0.0, 1.0).toDouble());
  return math.min(enter, leave).toDouble();
}

/// The rotor's target rate comes from the existing voltage/PWM cycle policy.
double jexFanRotationCyclesPerSecond({
  int voltageLevel = 5,
  double fanSpeedLevel = 1.0,
}) {
  final cycleMicros = jexIconAnimationDuration(
    JexAnimatedIconKind.fan,
    voltageLevel: voltageLevel,
    fanSpeedLevel: fanSpeedLevel,
  ).inMicroseconds;
  if (cycleMicros <= 0) return 0.0;
  return 1000000.0 / cycleMicros;
}

/// Integrated rotations during a smoothstep angular-rate transition. Position and
/// velocity join continuously at the end of the ramp.
double jexIntegratedFanCycles({
  required double fromCyclesPerSecond,
  required double toCyclesPerSecond,
  required double elapsedSeconds,
  required double transitionSeconds,
}) {
  final elapsed = math.max(0.0, elapsedSeconds).toDouble();
  final transition = math.max(0.0, transitionSeconds).toDouble();
  if (transition <= 0.0) return toCyclesPerSecond * elapsed;

  final transitionTime = math.min(elapsed, transition).toDouble();
  final u = (transitionTime / transition).clamp(0.0, 1.0).toDouble();
  // Integral(3u² - 2u³) = u³ - 0.5u⁴.
  final easedIntegral = transition * (u * u * u - .5 * u * u * u * u);
  final transitionedCycles =
      fromCyclesPerSecond * transitionTime +
      (toCyclesPerSecond - fromCyclesPerSecond) * easedIntegral;
  if (elapsed <= transition) return transitionedCycles;
  return transitionedCycles + toCyclesPerSecond * (elapsed - transition);
}

double jexFanRotationCyclesPerSecondAt({
  required double fromCyclesPerSecond,
  required double toCyclesPerSecond,
  required double elapsedSeconds,
  required double transitionSeconds,
}) {
  final transition = math.max(0.0, transitionSeconds).toDouble();
  if (transition <= 0.0) return toCyclesPerSecond;
  final t = (math.max(0.0, elapsedSeconds).toDouble() / transition)
      .clamp(0.0, 1.0)
      .toDouble();
  return fromCyclesPerSecond +
      (toCyclesPerSecond - fromCyclesPerSecond) * jexMotionSmoothStep(t);
}

/// Converts unbounded accumulated radians to the painter's normalized turn.
double jexNormalizedFanProgress(double phaseRadians) {
  const fullTurn = math.pi * 2.0;
  final wrapped = phaseRadians % fullTurn;
  return (wrapped < 0.0 ? wrapped + fullTurn : wrapped) / fullTurn;
}

/// Smoothly retargets the Fan Speed arc/needle without snapping when BLE reports
/// another speed before the previous visual transition has completed.
double jexSmoothFanSpeedLevel({
  required double from,
  required double to,
  required double progress,
}) {
  final t = progress.clamp(0.0, 1.0).toDouble();
  // Symmetric cubic smoothstep: exact midpoint and zero velocity at both ends.
  final eased = t * t * (3.0 - 2.0 * t);
  return from + (to - from) * eased;
}

/// Maps a real Celsius reading into a visual indicator level without inventing a reading.
/// Missing/invalid telemetry uses a quiet fallback; callers still gate motion on BLE.
double jexTemperatureIndicatorLevel(
  String value, {
  double minC = 0,
  double maxC = 60,
  double fallback = .35,
}) {
  final safeFallback = fallback.clamp(0.0, 1.0).toDouble();
  if (!minC.isFinite || !maxC.isFinite || maxC <= minC) return safeFallback;
  final match = RegExp(r'-?\d+(?:[.,]\d+)?').firstMatch(value.trim());
  final raw = match?.group(0)?.replaceAll(',', '.');
  final temperature = raw == null ? null : double.tryParse(raw);
  if (temperature == null || !temperature.isFinite) return safeFallback;
  return ((temperature - minC) / (maxC - minC)).clamp(0.0, 1.0).toDouble();
}

const Color jexThermalIceBlue = Color(0xFF65DDFB);
const Color jexThermalCyan = Color(0xFF42DDD6);
const Color jexThermalGreen = Color(0xFF70E68D);
const Color jexThermalAmber = Color(0xFFFFD166);
const Color jexThermalOrange = Color(0xFFFF913F);
const Color jexThermalRed = Color(0xFFFF464F);

double? jexParseTemperatureC(String value) {
  final match = RegExp(r'-?\d+(?:[.,]\d+)?').firstMatch(value.trim());
  final raw = match?.group(0)?.replaceAll(',', '.');
  final temperature = raw == null ? null : double.tryParse(raw);
  return temperature != null && temperature.isFinite ? temperature : null;
}

Color _jexInterpolatePalette(
  double value,
  List<double> stops,
  List<Color> colors,
) {
  if (stops.length != colors.length || stops.isEmpty) {
    return jexThermalIceBlue;
  }
  final clamped = value.clamp(stops.first, stops.last).toDouble();
  for (var i = 0; i < stops.length - 1; i++) {
    if (clamped <= stops[i + 1]) {
      final span = stops[i + 1] - stops[i];
      final t = span <= 0
          ? 1.0
          : ((clamped - stops[i]) / span).clamp(0.0, 1.0).toDouble();
      return Color.lerp(colors[i], colors[i + 1], t)!;
    }
  }
  return colors.last;
}

/// Battery temperature uses the same clear visual bounds: ice blue through 30°C,
/// transitioning smoothly through cyan/amber/orange to burning red at 40°C and above.
/// Invalid telemetry uses an ice-blue resting accent, never a fabricated live reading.
Color jexThermalBatteryColor(String value) {
  final temperature = jexParseTemperatureC(value);
  if (temperature == null || temperature <= 30) return jexThermalIceBlue;
  if (temperature >= 40) return jexThermalRed;
  final progress = ((temperature - 30) / 10).clamp(0.0, 1.0).toDouble();
  return _jexInterpolatePalette(
    progress,
    const <double>[0, .25, .55, .80, 1],
    const <Color>[
      jexThermalIceBlue,
      jexThermalCyan,
      jexThermalAmber,
      jexThermalOrange,
      jexThermalRed,
    ],
  );
}

/// Battery shell segments represent the 30–40°C thermal colour band.
/// The fill is not phone battery capacity.
double jexThermalBatteryLevel(String value) =>
    jexTemperatureIndicatorLevel(value, minC: 30, maxC: 40, fallback: 0);

/// Fire overlays are controlled by exact live temperature thresholds, not eased visual fill.
bool jexThermalBatteryFireActive(String value) {
  final temperature = jexParseTemperatureC(value);
  return temperature != null && temperature >= 40;
}

bool jexHotsideFireActive(String value, {required double hotLimit}) {
  final temperature = jexParseTemperatureC(value);
  return temperature != null && hotLimit.isFinite && temperature >= hotLimit;
}

/// Hotside stays ice blue through 30°C and reaches burning red at the configured Hotside limit.
/// Visual color never replaces or changes firmware-owned thermal protection.
Color jexHotsideTemperatureColor(String value, {required double hotLimit}) {
  final temperature = jexParseTemperatureC(value);
  if (temperature == null || temperature <= 30) return jexThermalIceBlue;
  final limit = hotLimit.isFinite && hotLimit > 0 ? hotLimit : 45.0;
  final redAt = limit;
  if (redAt <= 30 || temperature >= redAt) return jexThermalRed;
  final progress = ((temperature - 30) / (redAt - 30))
      .clamp(0.0, 1.0)
      .toDouble();
  return _jexInterpolatePalette(
    progress,
    const <double>[0, .28, .56, .80, 1],
    const <Color>[
      jexThermalIceBlue,
      jexThermalCyan,
      jexThermalAmber,
      jexThermalOrange,
      jexThermalRed,
    ],
  );
}

/// Voltage colors and energy have one source of truth for Home and submenu glyphs.
Color jexVoltageIndicatorColor(String voltage) {
  return switch (voltage.trim().toUpperCase()) {
    '5V' => const Color(0xFFFF4D5A),
    '9V' => const Color(0xFF52E6A2),
    '12V' => const Color(0xFF4D8CFF),
    // Unknown/disconnected voltage falls back to the lowest manual-voltage accent.
    _ => const Color(0xFFFF4D5A),
  };
}

double jexVoltageEnergyLevel(String voltage) {
  return switch (voltage.trim().toUpperCase()) {
    '5V' => .25,
    '9V' => .50,
    '12V' => 1.0,
    _ => 0.0,
  };
}

/// Cached extraction of the internal electrical filament, never the outer bolt contour.
class JexVoltageEnergyMetric {
  const JexVoltageEnergyMetric({
    required this.length,
    required Path Function(double start, double end) extractPath,
  }) : _extractPath = extractPath;

  final double length;
  final Path Function(double start, double end) _extractPath;

  Path extractPath(double start, double end) => _extractPath(start, end);
}

/// Returns a short pulse travelling along the bolt's open internal filament.
/// The cosine travel profile reflects smoothly at each endpoint so phase 1 and
/// phase 0 show the same non-empty segment; no outline tracing or wrap teleport.
Path? jexVoltageEnergyPulsePath({
  required JexVoltageEnergyMetric metric,
  required double progress,
  required double strength,
}) {
  final length = metric.length;
  if (!length.isFinite || length <= 0 || !progress.isFinite) return null;

  final safeStrength = strength.isFinite
      ? strength.clamp(0.0, 1.0).toDouble()
      : 0.0;
  if (safeStrength <= .005) return null;

  final phase = progress.clamp(0.0, 1.0).toDouble();
  final travel = .5 - .5 * math.cos(phase * math.pi * 2);
  final pulseLength = length * (.20 + .04 * safeStrength);
  final center = travel * length;
  final start = (center - pulseLength * .5).clamp(0.0, length).toDouble();
  final end = (center + pulseLength * .5).clamp(0.0, length).toDouble();
  if (!start.isFinite || !end.isFinite || end - start <= 1e-6) return null;

  return metric.extractPath(start, end);
}

/// One crisp, classic angular zig-zag silhouette, held stationary for every phase.
/// Bounds remain tuned for the existing 26 dp glyph in its 38 dp Home tile.
Path jexVoltageBoltPath(double size) => Path()
  ..moveTo(size * .61, size * .07)
  ..lineTo(size * .18, size * .52)
  ..lineTo(size * .46, size * .52)
  ..lineTo(size * .38, size * .925)
  ..lineTo(size * .82, size * .37)
  ..lineTo(size * .545, size * .37)
  ..close();

/// Inset highlight/relief from the classic Voltage glyph. All vertices remain
/// inside the stationary outer bolt at the compact 26 dp Home size.
Path jexVoltageBoltCorePath(double size) => Path()
  ..moveTo(size * .525, size * .165)
  ..lineTo(size * .365, size * .485)
  ..lineTo(size * .495, size * .485)
  ..lineTo(size * .445, size * .805)
  ..lineTo(size * .685, size * .405)
  ..lineTo(size * .53, size * .405)
  ..lineTo(size * .51, size * .285)
  ..close();

/// A single open zig-zag filament inset within the bolt body; the painter clips
/// both the quiet rail and moving pulse to the stationary outer silhouette.
Path jexVoltageEnergyPath(double size) => Path()
  ..moveTo(size * .565, size * .205)
  ..lineTo(size * .425, size * .465)
  ..lineTo(size * .55, size * .465)
  ..lineTo(size * .435, size * .765);

class _JexVoltageBoltGeometry {
  const _JexVoltageBoltGeometry._(
    this.size,
    this.path,
    this.energyPath,
    this.energyMetric,
  );

  final double size;
  final Path path;
  final Path energyPath;
  final JexVoltageEnergyMetric? energyMetric;

  factory _JexVoltageBoltGeometry.forSize(double size) {
    final path = jexVoltageBoltPath(size);
    final energyPath = jexVoltageEnergyPath(size);
    final metrics = energyPath.computeMetrics().iterator;
    final sourceMetric = metrics.moveNext() ? metrics.current : null;
    final usableMetric =
        sourceMetric != null &&
            sourceMetric.length.isFinite &&
            sourceMetric.length > 0
        ? JexVoltageEnergyMetric(
            length: sourceMetric.length,
            extractPath: sourceMetric.extractPath,
          )
        : null;
    return _JexVoltageBoltGeometry._(size, path, energyPath, usableMetric);
  }
}

class JexAnimatedIcon extends StatefulWidget {
  final JexAnimatedIconKind kind;
  final Color color;
  final bool connected;
  final double size;
  final bool active;
  final bool continuousLoop;
  final double level;
  final int voltageLevel;
  final bool warning;
  final bool valueKnown;
  final bool lightTheme;
  final Color lightSurfaceColor;
  final Color lightOutlineColor;

  const JexAnimatedIcon({
    super.key,
    required this.kind,
    required this.color,
    this.size = 24,
    this.connected = false,
    this.active = false,
    this.continuousLoop = true,
    this.level = 1,
    this.voltageLevel = 5,
    this.warning = false,
    this.valueKnown = true,
    this.lightTheme = false,
    this.lightSurfaceColor = Colors.white,
    this.lightOutlineColor = const Color(0xFF3F444D),
  });

  @override
  State<JexAnimatedIcon> createState() => _JexAnimatedIconState();
}

class _JexFanRotationSimulation extends Simulation {
  _JexFanRotationSimulation({
    required this.startPhaseRadians,
    required this.fromCyclesPerSecond,
    required this.toCyclesPerSecond,
    required this.transitionSeconds,
    required this.stopAtTarget,
  });

  final double startPhaseRadians;
  final double fromCyclesPerSecond;
  final double toCyclesPerSecond;
  final double transitionSeconds;
  final bool stopAtTarget;

  double cyclesPerSecondAt(double timeSeconds) =>
      jexFanRotationCyclesPerSecondAt(
        fromCyclesPerSecond: fromCyclesPerSecond,
        toCyclesPerSecond: toCyclesPerSecond,
        elapsedSeconds: timeSeconds,
        transitionSeconds: transitionSeconds,
      );

  @override
  double x(double time) =>
      startPhaseRadians +
      math.pi *
          2.0 *
          jexIntegratedFanCycles(
            fromCyclesPerSecond: fromCyclesPerSecond,
            toCyclesPerSecond: toCyclesPerSecond,
            elapsedSeconds: time,
            transitionSeconds: transitionSeconds,
          );

  @override
  double dx(double time) => math.pi * 2.0 * cyclesPerSecondAt(time);

  @override
  bool isDone(double time) => stopAtTarget && time >= transitionSeconds;
}

class _JexAnimatedIconState extends State<JexAnimatedIcon>
    with TickerProviderStateMixin, WidgetsBindingObserver {
  late final AnimationController controller;
  late final AnimationController fanPhaseController;
  late final AnimationController activityTransitionController;
  late final AnimationController frostTransitionController;
  late final AnimationController speedLevelTransitionController;
  late final AnimationController indicatorLevelTransitionController;
  late final AnimationController warningTransitionController;
  double _warningFromLevel = 0.0;
  double _warningTargetLevel = 0.0;
  double _frostFromIntensity = .24;
  double _frostFromParticleCount = 2;
  double _speedFromLevel = 0;
  double _speedTargetLevel = 0;
  double _indicatorLevelFrom = 0;
  double _indicatorLevelTarget = 0;
  bool _fanCoasting = false;
  _JexFanRotationSimulation? _fanRotationSimulation;
  double _fanTargetCyclesPerSecond = 0.0;
  bool _mediaQueryDisableAnimations = false;
  bool _systemReduceMotion = false;
  bool _hasMotionPreference = false;
  _JexVoltageBoltGeometry? _voltageBoltGeometry;

  bool get _reduceMotion => _mediaQueryDisableAnimations || _systemReduceMotion;

  void _refreshVoltageBoltGeometry() {
    if (widget.kind != JexAnimatedIconKind.voltage ||
        !widget.size.isFinite ||
        widget.size <= 0) {
      _voltageBoltGeometry = null;
      return;
    }
    if (_voltageBoltGeometry?.size == widget.size) return;
    _voltageBoltGeometry = _JexVoltageBoltGeometry.forSize(widget.size);
  }

  double _currentSpeedLevel() => jexSmoothFanSpeedLevel(
    from: _speedFromLevel,
    to: _speedTargetLevel,
    progress: speedLevelTransitionController.value,
  );

  double _currentIndicatorLevel() {
    final t = Curves.easeInOutCubic.transform(
      indicatorLevelTransitionController.value,
    );
    return _indicatorLevelFrom +
        (_indicatorLevelTarget - _indicatorLevelFrom) * t;
  }

  double _currentWarningLevel() {
    final t = Curves.easeInOutCubic.transform(
      warningTransitionController.value,
    );
    return _warningFromLevel + (_warningTargetLevel - _warningFromLevel) * t;
  }

  void _retargetWarningLevel(bool warning) {
    _warningTargetLevel = warning ? 1.0 : 0.0;
    if (_reduceMotion) {
      _warningFromLevel = _warningTargetLevel;
      warningTransitionController.stop();
      warningTransitionController.value = 1;
      return;
    }
    _warningFromLevel = _currentWarningLevel();
    warningTransitionController.duration = const Duration(milliseconds: 280);
    warningTransitionController.forward(from: 0);
  }

  void _retargetIndicatorLevel(double target) {
    _indicatorLevelTarget = target.clamp(0.0, 1.0).toDouble();
    if (_reduceMotion) {
      _indicatorLevelFrom = _indicatorLevelTarget;
      indicatorLevelTransitionController.stop();
      indicatorLevelTransitionController.value = 1;
      return;
    }
    _indicatorLevelFrom = _currentIndicatorLevel();
    indicatorLevelTransitionController.duration = const Duration(
      milliseconds: 520,
    );
    indicatorLevelTransitionController.forward(from: 0);
  }

  void _retargetSpeedLevel(double target, {required Duration duration}) {
    // Capture the in-flight interpolation before changing its target, so rapid
    // PWM updates retarget from the currently rendered needle position.
    final current = _currentSpeedLevel();
    _speedTargetLevel = target.clamp(0.0, 1.0).toDouble();
    if (_reduceMotion) {
      _speedFromLevel = _speedTargetLevel;
      speedLevelTransitionController.stop();
      speedLevelTransitionController.value = 1;
      return;
    }
    _speedFromLevel = current;
    speedLevelTransitionController.duration = duration;
    speedLevelTransitionController.forward(from: 0);
  }

  double _currentFanCyclesPerSecond() {
    final simulation = _fanRotationSimulation;
    if (!fanPhaseController.isAnimating || simulation == null) {
      return _fanTargetCyclesPerSecond;
    }
    final elapsedMicros =
        fanPhaseController.lastElapsedDuration?.inMicroseconds ?? 0;
    return simulation.cyclesPerSecondAt(elapsedMicros / 1000000.0);
  }

  TickerFuture _retargetFanRotation(
    double targetCyclesPerSecond, {
    required Duration transition,
    bool stopAtTarget = false,
  }) {
    final fromCyclesPerSecond = _currentFanCyclesPerSecond();
    final target = targetCyclesPerSecond.isFinite
        ? math.max(0.0, targetCyclesPerSecond).toDouble()
        : 0.0;
    final simulation = _JexFanRotationSimulation(
      startPhaseRadians: fanPhaseController.value,
      fromCyclesPerSecond: fromCyclesPerSecond,
      toCyclesPerSecond: target,
      transitionSeconds: transition.inMicroseconds / 1000000.0,
      stopAtTarget: stopAtTarget,
    );
    _fanRotationSimulation = simulation;
    _fanTargetCyclesPerSecond = target;
    // Re-target from the accumulated phase; integrate angular velocity rather than
    // changing the repeating controller duration mid-cycle.
    return fanPhaseController.animateWith(simulation);
  }

  void _launchFanRotationRetarget(
    double targetCyclesPerSecond, {
    required Duration transition,
  }) {
    if (_reduceMotion) return;
    unawaited(
      _retargetFanRotation(
        targetCyclesPerSecond,
        transition: transition,
      ).orCancel.catchError((Object error) {
        if (error is! TickerCanceled) {
          debugPrint('Fan rotation transition failed: $error');
        }
      }),
    );
  }

  void _resetFanRotation() {
    _fanCoasting = false;
    fanPhaseController.stop();
    fanPhaseController.value = 0.0;
    _fanRotationSimulation = null;
    _fanTargetCyclesPerSecond = 0.0;
  }

  Future<void> _coastFanToStop() async {
    if (!mounted ||
        !widget.connected ||
        widget.kind != JexAnimatedIconKind.fan ||
        widget.active) {
      return;
    }
    if (_reduceMotion) {
      _applyReducedMotionState();
      return;
    }

    _fanCoasting = true;
    unawaited(_animateActivityTransition(false));
    final coast = _retargetFanRotation(
      0.0,
      transition: const Duration(milliseconds: 420),
      stopAtTarget: true,
    );
    try {
      await coast.orCancel;
    } on TickerCanceled {
      // A newer Fan ON/OFF, PWM, voltage, or disconnect transition superseded the coast.
    } finally {
      if (mounted && widget.kind == JexAnimatedIconKind.fan && !widget.active) {
        _fanCoasting = false;
        _fanRotationSimulation = null;
        _fanTargetCyclesPerSecond = 0.0;
        fanPhaseController.stop();
        activityTransitionController.stop();
        activityTransitionController.value = 0.0;
        if (!widget.connected) fanPhaseController.value = 0.0;
      }
    }
  }

  Future<void> _animateActivityTransition(bool active) async {
    if (_reduceMotion) {
      activityTransitionController.stop();
      activityTransitionController.value = active ? 1 : 0;
      return;
    }
    try {
      await activityTransitionController
          .animateTo(
            active ? 1.0 : 0.0,
            duration: Duration(milliseconds: active ? 360 : 440),
            curve: Curves.easeInOutCubic,
          )
          .orCancel;
      if (!mounted || widget.active != active || !widget.connected) return;
      // This transition affects in-shape highlights only, never base glyph opacity.
    } on TickerCanceled {
      // A newer state transition retargeted this activity fade.
    }
  }

  void _resumeCycleWithoutPhaseSnap() {
    if (!mounted ||
        _reduceMotion ||
        !widget.connected ||
        !widget.continuousLoop ||
        !widget.active ||
        widget.kind == JexAnimatedIconKind.generic ||
        widget.kind == JexAnimatedIconKind.bluetooth ||
        widget.kind == JexAnimatedIconKind.fan ||
        controller.isAnimating) {
      return;
    }
    final cycleMs = jexIconAnimationDuration(
      widget.kind,
      voltageLevel: widget.voltageLevel,
      fanSpeedLevel: widget.level,
    ).inMilliseconds;
    final remaining = (1.0 - controller.value).clamp(0.0, 1.0).toDouble();
    if (remaining <= 0.0001) {
      controller.repeat();
      return;
    }
    final durationMs = (cycleMs * remaining).round().clamp(16, cycleMs).toInt();
    unawaited(_finishIconCycleBoundary(durationMs));
  }

  Future<void> _finishIconCycleBoundary(int durationMs) async {
    try {
      await controller
          .animateTo(
            1.0,
            duration: Duration(milliseconds: durationMs),
            curve: Curves.linear,
          )
          .orCancel;
      if (mounted &&
          jexIconAnimationPermitted(
            connected: widget.connected,
            kind: widget.kind,
            stateActive: widget.active,
            reduceMotion: _reduceMotion,
            continuousLoop: widget.continuousLoop,
          )) {
        controller.repeat();
      }
    } on TickerCanceled {
      // A newer activation or disconnect superseded this phase travel.
    }
  }

  void _stopAnimationsForDisconnect() {
    _resetFanRotation();
    controller.stop();
    activityTransitionController.stop();
    frostTransitionController.stop();
    speedLevelTransitionController.stop();
    indicatorLevelTransitionController.stop();
    warningTransitionController.stop();
    controller.value = 0;
    activityTransitionController.value = 0;
    frostTransitionController.value = 0;
    _speedFromLevel = 0;
    _speedTargetLevel = 0;
    speedLevelTransitionController.value = 1;
    _indicatorLevelFrom = widget.level.clamp(0.0, 1.0).toDouble();
    _indicatorLevelTarget = _indicatorLevelFrom;
    indicatorLevelTransitionController.value = 1;
    _warningFromLevel = 0.0;
    _warningTargetLevel = 0.0;
    warningTransitionController.value = 1;
  }

  void _applyReducedMotionState() {
    controller.stop();
    controller.value = 0;
    fanPhaseController.stop();
    _fanRotationSimulation = null;
    _fanTargetCyclesPerSecond = 0.0;
    _fanCoasting = false;

    activityTransitionController.stop();
    activityTransitionController.value = widget.active ? 1 : 0;

    frostTransitionController.stop();
    if (widget.kind == JexAnimatedIconKind.peltier && widget.active) {
      _frostFromIntensity = jexPeltierFrostIntensity(widget.voltageLevel);
      _frostFromParticleCount = jexPeltierFrostParticleCount(
        widget.voltageLevel,
      ).toDouble();
      frostTransitionController.value = 1;
    }

    final speedTarget = widget.active && widget.valueKnown
        ? widget.level.clamp(0.0, 1.0).toDouble()
        : 0.0;
    _speedFromLevel = speedTarget;
    _speedTargetLevel = speedTarget;
    speedLevelTransitionController.stop();
    speedLevelTransitionController.value = 1;

    final indicatorTarget = widget.level.clamp(0.0, 1.0).toDouble();
    _indicatorLevelFrom = indicatorTarget;
    _indicatorLevelTarget = indicatorTarget;
    indicatorLevelTransitionController.stop();
    indicatorLevelTransitionController.value = 1;

    _warningFromLevel = widget.warning ? 1.0 : 0.0;
    _warningTargetLevel = _warningFromLevel;
    warningTransitionController.stop();
    warningTransitionController.value = 1;
  }

  void _applyMotionPreference() {
    if (!_hasMotionPreference) return;
    if (!widget.connected) {
      _stopAnimationsForDisconnect();
    } else if (_reduceMotion) {
      _applyReducedMotionState();
    } else {
      _syncAnimation();
    }
  }

  @override
  void didChangeDependencies() {
    super.didChangeDependencies();
    final disableAnimations = MediaQuery.disableAnimationsOf(context);
    if (!_hasMotionPreference ||
        disableAnimations != _mediaQueryDisableAnimations) {
      _mediaQueryDisableAnimations = disableAnimations;
      _hasMotionPreference = true;
      _applyMotionPreference();
    }
  }

  @override
  void didChangeAccessibilityFeatures() {
    final reduceMotion = WidgetsBinding
        .instance
        .platformDispatcher
        .accessibilityFeatures
        .reduceMotion;
    if (reduceMotion == _systemReduceMotion) return;
    _systemReduceMotion = reduceMotion;
    _applyMotionPreference();
  }

  void _syncAnimation() {
    if (!widget.connected) {
      _stopAnimationsForDisconnect();
      return;
    }
    if (_reduceMotion) {
      _applyReducedMotionState();
      return;
    }
    if (widget.kind == JexAnimatedIconKind.peltier &&
        widget.active &&
        !frostTransitionController.isAnimating &&
        frostTransitionController.value == 0) {
      frostTransitionController.forward(from: 0);
    }

    if (widget.kind == JexAnimatedIconKind.fan) {
      // Fan rotation has its own unbounded phase simulation; the normalized cycle
      // controller must not compete with or reset the mechanical rotation phase.
      controller.stop();
      if (widget.active) {
        if (!fanPhaseController.isAnimating) {
          _fanCoasting = false;
          _launchFanRotationRetarget(
            jexFanRotationCyclesPerSecond(
              voltageLevel: widget.voltageLevel,
              fanSpeedLevel: widget.level,
            ),
            transition: const Duration(milliseconds: 360),
          );
        }
      } else if (!_fanCoasting) {
        fanPhaseController.stop();
        _fanRotationSimulation = null;
        _fanTargetCyclesPerSecond = 0.0;
      }
      return;
    }

    final animationPermitted = jexIconAnimationPermitted(
      connected: widget.connected,
      kind: widget.kind,
      stateActive: widget.active,
      continuousLoop: widget.continuousLoop,
    );
    if (!animationPermitted) {
      controller.stop();
      controller.value = 0;
      activityTransitionController.stop();
      activityTransitionController.value = 0;
      return;
    }
    if (!controller.isAnimating) _resumeCycleWithoutPhaseSnap();
  }

  @override
  void initState() {
    super.initState();
    WidgetsBinding.instance.addObserver(this);
    _refreshVoltageBoltGeometry();
    _systemReduceMotion = WidgetsBinding
        .instance
        .platformDispatcher
        .accessibilityFeatures
        .reduceMotion;
    controller = AnimationController(
      vsync: this,
      duration: jexIconAnimationDuration(
        widget.kind,
        voltageLevel: widget.voltageLevel,
        fanSpeedLevel: widget.level,
      ),
    );
    fanPhaseController = AnimationController.unbounded(vsync: this, value: 0.0);
    activityTransitionController = AnimationController(
      vsync: this,
      duration: const Duration(milliseconds: 340),
      value: widget.active ? 1 : 0,
    );
    _frostFromIntensity = jexPeltierFrostIntensity(widget.voltageLevel);
    _frostFromParticleCount = jexPeltierFrostParticleCount(widget.voltageLevel)
        .toDouble();
    frostTransitionController = AnimationController(
      vsync: this,
      duration: const Duration(milliseconds: 420),
    )..value = widget.kind == JexAnimatedIconKind.peltier ? 0 : 1;
    final initialSpeedLevel =
        widget.kind == JexAnimatedIconKind.speed && widget.active
        ? widget.level.clamp(0.0, 1.0).toDouble()
        : 0.0;
    _speedFromLevel = initialSpeedLevel;
    _speedTargetLevel = initialSpeedLevel;
    _indicatorLevelFrom = widget.level.clamp(0.0, 1.0).toDouble();
    _indicatorLevelTarget = _indicatorLevelFrom;
    indicatorLevelTransitionController = AnimationController(
      vsync: this,
      duration: const Duration(milliseconds: 520),
    )..value = 1;
    _warningFromLevel = widget.warning ? 1.0 : 0.0;
    _warningTargetLevel = _warningFromLevel;
    warningTransitionController = AnimationController(
      vsync: this,
      duration: const Duration(milliseconds: 280),
    )..value = 1;
    speedLevelTransitionController = AnimationController(
      vsync: this,
      duration: const Duration(milliseconds: 420),
    )..value = 1;
  }

  @override
  void didUpdateWidget(covariant JexAnimatedIcon oldWidget) {
    super.didUpdateWidget(oldWidget);
    if (widget.kind != oldWidget.kind || widget.size != oldWidget.size) {
      _refreshVoltageBoltGeometry();
    }
    if (!widget.connected) {
      _stopAnimationsForDisconnect();
      return;
    }
    if (widget.warning != oldWidget.warning ||
        widget.connected != oldWidget.connected) {
      _retargetWarningLevel(widget.connected && widget.warning);
    }
    if (widget.active != oldWidget.active) {
      if (widget.active) {
        _fanCoasting = false;
        unawaited(_animateActivityTransition(true));
      } else if (widget.kind != JexAnimatedIconKind.fan) {
        // Non-mechanical outputs settle to their stable OFF pose immediately.
        activityTransitionController.stop();
        activityTransitionController.value = 0;
      }
      // The connected Fan takes the separate phase-continuous coast path below.
    }
    if (widget.kind != oldWidget.kind) {
      indicatorLevelTransitionController.stop();
      _indicatorLevelFrom = widget.level.clamp(0.0, 1.0).toDouble();
      _indicatorLevelTarget = _indicatorLevelFrom;
      indicatorLevelTransitionController.value = 1;
    } else if (widget.kind != JexAnimatedIconKind.speed &&
        widget.kind != JexAnimatedIconKind.generic &&
        widget.level != oldWidget.level) {
      _retargetIndicatorLevel(widget.level);
    }
    final voltageChanged = widget.voltageLevel != oldWidget.voltageLevel;
    final fanVoltageChanged =
        widget.kind == JexAnimatedIconKind.fan && voltageChanged;
    final fanSpeedChanged =
        widget.kind == JexAnimatedIconKind.fan &&
        widget.level != oldWidget.level;
    final peltierVisualChanged =
        widget.kind == JexAnimatedIconKind.peltier &&
        (voltageChanged || widget.active != oldWidget.active);
    final speedVisualChanged =
        widget.kind == JexAnimatedIconKind.speed &&
        (oldWidget.kind != JexAnimatedIconKind.speed ||
            widget.active != oldWidget.active ||
            widget.valueKnown != oldWidget.valueKnown ||
            (widget.active && widget.level != oldWidget.level));

    if (speedVisualChanged) {
      _retargetSpeedLevel(
        widget.active && widget.valueKnown ? widget.level : 0.0,
        duration: widget.active
            ? const Duration(milliseconds: 420)
            : const Duration(milliseconds: 520),
      );
    } else if (oldWidget.kind == JexAnimatedIconKind.speed &&
        widget.kind != JexAnimatedIconKind.speed) {
      speedLevelTransitionController.stop();
    }

    if (widget.kind != oldWidget.kind) {
      if (widget.kind == JexAnimatedIconKind.fan) {
        controller.stop();
        controller.value = 0.0;
      } else {
        controller.duration = jexIconAnimationDuration(
          widget.kind,
          voltageLevel: widget.voltageLevel,
          fanSpeedLevel: widget.level,
        );
        controller.reset();
      }
    }

    if (oldWidget.kind == JexAnimatedIconKind.fan &&
        widget.kind != JexAnimatedIconKind.fan) {
      _resetFanRotation();
    }

    final fanActivationChanged =
        widget.kind == JexAnimatedIconKind.fan &&
        widget.active != oldWidget.active;
    if (widget.kind == JexAnimatedIconKind.fan &&
        widget.active &&
        (widget.kind != oldWidget.kind ||
            fanVoltageChanged ||
            fanSpeedChanged ||
            fanActivationChanged)) {
      _fanCoasting = false;
      _launchFanRotationRetarget(
        jexFanRotationCyclesPerSecond(
          voltageLevel: widget.voltageLevel,
          fanSpeedLevel: widget.level,
        ),
        transition: const Duration(milliseconds: 420),
      );
    }

    if (peltierVisualChanged) {
      // Retarget from the currently displayed frost state on voltage or ON/OFF changes.
      // If another change arrives mid-transition, continue from the interpolated value.
      final previousT = Curves.easeInOutCubic.transform(
        frostTransitionController.value,
      );
      final previousIntensity = jexPeltierFrostIntensity(
        oldWidget.voltageLevel,
      );
      final previousCount = jexPeltierFrostParticleCount(oldWidget.voltageLevel)
          .toDouble();
      _frostFromIntensity +=
          (previousIntensity - _frostFromIntensity) * previousT;
      _frostFromParticleCount +=
          (previousCount - _frostFromParticleCount) * previousT;
      if (widget.active) {
        // Voltage classes interpolate smoothly, but OFF itself never fades the
        // crystal. When OFF, freeze the currently displayed crystal appearance.
        frostTransitionController.duration = const Duration(milliseconds: 420);
        frostTransitionController.forward(from: 0);
      } else {
        frostTransitionController.stop();
        frostTransitionController.value = 0;
      }
    }

    if (widget.kind == JexAnimatedIconKind.fan &&
        oldWidget.active &&
        !widget.active) {
      unawaited(_coastFanToStop());
    }
    _syncAnimation();
  }

  @override
  void dispose() {
    WidgetsBinding.instance.removeObserver(this);
    controller.dispose();
    fanPhaseController.dispose();
    activityTransitionController.dispose();
    frostTransitionController.dispose();
    speedLevelTransitionController.dispose();
    indicatorLevelTransitionController.dispose();
    warningTransitionController.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    return RepaintBoundary(
      child: AnimatedBuilder(
        animation: Listenable.merge(<Listenable>[
          controller,
          fanPhaseController,
          activityTransitionController,
          frostTransitionController,
          speedLevelTransitionController,
          indicatorLevelTransitionController,
          warningTransitionController,
        ]),
        builder: (_, __) {
          final frostT = Curves.easeInOutCubic.transform(
            frostTransitionController.value,
          );
          final frostTargetIntensity = jexPeltierFrostIntensity(
            widget.voltageLevel,
          );
          final frostTargetCount = jexPeltierFrostParticleCount(
            widget.voltageLevel,
          ).toDouble();
          final frostIntensity =
              _frostFromIntensity +
              (frostTargetIntensity - _frostFromIntensity) * frostT;
          final frostParticleCount =
              _frostFromParticleCount +
              (frostTargetCount - _frostFromParticleCount) * frostT;
          final displayedLevel = widget.kind == JexAnimatedIconKind.speed
              ? _currentSpeedLevel()
              : _currentIndicatorLevel();
          return CustomPaint(
            size: Size.square(widget.size),
            painter: _JexIconPainter(
              kind: widget.kind,
              color: widget.color,
              progress: widget.kind == JexAnimatedIconKind.fan
                  ? jexNormalizedFanProgress(fanPhaseController.value)
                  : controller.value,
              active: widget.active,
              activity: activityTransitionController.value,
              level: displayedLevel,
              voltageLevel: widget.voltageLevel,
              frostIntensityOverride: frostIntensity,
              frostParticleCountOverride: frostParticleCount,
              warningStrength: _currentWarningLevel(),
              valueKnown: widget.valueKnown,
              fanCoasting: _fanCoasting,
              lightTheme: widget.lightTheme,
              voltageBoltGeometry: _voltageBoltGeometry,
              lightSurfaceColor: widget.lightSurfaceColor,
              lightOutlineColor: widget.lightOutlineColor,
            ),
          );
        },
      ),
    );
  }
}

class _JexIconPainter extends CustomPainter {
  final JexAnimatedIconKind kind;
  final Color color;
  final double progress;
  final bool active;
  final double activity;
  final double level;
  final int voltageLevel;
  final double? frostIntensityOverride;
  final double? frostParticleCountOverride;
  final double warningStrength;
  final bool valueKnown;
  final bool fanCoasting;
  final _JexVoltageBoltGeometry? voltageBoltGeometry;
  final bool lightTheme;
  final Color lightSurfaceColor;
  final Color lightOutlineColor;

  const _JexIconPainter({
    required this.kind,
    required this.color,
    required this.progress,
    required this.active,
    required this.activity,
    required this.level,
    required this.voltageLevel,
    required this.frostIntensityOverride,
    required this.frostParticleCountOverride,
    required this.warningStrength,
    required this.valueKnown,
    required this.fanCoasting,
    this.voltageBoltGeometry,
    required this.lightTheme,
    required this.lightSurfaceColor,
    required this.lightOutlineColor,
  });

  Paint _line(Color tint, double width) => Paint()
    ..color = tint
    ..style = PaintingStyle.stroke
    ..strokeWidth = width
    ..strokeCap = StrokeCap.round
    ..strokeJoin = StrokeJoin.round
    ..isAntiAlias = true;

  Paint _fill(Color tint) => Paint()
    ..color = tint
    ..style = PaintingStyle.fill
    ..isAntiAlias = true;

  Offset _polar(Offset center, double radius, double angle) => Offset(
    center.dx + math.cos(angle) * radius,
    center.dy + math.sin(angle) * radius,
  );

  void _drawOpenArrow(
    Canvas canvas,
    Offset tip,
    double direction,
    double length,
    Color tint,
    double strokeWidth,
  ) {
    final first = Offset(
      tip.dx - math.cos(direction - .72) * length,
      tip.dy - math.sin(direction - .72) * length,
    );
    final second = Offset(
      tip.dx - math.cos(direction + .72) * length,
      tip.dy - math.sin(direction + .72) * length,
    );
    final path = Path()
      ..moveTo(first.dx, first.dy)
      ..lineTo(tip.dx, tip.dy)
      ..lineTo(second.dx, second.dy);
    canvas.drawPath(path, _line(tint, strokeWidth));
  }

  void _drawBattery(
    Canvas canvas,
    double s,
    Color tint,
    Color track,
    double thermalLevel,
    double phase,
    double activity,
    double warning,
    Color ink,
  ) {
    // Precision thermal pack: chamfered shell, three recessed cells and a
    // temperature rail. Geometry is drawn directly on a 24-unit grid.
    final u = s / 24;
    final shell = Path()
      ..moveTo(u * 3.0, u * 7.2)
      ..lineTo(u * 16.9, u * 7.2)
      ..quadraticBezierTo(u * 18.2, u * 7.2, u * 18.2, u * 8.5)
      ..lineTo(u * 18.2, u * 15.7)
      ..quadraticBezierTo(u * 18.2, u * 17.0, u * 16.9, u * 17.0)
      ..lineTo(u * 3.0, u * 17.0)
      ..quadraticBezierTo(u * 1.8, u * 17.0, u * 1.8, u * 15.7)
      ..lineTo(u * 1.8, u * 8.5)
      ..quadraticBezierTo(u * 1.8, u * 7.2, u * 3.0, u * 7.2)
      ..close();
    final warningColor = Color.lerp(
      tint,
      const Color(0xFFFF755B),
      warning.clamp(0.0, 1.0).toDouble(),
    )!;
    final edge = warning > .01 ? warningColor : tint;
    final shellBounds = Rect.fromLTRB(u * 1.8, u * 7.2, u * 18.2, u * 17.0);
    canvas.drawPath(
      shell,
      _fill(const Color(0xFF07111C).withValues(alpha: .32)),
    );
    canvas.drawPath(
      shell,
      Paint()
        ..shader = LinearGradient(
          begin: Alignment.topLeft,
          end: Alignment.bottomRight,
          colors: <Color>[
            Color.lerp(track, ink, .18)!.withValues(alpha: .92),
            track.withValues(alpha: .72),
            Color.lerp(track, const Color(0xFF07111C), .58)!,
          ],
        ).createShader(shellBounds)
        ..style = PaintingStyle.fill
        ..isAntiAlias = true,
    );
    canvas.drawPath(shell, _line(edge, s * .054));
    final terminal = RRect.fromRectAndRadius(
      Rect.fromLTRB(u * 18.6, u * 10.0, u * 21.7, u * 14.2),
      Radius.circular(u * .78),
    );
    canvas.drawRRect(terminal, _fill(track.withValues(alpha: .88)));
    canvas.drawRRect(terminal, _line(edge.withValues(alpha: .92), s * .046));
    canvas.drawLine(
      Offset(u * 19.3, u * 10.9),
      Offset(u * 21.0, u * 10.9),
      _line(ink.withValues(alpha: .64), s * .035),
    );

    final inner = Rect.fromLTRB(u * 4.0, u * 9.0, u * 16.0, u * 15.2);
    const segments = 3;
    final gap = u * .72;
    final cellWidth = (inner.width - gap * 2) / segments;
    final fill = thermalLevel.clamp(0.0, 1.0).toDouble() * segments;
    canvas.save();
    canvas.clipPath(shell);
    for (var index = 0; index < segments; index++) {
      final rect = Rect.fromLTWH(
        inner.left + index * (cellWidth + gap),
        inner.top,
        cellWidth,
        inner.height,
      );
      final cell = RRect.fromRectAndRadius(rect, Radius.circular(u * .45));
      canvas.drawRRect(cell, _fill(ink.withValues(alpha: .13)));
      canvas.drawRRect(cell, _line(track.withValues(alpha: .56), s * .018));
      final amount = (fill - index).clamp(0.0, 1.0).toDouble();
      if (amount > .001) {
        final activeRect = Rect.fromLTRB(
          rect.left,
          rect.bottom - rect.height * amount,
          rect.right,
          rect.bottom,
        );
        canvas.drawRRect(
          RRect.fromRectAndRadius(activeRect, Radius.circular(u * .40)),
          _fill(edge.withValues(alpha: .94)),
        );
      }
    }
    if (activity > .005) {
      final scanX = inner.left + inner.width * (.12 + .76 * phase);
      canvas.drawLine(
        Offset(scanX, inner.top - u * .45),
        Offset(scanX, inner.bottom + u * .45),
        _line(ink.withValues(alpha: .34 * activity), s * .032),
      );
    }
    canvas.restore();

    canvas.drawLine(
      Offset(u * 4.0, u * 5.6),
      Offset(u * 13.8, u * 5.6),
      _line(ink.withValues(alpha: .46), s * .035),
    );
    canvas.drawLine(
      Offset(u * 5.0, u * 18.5),
      Offset(u * 14.7, u * 18.5),
      _line(track.withValues(alpha: .80), s * .045),
    );
    canvas.drawCircle(
      Offset(u * 15.7, u * 5.6),
      u * .55,
      _fill(warning > .005 ? warningColor : tint.withValues(alpha: .82)),
    );
    if (warning > .005) {
      canvas.drawCircle(
        Offset(u * 15.7, u * 5.6),
        u * (1.15 + .25 * warning),
        _line(warningColor.withValues(alpha: .42 * warning), s * .028),
      );
    }
  }

  void _drawHotside(
    Canvas canvas,
    double s,
    Color tint,
    Color track,
    double thermalLevel,
    double phase,
    double activity,
    double warning,
    Color ink,
  ) {
    // Industrial thermocouple: connector cap, insulated shaft, heat-sink ribs
    // and a separate sensing tip. Not a stock thermometer silhouette.
    final u = s / 24;
    final warningColor = Color.lerp(
      tint,
      const Color(0xFFFF755B),
      warning.clamp(0.0, 1.0).toDouble(),
    )!;
    final edge = warning > .01 ? warningColor : tint;
    final stem = RRect.fromRectAndRadius(
      Rect.fromLTRB(u * 9.25, u * 4.6, u * 14.75, u * 18.6),
      Radius.circular(u * 2.15),
    );
    final connector = RRect.fromRectAndRadius(
      Rect.fromLTRB(u * 8.35, u * 2.3, u * 15.65, u * 5.9),
      Radius.circular(u * 1.2),
    );
    final probeBounds = Rect.fromLTRB(u * 8.35, u * 2.3, u * 15.65, u * 21.8);
    final probePaint = Paint()
      ..shader = LinearGradient(
        begin: Alignment.centerLeft,
        end: Alignment.centerRight,
        colors: <Color>[
          track.withValues(alpha: .58),
          Color.lerp(track, ink, .22)!.withValues(alpha: .92),
          track.withValues(alpha: .48),
        ],
      ).createShader(probeBounds)
      ..style = PaintingStyle.fill
      ..isAntiAlias = true;
    canvas.drawRRect(stem, probePaint);
    canvas.drawRRect(stem, _line(edge, s * .056));
    canvas.drawRRect(connector, _fill(track.withValues(alpha: .92)));
    canvas.drawRRect(connector, _line(edge, s * .056));
    canvas.drawLine(
      Offset(u * 9.5, u * 3.9),
      Offset(u * 14.5, u * 3.9),
      _line(ink.withValues(alpha: .58), s * .032),
    );

    for (var fin = 0; fin < 3; fin++) {
      final y = u * (8.0 + fin * 2.35);
      canvas.drawLine(
        Offset(u * 5.9, y),
        Offset(u * 8.6, y),
        _line(track.withValues(alpha: .95), s * .060),
      );
      canvas.drawLine(
        Offset(u * 6.45, y + u * .38),
        Offset(u * 8.55, y + u * .38),
        _line(ink.withValues(alpha: .38), s * .020),
      );
    }

    final bulbCenter = Offset(u * 12.0, u * 18.7);
    final bulbRadius = u * 3.25;
    canvas.drawCircle(
      bulbCenter,
      bulbRadius,
      _fill(Color.lerp(track, const Color(0xFF07111C), .28)!),
    );
    canvas.drawCircle(bulbCenter, bulbRadius, _line(edge, s * .056));
    canvas.drawCircle(bulbCenter, u * 2.08, _fill(edge.withValues(alpha: .88)));

    final level = thermalLevel.clamp(0.0, 1.0).toDouble();
    final bottom = u * 16.7;
    final top = bottom - u * (2.0 + 9.8 * level);
    canvas.drawLine(
      Offset(u * 12.0, bottom),
      Offset(u * 12.0, top),
      _line(ink.withValues(alpha: .24), s * .16),
    );
    canvas.drawLine(
      Offset(u * 12.0, bottom),
      Offset(u * 12.0, top),
      _line(edge, s * .078),
    );
    if (activity > .005) {
      final shimmerY = bottom - (bottom - top) * phase;
      canvas.drawLine(
        Offset(u * 10.9, shimmerY),
        Offset(u * 13.1, shimmerY),
        _line(ink.withValues(alpha: .66 * activity), s * .030),
      );
    }
    if (warning > .005) {
      final crown = Path()
        ..moveTo(u * 8.2, u * 7.0)
        ..lineTo(u * 9.4, u * 6.0)
        ..lineTo(u * 14.6, u * 6.0)
        ..lineTo(u * 15.8, u * 7.0);
      canvas.drawPath(
        crown,
        _line(warningColor.withValues(alpha: .60 * warning), s * .040),
      );
    }
  }

  void _drawVoltage(
    Canvas canvas,
    double s,
    Color tint,
    Color ink,
    double phase,
    double activity,
    double strength,
  ) {
    final geometry = voltageBoltGeometry;
    final bolt = geometry?.path ?? jexVoltageBoltPath(s);
    final core = jexVoltageBoltCorePath(s);
    final bounds = bolt.getBounds();

    // Layered enamel body, inset relief and a stable silhouette. Only the
    // clipped internal filament moves; the outside edge never animates.
    final shadow = Path()..addPath(bolt, Offset(s * .018, s * .024));
    canvas.drawPath(
      shadow,
      _fill(const Color(0xFF05090F).withValues(alpha: .32)),
    );
    canvas.drawPath(
      bolt,
      Paint()
        ..shader = LinearGradient(
          begin: Alignment.topLeft,
          end: Alignment.bottomRight,
          colors: <Color>[
            Color.lerp(tint, Colors.white, .34)!,
            tint,
            Color.lerp(tint, const Color(0xFF111827), .22)!,
          ],
          stops: const <double>[0, .46, 1],
        ).createShader(bounds)
        ..style = PaintingStyle.fill
        ..isAntiAlias = true,
    );
    canvas.drawPath(
      bolt,
      _line(
        Color.lerp(tint, Colors.white, .76)!.withValues(alpha: .78),
        s * .035,
      ),
    );
    canvas.save();
    canvas.clipPath(bolt);
    canvas.drawPath(
      core,
      _fill(Color.lerp(tint, Colors.white, .48)!.withValues(alpha: .30)),
    );
    final relief = Path()
      ..moveTo(
        bounds.left + bounds.width * .50,
        bounds.top + bounds.height * .12,
      )
      ..lineTo(
        bounds.left + bounds.width * .34,
        bounds.top + bounds.height * .48,
      );
    canvas.drawPath(relief, _line(ink.withValues(alpha: .36), s * .026));
    _drawVoltageEnergyPulse(
      canvas,
      geometry,
      s,
      phase,
      tint,
      activity * strength,
      ink,
    );
    canvas.restore();
  }

  void _drawAdaptive(
    Canvas canvas,
    double s,
    Color tint,
    Color track,
    double phase,
    double activity,
    Color ink,
  ) {
    // Two distinct flow channels converge on a compact controller core.
    // Arrowheads carry direction so the glyph cannot be mistaken for refresh.
    final u = s / 24;
    final top = Path()
      ..moveTo(u * 3.0, u * 11.2)
      ..cubicTo(u * 4.2, u * 6.0, u * 8.4, u * 3.9, u * 12.3, u * 5.4)
      ..cubicTo(u * 15.1, u * 6.4, u * 17.1, u * 8.1, u * 19.3, u * 9.4);
    final bottom = Path()
      ..moveTo(u * 21.0, u * 13.0)
      ..cubicTo(u * 19.8, u * 18.0, u * 15.8, u * 20.2, u * 11.7, u * 18.7)
      ..cubicTo(u * 8.9, u * 17.7, u * 6.8, u * 15.8, u * 4.6, u * 14.5);
    final offset = math.sin(phase * math.pi * 2) * u * .34 * activity;
    canvas.drawPath(top, _line(track.withValues(alpha: .62), s * .11));
    canvas.drawPath(bottom, _line(track.withValues(alpha: .62), s * .11));
    canvas.drawPath(top, _line(tint, s * .070));
    canvas.drawPath(bottom, _line(tint.withValues(alpha: .90), s * .070));
    _drawOpenArrow(
      canvas,
      Offset(u * 19.2, u * 9.4 + offset),
      .56,
      u * 2.35,
      tint,
      s * .068,
    );
    _drawOpenArrow(
      canvas,
      Offset(u * 4.6, u * 14.5 - offset),
      math.pi + .56,
      u * 2.35,
      tint.withValues(alpha: .92),
      s * .068,
    );

    final core = RRect.fromRectAndRadius(
      Rect.fromLTRB(u * 8.4, u * 8.4, u * 15.6, u * 15.6),
      Radius.circular(u * 1.55),
    );
    canvas.drawRRect(core, _fill(track.withValues(alpha: .92)));
    canvas.drawRRect(core, _line(tint, s * .055));
    canvas.drawLine(
      Offset(u * 10.0, u * 12.0),
      Offset(u * 14.0, u * 12.0),
      _line(tint.withValues(alpha: .92), s * .050),
    );
    canvas.drawLine(
      Offset(u * 12.0, u * 10.0),
      Offset(u * 12.0, u * 14.0),
      _line(tint.withValues(alpha: .72), s * .040),
    );
    for (final point in <Offset>[
      Offset(u * 8.7, u * 8.7),
      Offset(u * 15.3, u * 8.7),
      Offset(u * 8.7, u * 15.3),
      Offset(u * 15.3, u * 15.3),
    ]) {
      canvas.drawCircle(point, u * .34, _fill(ink.withValues(alpha: .46)));
    }
  }

  void _drawSnowflake(
    Canvas canvas,
    double s,
    Offset center,
    double radius,
    double rotation,
    Color tint,
    Color track,
    double activity,
    Color ink,
  ) {
    // The thermoelectric stack is the dominant shape: two separated thermal
    // plates, junction blocks, hot-side lanes and a small cold-side crystal.
    final outer = Rect.fromCircle(center: center, radius: radius * .98);
    final module = RRect.fromRectAndRadius(
      outer.deflate(s * .022),
      Radius.circular(s * .065),
    );
    const warm = Color(0xFFFFA56B);
    canvas.drawRRect(
      module,
      Paint()
        ..shader = LinearGradient(
          begin: Alignment.topLeft,
          end: Alignment.bottomRight,
          colors: <Color>[
            Color.lerp(track, ink, .22)!.withValues(alpha: .94),
            track.withValues(alpha: .62),
            Color.lerp(track, const Color(0xFF07111C), .54)!,
          ],
        ).createShader(outer)
        ..style = PaintingStyle.fill
        ..isAntiAlias = true,
    );
    canvas.drawRRect(module, _line(tint.withValues(alpha: .95), s * .048));

    final left = RRect.fromRectAndRadius(
      Rect.fromLTRB(
        center.dx - radius * .72,
        center.dy - radius * .56,
        center.dx - radius * .08,
        center.dy + radius * .56,
      ),
      Radius.circular(s * .032),
    );
    final right = RRect.fromRectAndRadius(
      Rect.fromLTRB(
        center.dx + radius * .08,
        center.dy - radius * .56,
        center.dx + radius * .72,
        center.dy + radius * .56,
      ),
      Radius.circular(s * .032),
    );
    canvas.drawRRect(left, _fill(warm.withValues(alpha: .18)));
    canvas.drawRRect(left, _line(warm.withValues(alpha: .78), s * .030));
    canvas.drawRRect(right, _fill(tint.withValues(alpha: .18)));
    canvas.drawRRect(right, _line(tint.withValues(alpha: .78), s * .030));

    for (var column = 0; column < 3; column++) {
      final x = center.dx - radius * .48 + column * radius * .33;
      for (var row = 0; row < 2; row++) {
        final y = center.dy - radius * .28 + row * radius * .56;
        final coldColumn = column == 2;
        final cell = RRect.fromRectAndRadius(
          Rect.fromCenter(
            center: Offset(x, y),
            width: radius * .20,
            height: radius * .26,
          ),
          Radius.circular(s * .018),
        );
        canvas.drawRRect(
          cell,
          _fill((coldColumn ? tint : warm).withValues(alpha: .78)),
        );
      }
    }

    canvas.drawLine(
      Offset(center.dx, center.dy - radius * .63),
      Offset(center.dx, center.dy + radius * .63),
      _line(ink.withValues(alpha: .50), s * .026),
    );
    for (var lane = 0; lane < 2; lane++) {
      final y = center.dy + (lane == 0 ? -radius * .18 : radius * .18);
      final wave = Path()
        ..moveTo(center.dx - radius * .66, y)
        ..cubicTo(
          center.dx - radius * .51,
          y - radius * .13,
          center.dx - radius * .37,
          y + radius * .13,
          center.dx - radius * .22,
          y,
        );
      canvas.drawPath(
        wave,
        _line(warm.withValues(alpha: .76 + .18 * activity), s * .030),
      );
    }

    canvas.save();
    canvas.translate(center.dx + radius * .42, center.dy);
    canvas.rotate(rotation);
    final crystal = Path()
      ..moveTo(0, -radius * .30)
      ..lineTo(0, radius * .30)
      ..moveTo(-radius * .23, -radius * .16)
      ..lineTo(radius * .23, radius * .16)
      ..moveTo(-radius * .23, radius * .16)
      ..lineTo(radius * .23, -radius * .16);
    canvas.drawPath(crystal, _line(tint.withValues(alpha: .92), s * .036));
    for (var arm = 0; arm < 4; arm++) {
      final angle = -math.pi / 2 + arm * math.pi / 2;
      final base = Offset(
        math.cos(angle) * radius * .15,
        math.sin(angle) * radius * .15,
      );
      final a = Offset(
        base.dx + math.cos(angle - .72) * radius * .11,
        base.dy + math.sin(angle - .72) * radius * .11,
      );
      final b = Offset(
        base.dx + math.cos(angle + .72) * radius * .11,
        base.dy + math.sin(angle + .72) * radius * .11,
      );
      final branch = Path()
        ..moveTo(a.dx, a.dy)
        ..lineTo(base.dx, base.dy)
        ..lineTo(b.dx, b.dy);
      canvas.drawPath(branch, _line(tint.withValues(alpha: .78), s * .026));
    }
    canvas.restore();
    canvas.drawLine(
      Offset(center.dx - radius * .74, center.dy - radius * .72),
      Offset(center.dx + radius * .74, center.dy - radius * .72),
      _line(ink.withValues(alpha: .44), s * .024),
    );
  }

  void _drawPeltier(
    Canvas canvas,
    double s,
    Color tint,
    Color track,
    double phase,
    double frostPower,
    double particleCount,
    double activity,
    Color ink,
  ) {
    final center = Offset(s * .50, s * .50);
    final rotation = activity > .005
        ? math.sin(phase * math.pi * 2) * .018
        : 0.0;
    _drawSnowflake(
      canvas,
      s,
      center,
      s * .34,
      rotation,
      tint,
      track,
      frostPower,
      ink,
    );
    if (activity <= .005 || frostPower <= .005) return;
    final count = particleCount.round().clamp(2, 6).toInt();
    final orbitRadius = s * .445;
    for (var index = 0; index < count; index++) {
      final angle = phase * math.pi * 2 + index * math.pi * 2 / count;
      final point = _polar(center, orbitRadius, angle);
      final alpha = (.11 + .18 * frostPower) * activity;
      canvas.drawCircle(
        point,
        s * (.018 + .008 * (index.isEven ? 1 : frostPower)),
        _fill((index.isEven ? ink : tint).withValues(alpha: alpha)),
      );
    }
  }

  void _drawFan(
    Canvas canvas,
    double s,
    Color tint,
    Color track,
    double phase,
    double activity,
    bool coasting,
    Color ink,
  ) {
    final center = Offset(s * .50, s * .50);
    final rotorAngle = phase * math.pi * 2;
    final radius = s * .405;
    final housing = Rect.fromCircle(center: center, radius: radius);
    // Broken shroud arcs keep the blade assembly legible and avoid stacked rings.
    canvas.drawArc(
      housing,
      -math.pi * .88,
      math.pi * .58,
      false,
      _line(track.withValues(alpha: .92), s * .050),
    );
    canvas.drawArc(
      housing,
      math.pi * .30,
      math.pi * .58,
      false,
      _line(track.withValues(alpha: .92), s * .050),
    );
    canvas.drawArc(
      Rect.fromCircle(center: center, radius: radius - s * .075),
      -math.pi * .62,
      math.pi * 1.22,
      false,
      _line(tint.withValues(alpha: .24 + .18 * activity), s * .025),
    );

    for (var blade = 0; blade < 3; blade++) {
      final angle = rotorAngle + blade * math.pi * 2 / 3;
      final start = _polar(center, s * .075, angle);
      final controlA = _polar(center, s * .205, angle - .06);
      final controlB = _polar(center, s * .332, angle - .39);
      final tip = _polar(center, s * .365, angle - .53);
      final returnA = _polar(center, s * .292, angle - .11);
      final returnB = _polar(center, s * .145, angle + .19);
      final bladePath = Path()
        ..moveTo(start.dx, start.dy)
        ..cubicTo(
          controlA.dx,
          controlA.dy,
          controlB.dx,
          controlB.dy,
          tip.dx,
          tip.dy,
        )
        ..cubicTo(
          returnA.dx,
          returnA.dy,
          returnB.dx,
          returnB.dy,
          start.dx,
          start.dy,
        )
        ..close();
      final bladeTint = Color.lerp(track, tint, .18 + .18 * activity)!;
      canvas.drawPath(bladePath, _fill(bladeTint.withValues(alpha: .82)));
      canvas.drawPath(
        bladePath,
        _line(tint.withValues(alpha: coasting ? .72 : .96), s * .042),
      );
      final highlight = Path()
        ..moveTo(controlA.dx, controlA.dy)
        ..cubicTo(
          controlB.dx,
          controlB.dy,
          tip.dx - math.cos(angle - .53) * s * .035,
          tip.dy - math.sin(angle - .53) * s * .035,
          tip.dx,
          tip.dy,
        );
      canvas.drawPath(
        highlight,
        _line(ink.withValues(alpha: .42 + .20 * activity), s * .020),
      );
    }

    // Bearing, inset hub, spindle and three fasteners.
    canvas.drawCircle(center, s * .118, _fill(track.withValues(alpha: .96)));
    canvas.drawCircle(
      center,
      s * .118,
      _line(ink.withValues(alpha: .42), s * .025),
    );
    canvas.drawCircle(center, s * .086, _fill(Color.lerp(track, tint, .22)!));
    canvas.drawCircle(center, s * .086, _line(tint, s * .046));
    canvas.drawCircle(center, s * .034, _fill(tint));
    canvas.drawCircle(
      Offset(center.dx - s * .025, center.dy - s * .029),
      s * .014,
      _fill(ink.withValues(alpha: .76)),
    );
    for (var bolt = 0; bolt < 3; bolt++) {
      final point = _polar(
        center,
        s * .102,
        -math.pi / 2 + bolt * math.pi * 2 / 3,
      );
      canvas.drawCircle(point, s * .012, _fill(ink.withValues(alpha: .62)));
    }
  }

  void _drawSpeed(
    Canvas canvas,
    double s,
    Color tint,
    Color track,
    double value,
    bool known,
    double opacity,
    Color ink,
  ) {
    final center = Offset(s * .50, s * .63);
    final radius = s * .36;
    final gauge = Rect.fromCircle(center: center, radius: radius);
    const start = math.pi;
    const sweep = math.pi;
    canvas.drawArc(
      gauge,
      start,
      sweep,
      false,
      _line(track.withValues(alpha: .94), s * .072),
    );

    // Nine purposeful graduations; the high-speed zone is identified by hue.
    const tickCount = 9;
    for (var tick = 0; tick < tickCount; tick++) {
      final angle = start + sweep * tick / (tickCount - 1);
      final major = tick.isEven;
      final inner = _polar(center, radius * (major ? .72 : .81), angle);
      final outer = _polar(center, radius * .99, angle);
      final tickTint = tick >= 7
          ? const Color(0xFFFF8567)
          : tint.withValues(alpha: major ? .92 : .58);
      canvas.drawLine(inner, outer, _line(tickTint, s * (major ? .043 : .029)));
    }

    final normalized = value.clamp(0.0, 1.0).toDouble();
    if (known) {
      canvas.drawArc(
        gauge,
        start,
        sweep * normalized,
        false,
        _line(tint.withValues(alpha: .98 * opacity), s * .064),
      );
      final angle = start + sweep * normalized;
      final tip = _polar(center, radius * .77, angle);
      final baseLeft = _polar(center, s * .052, angle + math.pi / 2);
      final baseRight = _polar(center, s * .052, angle - math.pi / 2);
      final needle = Path()
        ..moveTo(baseLeft.dx, baseLeft.dy)
        ..lineTo(tip.dx, tip.dy)
        ..lineTo(baseRight.dx, baseRight.dy)
        ..close();
      canvas.drawPath(needle, _fill(tint.withValues(alpha: .96 * opacity)));
      canvas.drawLine(
        center,
        tip,
        _line(ink.withValues(alpha: .62 * opacity), s * .022),
      );
    }
    canvas.drawCircle(center, s * .092, _fill(track));
    canvas.drawCircle(
      center,
      s * .092,
      _line(ink.withValues(alpha: .52), s * .024),
    );
    canvas.drawCircle(center, s * .059, _fill(Color.lerp(track, tint, .26)!));
    canvas.drawCircle(
      center,
      s * .036,
      _fill(known ? tint : track.withValues(alpha: .72)),
    );
    canvas.drawCircle(
      Offset(center.dx - s * .012, center.dy - s * .014),
      s * .012,
      _fill(ink.withValues(alpha: .70)),
    );
  }

  void _drawLed(
    Canvas canvas,
    double s,
    Color tint,
    Color track,
    double phase,
    double brightness,
    double activity,
    Color ink,
  ) {
    final u = s / 24;
    final center = Offset(u * 12, u * 10.0);
    final strength = brightness.clamp(0.0, 1.0).toDouble();
    final pulse = activity > .005
        ? .82 + .14 * math.sin(phase * math.pi * 2)
        : .62;
    final lens = Path()
      ..moveTo(u * 12, u * 2.2)
      ..lineTo(u * 17.8, u * 5.8)
      ..lineTo(u * 18.6, u * 11.0)
      ..lineTo(u * 15.8, u * 16.3)
      ..lineTo(u * 8.2, u * 16.3)
      ..lineTo(u * 5.4, u * 11.0)
      ..lineTo(u * 6.2, u * 5.8)
      ..close();
    final lensBounds = Rect.fromLTRB(u * 5.4, u * 2.2, u * 18.6, u * 16.3);
    canvas.drawPath(
      lens,
      Paint()
        ..shader = LinearGradient(
          begin: Alignment.topLeft,
          end: Alignment.bottomRight,
          colors: <Color>[
            tint.withValues(alpha: .12 + .18 * strength),
            tint.withValues(alpha: .04 + .10 * strength),
            track.withValues(alpha: .34),
          ],
        ).createShader(lensBounds)
        ..style = PaintingStyle.fill
        ..isAntiAlias = true,
    );
    canvas.drawPath(lens, _line(tint.withValues(alpha: .96), s * .060));
    final innerLens = Rect.fromCenter(
      center: center,
      width: u * 7.2,
      height: u * 7.2,
    );
    canvas.drawOval(
      innerLens,
      _fill(tint.withValues(alpha: (.08 + .26 * strength) * pulse)),
    );
    canvas.drawOval(
      innerLens,
      _line(ink.withValues(alpha: .42 + .16 * strength), s * .025),
    );
    canvas.drawCircle(
      center,
      u * (1.65 + 1.15 * strength),
      _fill(tint.withValues(alpha: (.24 + .58 * strength) * pulse)),
    );
    canvas.drawCircle(
      Offset(center.dx - u * .52, center.dy - u * .68),
      u * .74,
      _fill(ink.withValues(alpha: .72 * strength)),
    );
    for (var ray = 0; ray < 4; ray++) {
      final angle = -math.pi / 2 + (ray - 1.5) * .44;
      final inner = _polar(center, u * 7.7, angle);
      final outer = _polar(center, u * (9.0 + .7 * pulse), angle);
      canvas.drawLine(
        inner,
        outer,
        _line(tint.withValues(alpha: (.36 + .46 * strength) * pulse), s * .038),
      );
    }
    canvas.drawLine(
      Offset(u * 8.2, u * 18.4),
      Offset(u * 15.8, u * 18.4),
      _line(tint.withValues(alpha: .92), s * .052),
    );
    canvas.drawLine(
      Offset(u * 9.3, u * 20.3),
      Offset(u * 14.7, u * 20.3),
      _line(track.withValues(alpha: .96), s * .048),
    );
    canvas.drawLine(
      Offset(u * 10.2, u * 22.0),
      Offset(u * 13.8, u * 22.0),
      _line(ink.withValues(alpha: .44), s * .028),
    );
  }

  void _drawBluetooth(Canvas canvas, double s, Color tint) {
    final u = s / 24;
    final x = u * 12.0;
    final path = Path()
      ..moveTo(x, u * 2.2)
      ..lineTo(u * 18.1, u * 7.1)
      ..lineTo(x, u * 12.0)
      ..lineTo(u * 18.1, u * 16.9)
      ..lineTo(x, u * 21.8)
      ..lineTo(x, u * 2.2)
      ..moveTo(u * 5.2, u * 6.1)
      ..lineTo(u * 17.2, u * 17.9)
      ..moveTo(u * 5.2, u * 17.9)
      ..lineTo(u * 17.2, u * 6.1);
    canvas.drawPath(path, _line(tint.withValues(alpha: .94), s * .070));
    for (final point in <Offset>[
      Offset(x, u * 2.2),
      Offset(x, u * 21.8),
      Offset(u * 5.2, u * 6.1),
      Offset(u * 5.2, u * 17.9),
    ]) {
      canvas.drawCircle(point, u * .54, _fill(tint));
    }
    canvas.drawCircle(
      Offset(x, u * 12),
      u * .85,
      _fill(Color.lerp(tint, Colors.white, .30)!.withValues(alpha: .92)),
    );
  }

  void _drawGeneric(Canvas canvas, double s, Color tint, Color track) {
    final u = s / 24;
    final ink = Color.lerp(track, Colors.white, .58)!;
    final center = Offset(u * 12, u * 12);
    // Faceted signal crystal with a single clear diamond silhouette and
    // internal planes; deliberately not a stock starburst glyph.
    final crystal = Path()
      ..moveTo(u * 12, u * 2.5)
      ..lineTo(u * 18.8, u * 7.1)
      ..lineTo(u * 20.2, u * 15.7)
      ..lineTo(u * 12, u * 21.5)
      ..lineTo(u * 3.8, u * 15.7)
      ..lineTo(u * 5.2, u * 7.1)
      ..close();
    canvas.drawPath(crystal, _fill(track.withValues(alpha: .35)));
    canvas.drawPath(crystal, _line(tint, s * .060));
    final facets = Path()
      ..moveTo(center.dx, u * 2.5)
      ..lineTo(u * 9.2, u * 11.3)
      ..lineTo(u * 3.8, u * 15.7)
      ..moveTo(center.dx, u * 2.5)
      ..lineTo(u * 14.8, u * 11.3)
      ..lineTo(u * 20.2, u * 15.7)
      ..moveTo(u * 9.2, u * 11.3)
      ..lineTo(u * 14.8, u * 11.3)
      ..lineTo(center.dx, u * 21.5);
    canvas.drawPath(facets, _line(ink.withValues(alpha: .56), s * .027));
    final inner = Path()
      ..moveTo(u * 12, u * 7.4)
      ..lineTo(u * 15.5, u * 12)
      ..lineTo(u * 12, u * 16.6)
      ..lineTo(u * 8.5, u * 12)
      ..close();
    canvas.drawPath(inner, _fill(tint.withValues(alpha: .20)));
    canvas.drawCircle(center, u * 1.65, _fill(tint));
    canvas.drawCircle(
      Offset(center.dx - u * .34, center.dy - u * .42),
      u * .48,
      _fill(ink.withValues(alpha: .72)),
    );
  }

  void _drawVoltageEnergyPulse(
    Canvas canvas,
    _JexVoltageBoltGeometry? geometry,
    double s,
    double phase,
    Color tint,
    double strength,
    Color ink,
  ) {
    final energyPath = geometry?.energyPath;
    final metric = geometry?.energyMetric;
    if (energyPath == null || metric == null || strength <= .005) return;
    canvas.drawPath(energyPath, _line(ink.withValues(alpha: .24), s * .035));
    final pulse = jexVoltageEnergyPulsePath(
      metric: metric,
      progress: phase,
      strength: strength,
    );
    if (pulse == null) return;
    canvas.drawPath(
      pulse,
      _line(tint.withValues(alpha: .92 * strength), s * .092),
    );
    canvas.drawPath(
      pulse,
      _line(ink.withValues(alpha: .70 * strength), s * .030),
    );
  }

  @override
  void paint(Canvas canvas, Size size) {
    final s = size.shortestSide;
    if (!s.isFinite ||
        s <= 0 ||
        !size.width.isFinite ||
        !size.height.isFinite) {
      return;
    }
    final phase = progress.isFinite ? progress.clamp(0.0, 1.0).toDouble() : 0.0;
    final levelSafe = valueKnown ? level.clamp(0.0, 1.0).toDouble() : 0.0;
    final strength = activity.isFinite
        ? activity.clamp(0.0, 1.0).toDouble()
        : 0.0;
    final warning = warningStrength.isFinite
        ? warningStrength.clamp(0.0, 1.0).toDouble()
        : 0.0;
    final frostPower = (frostIntensityOverride ?? .24)
        .clamp(0.0, 1.0)
        .toDouble();
    final frostCount = frostParticleCountOverride ?? 2.0;
    final tint = color;
    final track = lightTheme
        ? lightOutlineColor.withValues(alpha: .32)
        : const Color(0xFFDCE8F6).withValues(alpha: .24);
    final ink = lightTheme ? lightSurfaceColor : const Color(0xFFF5F8FD);
    final activityStrength = active ? strength : (fanCoasting ? strength : 0.0);
    final warningTint = Color.lerp(
      tint,
      const Color(0xFFFF725E),
      warning * .58,
    )!;

    canvas.save();
    canvas.translate((size.width - s) / 2, (size.height - s) / 2);
    switch (kind) {
      case JexAnimatedIconKind.battery:
        _drawBattery(
          canvas,
          s,
          warning > .005 ? warningTint : tint,
          track,
          levelSafe,
          phase,
          activityStrength,
          warning,
          ink,
        );
        break;
      case JexAnimatedIconKind.hotside:
        _drawHotside(
          canvas,
          s,
          warning > .005 ? warningTint : tint,
          track,
          levelSafe,
          phase,
          activityStrength,
          warning,
          ink,
        );
        break;
      case JexAnimatedIconKind.voltage:
        _drawVoltage(canvas, s, tint, ink, phase, activityStrength, levelSafe);
        break;
      case JexAnimatedIconKind.adaptive:
        _drawAdaptive(canvas, s, tint, track, phase, activityStrength, ink);
        break;
      case JexAnimatedIconKind.peltier:
        _drawPeltier(
          canvas,
          s,
          tint,
          track,
          phase,
          frostPower,
          frostCount,
          activityStrength,
          ink,
        );
        break;
      case JexAnimatedIconKind.fan:
        _drawFan(
          canvas,
          s,
          tint,
          track,
          phase,
          activityStrength,
          fanCoasting,
          ink,
        );
        break;
      case JexAnimatedIconKind.speed:
        _drawSpeed(
          canvas,
          s,
          tint,
          track,
          levelSafe,
          valueKnown,
          active ? strength : .72,
          ink,
        );
        break;
      case JexAnimatedIconKind.led:
        _drawLed(
          canvas,
          s,
          tint,
          track,
          phase,
          levelSafe,
          activityStrength,
          ink,
        );
        break;
      case JexAnimatedIconKind.bluetooth:
        _drawBluetooth(canvas, s, tint);
        break;
      case JexAnimatedIconKind.generic:
        _drawGeneric(canvas, s, tint, track);
        break;
    }
    canvas.restore();
  }

  @override
  bool shouldRepaint(covariant _JexIconPainter oldDelegate) =>
      oldDelegate.kind != kind ||
      oldDelegate.color != color ||
      oldDelegate.progress != progress ||
      oldDelegate.active != active ||
      oldDelegate.activity != activity ||
      oldDelegate.level != level ||
      oldDelegate.voltageLevel != voltageLevel ||
      oldDelegate.warningStrength != warningStrength ||
      oldDelegate.valueKnown != valueKnown ||
      oldDelegate.fanCoasting != fanCoasting ||
      oldDelegate.voltageBoltGeometry != voltageBoltGeometry ||
      oldDelegate.frostIntensityOverride != frostIntensityOverride ||
      oldDelegate.frostParticleCountOverride != frostParticleCountOverride ||
      oldDelegate.lightTheme != lightTheme ||
      oldDelegate.lightSurfaceColor != lightSurfaceColor ||
      oldDelegate.lightOutlineColor != lightOutlineColor;
}
Formatted 1 file (1 changed) in 0.03 seconds.
===== 
