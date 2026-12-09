import 'package:flutter/material.dart';

/// Static Phosphor action glyph used for navigation, settings and commands.
///
/// Data-driven device/status indicators use JexAnimatedIcon. Action glyphs remain
/// static so the App never animates a control merely to make it look interactive.
class JexAnimatedGlyph extends StatelessWidget {
  final IconData icon;
  final Color color;
  final double size;

  const JexAnimatedGlyph({
    super.key,
    required this.icon,
    required this.color,
    this.size = 24,
  });

  @override
  Widget build(BuildContext context) {
    return RepaintBoundary(
      child: Icon(icon, size: size, color: color),
    );
  }
}

/// One shared surface for the JEX Signal status-icon family.
///
/// The glyph carries the semantic accent; the frame remains a quiet, neutral
/// surface with a restrained accent edge. Geometry scales proportionally so the
/// 38 dp Home tile and 42 dp control-row tile share the same visual language.
class JexStatusIconTile extends StatelessWidget {
  const JexStatusIconTile({
    super.key,
    required this.accent,
    required this.lightTheme,
    required this.child,
    this.size = 38,
  });

  final Color accent;
  final bool lightTheme;
  final Widget child;
  final double size;

  @override
  Widget build(BuildContext context) {
    final baseSurface = lightTheme
        ? const Color(0xFFF3F6FA)
        : const Color(0xFF161E2A);
    final background = Color.alphaBlend(
      accent.withValues(alpha: lightTheme ? .045 : .075),
      baseSurface,
    );
    final highlight = Color.alphaBlend(
      accent.withValues(alpha: lightTheme ? .018 : .032),
      baseSurface,
    );
    final borderColor = accent.withValues(alpha: lightTheme ? .26 : .34);
    return AnimatedContainer(
      width: size,
      height: size,
      duration: const Duration(milliseconds: 220),
      curve: Curves.easeOutCubic,
      decoration: BoxDecoration(
        gradient: LinearGradient(
          begin: Alignment.topLeft,
          end: Alignment.bottomRight,
          colors: <Color>[highlight, background],
        ),
        borderRadius: BorderRadius.circular(size * .28),
        border: Border.all(color: borderColor, width: 1.0),
        boxShadow: <BoxShadow>[
          BoxShadow(
            color: const Color(0xFF07111D)
                .withValues(alpha: lightTheme ? .055 : .24),
            blurRadius: size * .13,
            offset: Offset(0, size * .045),
          ),
        ],
      ),
      child: Center(child: child),
    );
  }
}
Formatted 1 file (1 changed) in 0.00 seconds.
