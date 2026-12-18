# Deagzzz text style variants (found in the references)
Each image: LEFT = deagzzz reference, RIGHT = my code. Code = `tools/xs_deagzzz/styles/<name>.json`, drawn by `tools/xs_deagzzz/DeagzzzText.tsx`.
Punctuation " “ ” ! - * , ? ' is always white (user rule). Timer colons/dots keep the text colour.

## deagzzz_v_name_tag
![deagzzz_v_name_tag](deagzzz_variants/cmp_deagzzz_v_name_tag.jpg)
- **Based on:** `deagzzz_name_light_glow`
- **Used for:** Name tag the first time a person shows up (USAIN BOLT / ISHOWSPEED).
- **What changed:** Italic, size 86 (was 80), pop-in. NEW: a triangle pointer under the text (pointer.size 70, colour = fill colour) that points at the person. Colours seen: yellow #ffe81a, red #ff2a1a, cyan #3ad8ff.

```json
{
 "name": "deagzzz_v_name_tag",
 "display_name": "deagzzz_v_name_tag",
 "usage": "first time a person is on screen: put it right above their head",
 "description": "Name tag over a person: BoldItalic name in one colour (yellow / red / cyan) with a small down-pointing triangle under it in the same colour. Pops in.",
 "main_color": "#ffe81a",
 "color_tokens": {
  "main_color": "any light colour, e.g. #28ebe1 aqua, #3cf03c green, #46b4ff sky, #b9f528 lime, #ff6ec8 pink",
  "$light": "main_color mixed with 25% white",
  "$main": "main_color",
  "$dark": "main_color mixed with 50% black",
  "$rim": "main_color mixed with 45% white"
 },
 "reference_width": 1440,
 "font": {
  "file": "public/fonts/lemonmilk/LEMONMILK-Bold.otf",
  "family": "LemonMilkBold",
  "weight": 700,
  "italic": true,
  "size": 86,
  "tracking_em": 0.082,
  "word_gap_em": -0.0124,
  "line_height": 1.1852,
  "skew_deg": -0.1,
  "uppercase": true,
  "stretch_x": 1.0016,
  "edge_blur_px": 0.735,
  "alpha_gamma": 0.923
 },
 "layout": {
  "align": "center",
  "auto_split_lines": 1,
  "asterisk_wrap": true,
  "default_y_ratio": 0.42
 },
 "color_mode": "uniform",
 "palette": {
  "fill": {
   "type": "linear_gradient",
   "angle_deg": 180,
   "stops": [
    [
     0,
     "$light"
    ],
    [
     0.45,
     "$main"
    ],
    [
     1,
     "$main"
    ]
   ]
  },
  "glow_color": "$main",
  "glow_scale": 0.8
 },
 "bevel": {
  "enabled": true,
  "radius": 3.5,
  "angle_deg": 128.0,
  "bevel_profile": "round",
  "highlight_color": "#ffffff",
  "highlight_strength": 0.25,
  "highlight_blend": "normal",
  "shadow_color": "$dark",
  "shadow_strength": 0.2,
  "shadow_blend": "normal",
  "specular_power": 1.6,
  "inner_rim_width": 1.5,
  "inner_rim_color": "$rim",
  "inner_rim_strength": 0.69,
  "inner_rim_power": 1.5
 },
 "stroke": {
  "enabled": false,
  "width": 0.0,
  "color": "#ffffff",
  "position": "outside",
  "softness": 0.7
 },
 "shadow": [
  {
   "dx": 8,
   "dy": 9,
   "blur": 3,
   "spread": 0,
   "color": "#000000",
   "opacity": 0.9,
   "layer": "back"
  },
  {
   "dx": 12,
   "dy": 13,
   "blur": 14,
   "spread": 0,
   "color": "#000000",
   "opacity": 0.5,
   "layer": "back"
  }
 ],
 "glow": [
  {
   "radius": 8,
   "opacity": 0.55,
   "color": "inherit",
   "blend": "normal"
  },
  {
   "radius": 22,
   "opacity": 0.35,
   "color": "inherit",
   "blend": "normal"
  }
 ],
 "texture": {},
 "animation": {
  "entry": "pop_scale",
  "fade_in_s": 0.05,
  "exit_fade_s": 0.12,
  "scale_start": 0.92,
  "scale_end": 1.0,
  "float_amp_px": 0,
  "float_rot_deg": 0
 },
 "finish": {
  "edge_soften_px": 0.35,
  "chroma_bleed": 1.35
 },
 "pointer": {
  "size": 70,
  "color": "inherit",
  "dy": 6
 }
}
```

## deagzzz_v_timer_glow
![deagzzz_v_timer_glow](deagzzz_variants/cmp_deagzzz_v_timer_glow.jpg)
- **Based on:** `deagzzz_money_lime`
- **Used for:** Race / stopwatch timer 00:09:53.
- **What changed:** Solid $main fill, no bevel, no turbulence, bigger 3-layer glow (14/42/70 px) in its own colour. Colons/dots keep the text colour. Yellow while running, red for a bad attempt, green at the record.

```json
{
 "name": "deagzzz_v_timer_glow",
 "display_name": "deagzzz_v_timer_glow",
 "usage": "running stopwatch 00:00:00 -> final time, counters like 1.4 MPH",
 "description": "Race timer / counter: solid colour digits (yellow while running, red for the second run, green when the record is beaten) with a very big soft halo in the same colour and a tight black drop shadow.",
 "main_color": "#fff21a",
 "color_tokens": {
  "main_color": "any light colour, e.g. #28ebe1 aqua, #3cf03c green, #46b4ff sky, #b9f528 lime, #ff6ec8 pink",
  "$light": "main_color mixed with 25% white",
  "$main": "main_color",
  "$dark": "main_color mixed with 50% black",
  "$rim": "main_color mixed with 45% white"
 },
 "reference_width": 1440,
 "font": {
  "file": "public/fonts/lemonmilk/LEMONMILK-Bold.otf",
  "family": "LemonMilkBold",
  "weight": 700,
  "italic": false,
  "size": 84,
  "tracking_em": 0.04,
  "word_gap_em": -0.0124,
  "line_height": 1.1852,
  "skew_deg": 0.0,
  "uppercase": true,
  "stretch_x": 1.0016,
  "edge_blur_px": 0.735,
  "alpha_gamma": 0.923
 },
 "layout": {
  "align": "center",
  "auto_split_lines": 1,
  "asterisk_wrap": true,
  "default_y_ratio": 0.42
 },
 "color_mode": "uniform",
 "palette": {
  "fill": {
   "type": "solid",
   "color": "$main"
  },
  "glow_color": "$main",
  "glow_scale": 1.0
 },
 "bevel": {
  "enabled": false,
  "radius": 3.5,
  "angle_deg": 128.0,
  "bevel_profile": "round",
  "highlight_color": "#ffffff",
  "highlight_strength": 0.25,
  "highlight_blend": "normal",
  "shadow_color": "$dark",
  "shadow_strength": 0.2,
  "shadow_blend": "normal",
  "specular_power": 1.6,
  "inner_rim_width": 1.5,
  "inner_rim_color": "$rim",
  "inner_rim_strength": 0.69,
  "inner_rim_power": 1.5
 },
 "stroke": {
  "enabled": false,
  "width": 0.0,
  "color": "#ffffff",
  "position": "outside",
  "softness": 0.7
 },
 "shadow": [
  {
   "dx": 3,
   "dy": 4,
   "blur": 2,
   "spread": 0,
   "color": "#000000",
   "opacity": 0.85,
   "layer": "back"
  }
 ],
 "glow": [
  {
   "radius": 14,
   "opacity": 0.9,
   "color": "inherit",
   "blend": "normal"
  },
  {
   "radius": 42,
   "opacity": 0.85,
   "color": "inherit",
   "blend": "normal"
  },
  {
   "radius": 70,
   "opacity": 0.45,
   "color": "inherit",
   "blend": "normal"
  }
 ],
 "texture": {},
 "animation": {
  "entry": "fade",
  "fade_in_s": 0.04,
  "exit_fade_s": 0.1,
  "scale_start": 1,
  "scale_end": 1,
  "float_amp_px": 0,
  "float_rot_deg": 0
 },
 "finish": {
  "edge_soften_px": 0.35,
  "chroma_bleed": 1.35
 }
}
```

## deagzzz_v_timer_pointer
![deagzzz_v_timer_pointer](deagzzz_variants/cmp_deagzzz_v_timer_pointer.jpg)
- **Based on:** `timer_glow`
- **Used for:** Timer or speed (1.2 MPH) pointing at a runner.
- **What changed:** timer_glow + a big red triangle pointer (#ff2a2a, size 76) under the number.

```json
{
 "name": "deagzzz_v_timer_pointer",
 "display_name": "deagzzz_v_timer_pointer",
 "usage": "tracking a runner / a speed number over a person",
 "description": "Same as timer_glow plus a red down triangle under it, so the timer follows one runner.",
 "main_color": "#fff21a",
 "color_tokens": {
  "main_color": "any light colour, e.g. #28ebe1 aqua, #3cf03c green, #46b4ff sky, #b9f528 lime, #ff6ec8 pink",
  "$light": "main_color mixed with 25% white",
  "$main": "main_color",
  "$dark": "main_color mixed with 50% black",
  "$rim": "main_color mixed with 45% white"
 },
 "reference_width": 1440,
 "font": {
  "file": "public/fonts/lemonmilk/LEMONMILK-Bold.otf",
  "family": "LemonMilkBold",
  "weight": 700,
  "italic": false,
  "size": 80,
  "tracking_em": 0.04,
  "word_gap_em": -0.0124,
  "line_height": 1.1852,
  "skew_deg": 0.0,
  "uppercase": true,
  "stretch_x": 1.0016,
  "edge_blur_px": 0.735,
  "alpha_gamma": 0.923
 },
 "layout": {
  "align": "center",
  "auto_split_lines": 1,
  "asterisk_wrap": true,
  "default_y_ratio": 0.42
 },
 "color_mode": "uniform",
 "palette": {
  "fill": {
   "type": "solid",
   "color": "$main"
  },
  "glow_color": "$main",
  "glow_scale": 1.0
 },
 "bevel": {
  "enabled": false,
  "radius": 3.5,
  "angle_deg": 128.0,
  "bevel_profile": "round",
  "highlight_color": "#ffffff",
  "highlight_strength": 0.25,
  "highlight_blend": "normal",
  "shadow_color": "$dark",
  "shadow_strength": 0.2,
  "shadow_blend": "normal",
  "specular_power": 1.6,
  "inner_rim_width": 1.5,
  "inner_rim_color": "$rim",
  "inner_rim_strength": 0.69,
  "inner_rim_power": 1.5
 },
 "stroke": {
  "enabled": false,
  "width": 0.0,
  "color": "#ffffff",
  "position": "outside",
  "softness": 0.7
 },
 "shadow": [
  {
   "dx": 3,
   "dy": 4,
   "blur": 2,
   "spread": 0,
   "color": "#000000",
   "opacity": 0.85,
   "layer": "back"
  }
 ],
 "glow": [
  {
   "radius": 14,
   "opacity": 0.9,
   "color": "inherit",
   "blend": "normal"
  },
  {
   "radius": 42,
   "opacity": 0.85,
   "color": "inherit",
   "blend": "normal"
  },
  {
   "radius": 70,
   "opacity": 0.45,
   "color": "inherit",
   "blend": "normal"
  }
 ],
 "texture": {},
 "animation": {
  "entry": "fade",
  "fade_in_s": 0.04,
  "exit_fade_s": 0.1,
  "scale_start": 1,
  "scale_end": 1,
  "float_amp_px": 0,
  "float_rot_deg": 0
 },
 "finish": {
  "edge_soften_px": 0.35,
  "chroma_bleed": 1.35
 },
 "pointer": {
  "size": 76,
  "color": "#ff2a2a",
  "dy": 6
 }
}
```

## deagzzz_v_big_3d_number
![deagzzz_v_big_3d_number](deagzzz_variants/cmp_deagzzz_v_big_3d_number.jpg)
- **Based on:** `deagzzz_white_yellow_accent`
- **Used for:** Final result number 10.352 / 10.50.
- **What changed:** Anton condensed font, size 250, black outside stroke 5, 14 stacked hard black shadows = 3D extrusion. White or green fill.

```json
{
 "name": "deagzzz_v_big_3d_number",
 "display_name": "deagzzz_v_big_3d_number",
 "usage": "the big result number (10.50 / 10.352)",
 "description": "Huge 3D block number: white face, thick black outline and a solid black extrusion down-right (stacked hard shadows), plus a soft drop shadow. Green variant = main_color green with a green glow.",
 "main_color": "#ffffff",
 "color_tokens": {
  "main_color": "any light colour, e.g. #28ebe1 aqua, #3cf03c green, #46b4ff sky, #b9f528 lime, #ff6ec8 pink",
  "$light": "main_color mixed with 25% white",
  "$main": "main_color",
  "$dark": "main_color mixed with 50% black",
  "$rim": "main_color mixed with 45% white"
 },
 "reference_width": 1440,
 "font": {
  "file": "public/fonts/anton-400-normal.woff2",
  "family": "Anton",
  "weight": 400,
  "italic": false,
  "size": 250,
  "tracking_em": 0.01,
  "word_gap_em": -0.0124,
  "line_height": 1.1852,
  "skew_deg": 0.0,
  "uppercase": true,
  "stretch_x": 1.0,
  "edge_blur_px": 0.735,
  "alpha_gamma": 0.923
 },
 "layout": {
  "align": "center",
  "auto_split_lines": 1,
  "asterisk_wrap": true,
  "default_y_ratio": 0.42
 },
 "color_mode": "uniform",
 "palette": {
  "fill": {
   "type": "linear_gradient",
   "angle_deg": 180,
   "stops": [
    [
     0,
     "$main"
    ],
    [
     0.6,
     "$main"
    ],
    [
     1,
     "$rim"
    ]
   ]
  },
  "glow_color": "$dark",
  "glow_scale": 0.0
 },
 "bevel": {
  "enabled": true,
  "radius": 3,
  "angle_deg": 120,
  "bevel_profile": "round",
  "highlight_color": "#ffffff",
  "highlight_strength": 0.4,
  "shadow_color": "#8a8a8a",
  "shadow_strength": 0.35,
  "specular_power": 1.6,
  "inner_rim_width": 0,
  "inner_rim_color": "#ffffff",
  "inner_rim_strength": 0
 },
 "stroke": {
  "enabled": true,
  "width": 5,
  "color": "#000000",
  "position": "outside",
  "softness": 0.1
 },
 "shadow": [
  {
   "dx": 1.25,
   "dy": 1.25,
   "blur": 0,
   "spread": 2.5,
   "color": "#151515",
   "opacity": 1,
   "layer": "back"
  },
  {
   "dx": 2.5,
   "dy": 2.5,
   "blur": 0,
   "spread": 2.5,
   "color": "#151515",
   "opacity": 1,
   "layer": "back"
  },
  {
   "dx": 3.75,
   "dy": 3.75,
   "blur": 0,
   "spread": 2.5,
   "color": "#151515",
   "opacity": 1,
   "layer": "back"
  },
  {
   "dx": 5.0,
   "dy": 5.0,
   "blur": 0,
   "spread": 2.5,
   "color": "#151515",
   "opacity": 1,
   "layer": "back"
  },
  {
   "dx": 6.25,
   "dy": 6.25,
   "blur": 0,
   "spread": 2.5,
   "color": "#151515",
   "opacity": 1,
   "layer": "back"
  },
  {
   "dx": 7.5,
   "dy": 7.5,
   "blur": 0,
   "spread": 2.5,
   "color": "#151515",
   "opacity": 1,
   "layer": "back"
  },
  {
   "dx": 8.75,
   "dy": 8.75,
   "blur": 0,
   "spread": 2.5,
   "color": "#151515",
   "opacity": 1,
   "layer": "back"
  },
  {
   "dx": 10.0,
   "dy": 10.0,
   "blur": 0,
   "spread": 2.5,
   "color": "#151515",
   "opacity": 1,
   "layer": "back"
  },
  {
   "dx": 11.25,
   "dy": 11.25,
   "blur": 0,
   "spread": 2.5,
   "color": "#151515",
   "opacity": 1,
   "layer": "back"
  },
  {
   "dx": 12.5,
   "dy": 12.5,
   "blur": 0,
   "spread": 2.5,
   "color": "#151515",
   "opacity": 1,
   "layer": "back"
  },
  {
   "dx": 13.75,
   "dy": 13.75,
   "blur": 0,
   "spread": 2.5,
   "color": "#151515",
   "opacity": 1,
   "layer": "back"
  },
  {
   "dx": 15.0,
   "dy": 15.0,
   "blur": 0,
   "spread": 2.5,
   "color": "#151515",
   "opacity": 1,
   "layer": "back"
  },
  {
   "dx": 16.25,
   "dy": 16.25,
   "blur": 0,
   "spread": 2.5,
   "color": "#151515",
   "opacity": 1,
   "layer": "back"
  },
  {
   "dx": 17.5,
   "dy": 17.5,
   "blur": 0,
   "spread": 2.5,
   "color": "#151515",
   "opacity": 1,
   "layer": "back"
  },
  {
   "dx": 24,
   "dy": 26,
   "blur": 18,
   "spread": 0,
   "color": "#000000",
   "opacity": 0.55,
   "layer": "back"
  }
 ],
 "glow": [],
 "texture": {},
 "animation": {
  "entry": "pop_scale",
  "fade_in_s": 0.04,
  "exit_fade_s": 0.1,
  "scale_start": 0.9,
  "scale_end": 1.03,
  "float_amp_px": 0,
  "float_rot_deg": 0
 },
 "finish": {
  "edge_soften_px": 0.35,
  "chroma_bleed": 1.35
 }
}
```

## deagzzz_v_neon_marker
![deagzzz_v_neon_marker](deagzzz_variants/cmp_deagzzz_v_neon_marker.jpg)
- **Based on:** `deagzzz_red_glow`
- **Used for:** Handwritten hype line on a dark frame (YOU GOT IT).
- **What changed:** Permanent Marker font, warm gradient #ffd27a -> #ff8a3a -> #ff3a12, red neon glows, no drop shadow, no bevel.

```json
{
 "name": "deagzzz_v_neon_marker",
 "display_name": "deagzzz_v_neon_marker",
 "usage": "emotional line on a dark frame (YOU GOT IT)",
 "description": "Neon sign text in a hand-drawn marker font: hot orange-yellow core fading to red, strong red neon glow, no shadow. Used on a dark / black frame.",
 "main_color": "#ff3a12",
 "color_tokens": {
  "main_color": "any light colour, e.g. #28ebe1 aqua, #3cf03c green, #46b4ff sky, #b9f528 lime, #ff6ec8 pink",
  "$light": "main_color mixed with 25% white",
  "$main": "main_color",
  "$dark": "main_color mixed with 50% black",
  "$rim": "main_color mixed with 45% white"
 },
 "reference_width": 1440,
 "font": {
  "file": "public/fonts/permanent-marker-400-normal.woff2",
  "family": "PermanentMarker",
  "weight": 400,
  "italic": false,
  "size": 84,
  "tracking_em": 0.03,
  "word_gap_em": -0.0124,
  "line_height": 1.1852,
  "skew_deg": 0.0,
  "uppercase": true,
  "stretch_x": 1.0016,
  "edge_blur_px": 0.735,
  "alpha_gamma": 0.923
 },
 "layout": {
  "align": "center",
  "auto_split_lines": 1,
  "asterisk_wrap": true,
  "default_y_ratio": 0.42
 },
 "color_mode": "uniform",
 "palette": {
  "fill": {
   "type": "linear_gradient",
   "angle_deg": 180,
   "stops": [
    [
     0,
     "#ffd27a"
    ],
    [
     0.5,
     "#ff8a3a"
    ],
    [
     1,
     "$main"
    ]
   ]
  },
  "glow_color": "$main",
  "glow_scale": 1.0
 },
 "bevel": {
  "enabled": false,
  "radius": 3.5,
  "angle_deg": 128.0,
  "bevel_profile": "round",
  "highlight_color": "#ffffff",
  "highlight_strength": 0.25,
  "highlight_blend": "normal",
  "shadow_color": "$dark",
  "shadow_strength": 0.2,
  "shadow_blend": "normal",
  "specular_power": 1.6,
  "inner_rim_width": 1.5,
  "inner_rim_color": "$rim",
  "inner_rim_strength": 0.69,
  "inner_rim_power": 1.5
 },
 "stroke": {
  "enabled": false,
  "width": 0.0,
  "color": "#ffffff",
  "position": "outside",
  "softness": 0.7
 },
 "shadow": [],
 "glow": [
  {
   "radius": 6,
   "opacity": 0.75,
   "color": "inherit",
   "blend": "normal"
  },
  {
   "radius": 20,
   "opacity": 0.68,
   "color": "inherit",
   "blend": "add"
  },
  {
   "radius": 44,
   "opacity": 0.41,
   "color": "#b30000",
   "blend": "normal"
  }
 ],
 "texture": {},
 "animation": {
  "entry": "word_fade",
  "word_stagger_s": 0.12,
  "word_fade_s": 0.1,
  "exit_fade_s": 0.2,
  "scale_start": 1,
  "scale_end": 1.02,
  "float_amp_px": 0,
  "float_rot_deg": 0
 },
 "finish": {
  "edge_soften_px": 0.35,
  "chroma_bleed": 1.35
 }
}
```

## deagzzz_v_outline_white
![deagzzz_v_outline_white](deagzzz_variants/cmp_deagzzz_v_outline_white.jpg)
- **Based on:** `deagzzz_white_yellow_accent`
- **Used for:** Quiet / sad line (EVERYTHING WENT ...).
- **What changed:** Hollow: no fill, only a white 3.2 px outline with a small white glow and a soft dark shadow.

```json
{
 "name": "deagzzz_v_outline_white",
 "display_name": "deagzzz_v_outline_white",
 "usage": "quiet emotional lines (EVERYTHING WENT ...)",
 "description": "Hollow caption: only a white outline (no fill) with a soft white glow and a dark shadow. Calm / sad moments.",
 "main_color": "#ffffff",
 "color_tokens": {
  "main_color": "any light colour, e.g. #28ebe1 aqua, #3cf03c green, #46b4ff sky, #b9f528 lime, #ff6ec8 pink",
  "$light": "main_color mixed with 25% white",
  "$main": "main_color",
  "$dark": "main_color mixed with 50% black",
  "$rim": "main_color mixed with 45% white"
 },
 "reference_width": 1440,
 "font": {
  "file": "public/fonts/lemonmilk/LEMONMILK-Bold.otf",
  "family": "LemonMilkBold",
  "weight": 700,
  "italic": false,
  "size": 79.878,
  "tracking_em": 0.082,
  "word_gap_em": -0.0124,
  "line_height": 1.1852,
  "skew_deg": 0.0,
  "uppercase": true,
  "stretch_x": 1.0016,
  "edge_blur_px": 0.735,
  "alpha_gamma": 0.923
 },
 "layout": {
  "align": "center",
  "auto_split_lines": 1,
  "asterisk_wrap": true,
  "default_y_ratio": 0.42
 },
 "color_mode": "uniform",
 "palette": {
  "fill": {
   "type": "solid",
   "color": "#00000000"
  },
  "glow_color": "#ffffff",
  "glow_scale": 1.0
 },
 "bevel": {
  "enabled": false,
  "radius": 3.5,
  "angle_deg": 128.0,
  "bevel_profile": "round",
  "highlight_color": "#ffffff",
  "highlight_strength": 0.25,
  "highlight_blend": "normal",
  "shadow_color": "$dark",
  "shadow_strength": 0.2,
  "shadow_blend": "normal",
  "specular_power": 1.6,
  "inner_rim_width": 1.5,
  "inner_rim_color": "$rim",
  "inner_rim_strength": 0.69,
  "inner_rim_power": 1.5
 },
 "stroke": {
  "enabled": true,
  "width": 3.2,
  "color": "#ffffff",
  "position": "center",
  "softness": 0.3
 },
 "shadow": [
  {
   "dx": 6,
   "dy": 7,
   "blur": 8,
   "spread": 0,
   "color": "#000000",
   "opacity": 0.6,
   "layer": "back"
  }
 ],
 "glow": [
  {
   "radius": 8,
   "opacity": 0.6,
   "color": "inherit",
   "blend": "normal"
  },
  {
   "radius": 18,
   "opacity": 0.3,
   "color": "inherit",
   "blend": "normal"
  }
 ],
 "texture": {},
 "animation": {
  "entry": "word_fade",
  "word_stagger_s": 0.14,
  "word_fade_s": 0.12,
  "exit_fade_s": 0.14,
  "scale_start": 0.99,
  "scale_end": 1.02,
  "float_amp_px": 1.0,
  "float_rot_deg": 0.1
 },
 "finish": {
  "edge_soften_px": 0.35,
  "chroma_bleed": 1.35
 }
}
```

## deagzzz_v_white_tagged
![deagzzz_v_white_tagged](deagzzz_variants/cmp_deagzzz_v_white_tagged.jpg)
- **Based on:** `deagzzz_white_yellow_accent`
- **Used for:** Normal subtitles with 1-2 coloured words.
- **What changed:** White base; any word wrapped in [G]..[/], [R], [M], [C], [Y], [P], [K], [O], [B] gets that colour. A line that starts with ~ is drawn italic (deagzzz often makes line 2 italic).

```json
{
 "name": "deagzzz_v_white_tagged",
 "display_name": "deagzzz_v_white_tagged",
 "usage": "normal speech captions (most used) | start a line with ~ to draw it italic",
 "description": "House caption with ANY accent colours: white words, and each key word coloured by a tag: [G] green, [R] red, [M] magenta, [C] cyan, [Y] yellow, [P] purple, [K] pink, [O] orange, [B] blue. Each accent glows in its own colour. Several accent colours can be in one caption.",
 "reference_width": 1440,
 "font": {
  "file": "public/fonts/lemonmilk/LEMONMILK-Bold.otf",
  "family": "LemonMilkBold",
  "weight": 700,
  "italic": false,
  "size": 79.838,
  "tracking_em": 0.1141,
  "word_gap_em": -0.0221,
  "line_height": 1.18,
  "skew_deg": 0.0,
  "uppercase": true,
  "stretch_x": 0.9943,
  "edge_blur_px": 0.369
 },
 "layout": {
  "align": "center",
  "auto_split_lines": 1,
  "asterisk_wrap": false,
  "default_y_ratio": 0.5
 },
 "color_mode": "tagged",
 "palette": {
  "fill": {
   "type": "solid",
   "color": "#ffffff"
  },
  "glow_color": "#ffffff",
  "glow_scale": 0.36
 },
 "slots": {
  "default": {
   "fill": {
    "type": "linear_gradient",
    "angle_deg": 180,
    "stops": [
     [
      0.0,
      "#fffefd"
     ],
     [
      0.25,
      "#ffffff"
     ],
     [
      0.5,
      "#ffffff"
     ],
     [
      0.75,
      "#ffffff"
     ],
     [
      1.0,
      "#ffffff"
     ]
    ]
   },
   "glow_color": "#ffffff",
   "glow_scale": 0.593
  }
 },
 "bevel": {
  "enabled": true,
  "radius": 1.2,
  "angle_deg": 56.6,
  "bevel_profile": "round",
  "highlight_color": "#dcd8d4",
  "highlight_strength": 0.178,
  "highlight_blend": "normal",
  "shadow_color": "#3f3b66",
  "shadow_strength": 0.257,
  "shadow_blend": "normal",
  "specular_power": 1.6,
  "inner_rim_width": 2.2,
  "inner_rim_color": "#dcd8d4",
  "inner_rim_strength": 0.115
 },
 "stroke": {
  "enabled": false,
  "width": 0.0,
  "color": "#ffffff",
  "position": "outside",
  "softness": 0.7
 },
 "shadow": [
  {
   "dx": 0.92,
   "dy": 7.88,
   "blur": 19.49,
   "spread": 2.75,
   "color": "#090b00",
   "opacity": 1.465,
   "layer": "back"
  },
  {
   "dx": 13.28,
   "dy": 13.28,
   "blur": 2.16,
   "spread": 1.89,
   "color": "#2a2622",
   "opacity": 0.785,
   "layer": "back"
  },
  {
   "dx": 10.64,
   "dy": 6.24,
   "blur": 8.85,
   "color": "#000000",
   "opacity": 0.574,
   "layer": "under_fill",
   "attenuate_glow": 0.011
  }
 ],
 "glow": [
  {
   "radius": 1.06,
   "opacity": 1.424,
   "color": "inherit",
   "blend": "normal"
  },
  {
   "radius": 14.28,
   "opacity": 1.169,
   "color": "inherit",
   "blend": "normal"
  },
  {
   "radius": 20.84,
   "opacity": 0.264,
   "color": "inherit",
   "blend": "add"
  }
 ],
 "texture": {
  "shine_sweep": {
   "enabled": false
  },
  "flicker": {
   "enabled": false
  }
 },
 "animation": {
  "entry": "word_fade",
  "word_stagger_s": 0.13,
  "word_fade_s": 0.11,
  "exit_fade_s": 0.12,
  "scale_start": 0.99,
  "scale_end": 1.02,
  "float_amp_px": 1.5,
  "float_rot_deg": 0.12
 },
 "finish": {
  "edge_soften_px": 0.14,
  "chroma_bleed": 1.15
 }
}
```

## deagzzz_v_salmon_stroke
![deagzzz_v_salmon_stroke](deagzzz_variants/cmp_deagzzz_v_salmon_stroke.jpg)
- **Based on:** `deagzzz_red_stroke_lime`
- **Used for:** Speech subtitles, calm talk.
- **What changed:** Only line 0 of red_stroke_lime: white fill, salmon/red outline, single line (no lime 2nd line).

```json
{
 "name": "deagzzz_v_salmon_stroke",
 "display_name": "deagzzz_v_salmon_stroke",
 "usage": "captions of the other person / calm lines; pairs with a white or red second line",
 "description": "Coral / salmon caption with a crisp white stroke on the letters (the top line of red_stroke_lime used on its own), soft white + coral glow.",
 "reference_width": 1440,
 "font": {
  "file": "public/fonts/lemonmilk/LEMONMILK-Bold.otf",
  "family": "LemonMilkBold",
  "weight": 700,
  "italic": false,
  "size": 84,
  "tracking_em": 0.1085,
  "word_gap_em": -0.0133,
  "line_height": 1.1817,
  "skew_deg": 0.0,
  "uppercase": true,
  "stretch_x": 0.9963,
  "edge_blur_px": 0.643,
  "alpha_gamma": 0.892
 },
 "layout": {
  "align": "center",
  "auto_split_lines": 1,
  "asterisk_wrap": false,
  "default_y_ratio": 0.5
 },
 "color_mode": "uniform",
 "palette": {
  "fill": {
   "type": "linear_gradient",
   "angle_deg": 180,
   "stops": [
    [
     0.0,
     "#f64a51"
    ],
    [
     0.25,
     "#fd4b51"
    ],
    [
     0.5,
     "#fd4b51"
    ],
    [
     0.75,
     "#fd4b50"
    ],
    [
     1.0,
     "#cd4c53"
    ]
   ]
  },
  "glow_color": "#ff6868",
  "glow_scale": 0.674
 },
 "bevel": {
  "enabled": false
 },
 "stroke": {
  "enabled": true,
  "width": 6.31,
  "color": "#ffffff",
  "position": "center",
  "softness": 1.8
 },
 "shadow": [
  {
   "dx": 9.42,
   "dy": 4.15,
   "blur": 20.88,
   "spread": 1.77,
   "color": "#001805",
   "opacity": 0.924,
   "layer": "back"
  },
  {
   "dx": 12.75,
   "dy": 12.53,
   "blur": 3.17,
   "spread": 3.06,
   "color": "#232c20",
   "opacity": 0.722,
   "layer": "back"
  },
  {
   "dx": 5.0,
   "dy": 13.28,
   "blur": 11.68,
   "color": "#000000",
   "opacity": 0.368,
   "layer": "under_fill",
   "attenuate_glow": 0.0
  }
 ],
 "glow": [
  {
   "radius": 6,
   "opacity": 0.4,
   "color": "#ffffff",
   "blend": "normal"
  },
  {
   "radius": 18,
   "opacity": 0.45,
   "color": "inherit",
   "blend": "normal"
  }
 ],
 "texture": {
  "shine_sweep": {
   "enabled": false
  },
  "flicker": {
   "enabled": false
  }
 },
 "animation": {
  "entry": "word_fade",
  "word_stagger_s": 0.12,
  "word_fade_s": 0.1,
  "exit_fade_s": 0.12,
  "scale_start": 0.99,
  "scale_end": 1.02,
  "float_amp_px": 1.2,
  "float_rot_deg": 0.1
 },
 "finish": {
  "edge_soften_px": 0.45,
  "chroma_bleed": 1.4
 }
}
```

## deagzzz_v_quote_word
![deagzzz_v_quote_word](deagzzz_variants/cmp_deagzzz_v_quote_word.jpg)
- **Based on:** `deagzzz_name_light_glow`
- **Used for:** A single quoted word or phrase someone says ("GUAVA").
- **What changed:** Saturated main colour (green/yellow/red), tighter glow 10/24, no turbulence, white curly quotes.

```json
{
 "name": "deagzzz_v_quote_word",
 "display_name": "deagzzz_v_quote_word",
 "usage": "a word someone says that is the joke, or a quote",
 "description": "A quoted word or line (\"GUAVA\", \"LIMON\", \"MY TUMMY HURT\"): the words in one saturated colour (green / yellow / red / white) with a strong same-colour glow; the curly quotes stay white with a white glow. Like name_light_glow but saturated and without the moving white.",
 "main_color": "#22ff22",
 "color_tokens": {
  "main_color": "any light colour, e.g. #28ebe1 aqua, #3cf03c green, #46b4ff sky, #b9f528 lime, #ff6ec8 pink",
  "$light": "main_color mixed with 25% white",
  "$main": "main_color",
  "$dark": "main_color mixed with 50% black",
  "$rim": "main_color mixed with 45% white"
 },
 "reference_width": 1440,
 "font": {
  "file": "public/fonts/lemonmilk/LEMONMILK-Bold.otf",
  "family": "LemonMilkBold",
  "weight": 700,
  "italic": false,
  "size": 79.878,
  "tracking_em": 0.082,
  "word_gap_em": -0.0124,
  "line_height": 1.1852,
  "skew_deg": 0.0,
  "uppercase": true,
  "stretch_x": 1.0016,
  "edge_blur_px": 0.735,
  "alpha_gamma": 0.923
 },
 "layout": {
  "align": "center",
  "auto_split_lines": 1,
  "asterisk_wrap": true,
  "default_y_ratio": 0.42
 },
 "color_mode": "quote_white",
 "palette": {
  "fill": {
   "type": "linear_gradient",
   "angle_deg": 180,
   "stops": [
    [
     0,
     "$light"
    ],
    [
     0.4,
     "$main"
    ],
    [
     1,
     "$main"
    ]
   ]
  },
  "glow_color": "$main",
  "glow_scale": 1.0
 },
 "bevel": {
  "enabled": true,
  "radius": 3.5,
  "angle_deg": 128.0,
  "bevel_profile": "round",
  "highlight_color": "#ffffff",
  "highlight_strength": 0.25,
  "highlight_blend": "normal",
  "shadow_color": "$dark",
  "shadow_strength": 0.2,
  "shadow_blend": "normal",
  "specular_power": 1.6,
  "inner_rim_width": 1.5,
  "inner_rim_color": "$rim",
  "inner_rim_strength": 0.69,
  "inner_rim_power": 1.5
 },
 "stroke": {
  "enabled": false,
  "width": 0.0,
  "color": "#ffffff",
  "position": "outside",
  "softness": 0.7
 },
 "shadow": [
  {
   "dx": 8.0,
   "dy": 9.0,
   "blur": 3.0,
   "spread": 0.0,
   "color": "#000000",
   "opacity": 0.95,
   "layer": "back"
  },
  {
   "dx": 12.0,
   "dy": 13.0,
   "blur": 12.0,
   "spread": 0.0,
   "color": "#000000",
   "opacity": 0.45,
   "layer": "back"
  }
 ],
 "glow": [
  {
   "radius": 10,
   "opacity": 0.85,
   "color": "inherit",
   "blend": "normal"
  },
  {
   "radius": 24,
   "opacity": 0.5,
   "color": "inherit",
   "blend": "normal"
  }
 ],
 "texture": {},
 "animation": {
  "entry": "typewriter",
  "char_stagger_s": 0.055,
  "char_fade_s": 0.065,
  "exit_fade_s": 0.06,
  "scale_start": 1.0,
  "scale_end": 1.0,
  "float_amp_px": 1.0,
  "float_rot_deg": 0.08
 },
 "finish": {
  "edge_soften_px": 0.35,
  "chroma_bleed": 1.35
 },
 "slots": {
  "quote": {
   "fill": {
    "type": "solid",
    "color": "#ffffff"
   },
   "glow_color": "#ffffff",
   "glow_scale": 1.0,
   "turbulence": {
    "enabled": false
   },
   "bevel": {
    "highlight_color": "#ffffff",
    "shadow_color": "#9a9a9a",
    "inner_rim_color": "#ffffff"
   }
  }
 }
}
```

## deagzzz_v_periwinkle_stroke
![deagzzz_v_periwinkle_stroke](deagzzz_variants/cmp_deagzzz_v_periwinkle_stroke.jpg)
- **Based on:** `deagzzz_cyan_italic`
- **Used for:** *ACTION* line about places / travel (*LANDED IN CAMBODIA*).
- **What changed:** Periwinkle gradient #c4caff -> #6a78ff, white stroke 4, blue glow, italic.

```json
{
 "name": "deagzzz_v_periwinkle_stroke",
 "display_name": "deagzzz_v_periwinkle_stroke",
 "usage": "travel / country actions (*LANDED IN CAMBODIA*)",
 "description": "BoldItalic periwinkle-blue text with a white stroke and blue glow; sits on top of a flag / map image.",
 "reference_width": 1440,
 "font": {
  "file": "public/fonts/lemonmilk/LEMONMILK-BoldItalic.otf",
  "family": "LemonMilkBold",
  "weight": 700,
  "italic": true,
  "size": 83.73,
  "tracking_em": 0.0954,
  "word_gap_em": -0.028,
  "line_height": 1.176,
  "skew_deg": -0.066,
  "uppercase": true,
  "stretch_x": 0.9898,
  "edge_blur_px": 0.639,
  "alpha_gamma": 1.338
 },
 "layout": {
  "align": "center",
  "auto_split_lines": 1,
  "asterisk_wrap": false,
  "default_y_ratio": 0.5
 },
 "color_mode": "uniform",
 "palette": {
  "fill": {
   "type": "linear_gradient",
   "angle_deg": 180,
   "stops": [
    [
     0,
     "#c4caff"
    ],
    [
     0.5,
     "#8c96ff"
    ],
    [
     1,
     "#6a78ff"
    ]
   ]
  },
  "glow_color": "#3a4cff",
  "glow_scale": 1.0
 },
 "bevel": {
  "enabled": true,
  "radius": 3.54,
  "angle_deg": 74.8,
  "bevel_profile": "round",
  "highlight_color": "#e0cfd0",
  "highlight_strength": 0.523,
  "highlight_blend": "normal",
  "shadow_color": "#360100",
  "shadow_strength": 0.35,
  "shadow_blend": "normal",
  "specular_power": 1.6,
  "inner_rim_width": 2.2,
  "inner_rim_color": "#e0cfd0",
  "inner_rim_strength": 0.068
 },
 "stroke": {
  "enabled": true,
  "width": 4,
  "color": "#ffffff",
  "position": "center",
  "softness": 0.6
 },
 "shadow": [
  {
   "dx": 12.2,
   "dy": 14.55,
   "blur": 12.27,
   "spread": 3.17,
   "color": "#00000f",
   "opacity": 0.991,
   "layer": "back"
  },
  {
   "dx": 6.96,
   "dy": 0.11,
   "blur": 14.38,
   "spread": 1.82,
   "color": "#000000",
   "opacity": 0.381,
   "layer": "back"
  },
  {
   "dx": 8.74,
   "dy": 8.12,
   "blur": 8.28,
   "color": "#000000",
   "opacity": 0.517,
   "layer": "under_fill",
   "attenuate_glow": 0.432
  }
 ],
 "glow": [
  {
   "radius": 4,
   "opacity": 0.5,
   "color": "#ffffff",
   "blend": "normal"
  },
  {
   "radius": 16,
   "opacity": 0.8,
   "color": "#3a4cff",
   "blend": "normal"
  }
 ],
 "texture": {
  "shine_sweep": {
   "enabled": false
  },
  "flicker": {
   "enabled": false
  },
  "turbulence": {
   "enabled": false
  }
 },
 "animation": {
  "entry": "word_fade",
  "word_stagger_s": 0.13,
  "word_fade_s": 0.11,
  "exit_fade_s": 0.14,
  "scale_start": 0.99,
  "scale_end": 1.02,
  "float_amp_px": 1.5,
  "float_rot_deg": 0.12
 },
 "finish": {
  "edge_soften_px": 0.1,
  "chroma_bleed": 1.68
 }
}
```

## deagzzz_v_magenta_neon_italic
![deagzzz_v_magenta_neon_italic](deagzzz_variants/cmp_deagzzz_v_magenta_neon_italic.jpg)
- **Based on:** `deagzzz_pink_italic`
- **Used for:** Call-out line (TERRY CALLED ME OUT).
- **What changed:** Brighter magenta, extra additive magenta glow (neon look), italic.

```json
{
 "name": "deagzzz_v_magenta_neon_italic",
 "display_name": "deagzzz_v_magenta_neon_italic",
 "usage": "callouts on dark night footage",
 "description": "pink_italic made brighter: hot pink-white top, neon magenta glow (additive) instead of the dark one.",
 "reference_width": 1440,
 "font": {
  "file": "public/fonts/lemonmilk/LEMONMILK-BoldItalic.otf",
  "family": "LemonMilkBold",
  "weight": 700,
  "italic": true,
  "size": 79.913,
  "tracking_em": 0.0936,
  "word_gap_em": 0.0315,
  "line_height": 1.18,
  "skew_deg": -0.312,
  "uppercase": true,
  "stretch_x": 1.0022,
  "edge_blur_px": 0.705,
  "alpha_gamma": 0.993
 },
 "layout": {
  "align": "center",
  "auto_split_lines": 1,
  "asterisk_wrap": false,
  "default_y_ratio": 0.5
 },
 "color_mode": "uniform",
 "palette": {
  "fill": {
   "type": "linear_gradient",
   "angle_deg": 180,
   "stops": [
    [
     0,
     "#ffa6f6"
    ],
    [
     0.35,
     "#ff3cee"
    ],
    [
     1,
     "#ff10e0"
    ]
   ]
  },
  "glow_color": "#ff00e6",
  "glow_scale": 1.0
 },
 "bevel": {
  "enabled": true,
  "radius": 4.61,
  "angle_deg": 140.9,
  "bevel_profile": "round",
  "highlight_color": "#f5aafe",
  "highlight_strength": 0.881,
  "highlight_blend": "normal",
  "shadow_color": "#62173e",
  "shadow_strength": 0.58,
  "shadow_blend": "normal",
  "specular_power": 1.6,
  "inner_rim_width": 2.2,
  "inner_rim_color": "#f5aafe",
  "inner_rim_strength": 0.0
 },
 "stroke": {
  "enabled": false,
  "width": 0.0,
  "color": "#ffffff",
  "position": "outside",
  "softness": 0.7
 },
 "shadow": [
  {
   "dx": 8.55,
   "dy": 7.97,
   "blur": 20.29,
   "spread": 0.93,
   "color": "#040000",
   "opacity": 1.492,
   "layer": "back"
  },
  {
   "dx": 12.49,
   "dy": 14.07,
   "blur": 3.33,
   "spread": 0.86,
   "color": "#310421",
   "opacity": 1.069,
   "layer": "back"
  },
  {
   "dx": 7.26,
   "dy": 5.86,
   "blur": 10.35,
   "color": "#000000",
   "opacity": 0.901,
   "layer": "under_fill",
   "attenuate_glow": 0.461
  }
 ],
 "glow": [
  {
   "radius": 6,
   "opacity": 0.7,
   "color": "#ff4af0",
   "blend": "normal"
  },
  {
   "radius": 20,
   "opacity": 0.75,
   "color": "#ff00e6",
   "blend": "add"
  },
  {
   "radius": 36,
   "opacity": 0.35,
   "color": "#a00090",
   "blend": "normal"
  }
 ],
 "texture": {
  "shine_sweep": {
   "enabled": false
  },
  "flicker": {
   "enabled": false
  }
 },
 "animation": {
  "entry": "word_fade",
  "word_stagger_s": 0.13,
  "word_fade_s": 0.11,
  "exit_fade_s": 0.14,
  "scale_start": 0.99,
  "scale_end": 1.02,
  "float_amp_px": 1.5,
  "float_rot_deg": 0.12
 },
 "finish": {
  "edge_soften_px": 0.11,
  "chroma_bleed": 1.34
 }
}
```

## deagzzz_v_green_neon_italic
![deagzzz_v_green_neon_italic](deagzzz_variants/cmp_deagzzz_v_green_neon_italic.jpg)
- **Based on:** `deagzzz_money_lime`
- **Used for:** *ACTION* or one-word punch (*UNO REVERSED*, YOU).
- **What changed:** Italic, pure green #22ff22, typewriter entry, green neon glow.

```json
{
 "name": "deagzzz_v_green_neon_italic",
 "display_name": "deagzzz_v_green_neon_italic",
 "usage": "good / win moments (*UNO REVERSED*, YOU GOT IT, LET'S GO)",
 "description": "BoldItalic pure neon green with a strong green glow (money_lime without the yellow top and without the moving texture), typed in.",
 "reference_width": 1440,
 "font": {
  "file": "public/fonts/lemonmilk/LEMONMILK-Bold.otf",
  "family": "LemonMilkBold",
  "weight": 700,
  "italic": true,
  "size": 79.831,
  "tracking_em": 0.0733,
  "word_gap_em": 0.0159,
  "line_height": 1.18,
  "skew_deg": -0.1,
  "uppercase": true,
  "stretch_x": 1.0012,
  "edge_blur_px": 0.616,
  "alpha_gamma": 1.029
 },
 "layout": {
  "align": "center",
  "auto_split_lines": 1,
  "asterisk_wrap": true,
  "default_y_ratio": 0.5
 },
 "color_mode": "uniform",
 "palette": {
  "fill": {
   "type": "linear_gradient",
   "angle_deg": 180,
   "stops": [
    [
     0,
     "#9cff6a"
    ],
    [
     0.4,
     "#2cff2c"
    ],
    [
     1,
     "#00e000"
    ]
   ]
  },
  "glow_color": "#00ff00",
  "glow_scale": 1.0
 },
 "bevel": {
  "enabled": true,
  "radius": 7.73,
  "angle_deg": 76.2,
  "bevel_profile": "round",
  "highlight_color": "#d8ffb0",
  "highlight_strength": 0.9,
  "highlight_blend": "normal",
  "shadow_color": "#01b1a8",
  "shadow_strength": 0.1,
  "shadow_blend": "normal",
  "specular_power": 1.6,
  "inner_rim_width": 2.2,
  "inner_rim_color": "#d8ffb0",
  "inner_rim_strength": 0.165
 },
 "stroke": {
  "enabled": false,
  "width": 0.0,
  "color": "#ffffff",
  "position": "outside",
  "softness": 0.7
 },
 "shadow": [
  {
   "dx": 15.64,
   "dy": 14.87,
   "blur": 20.55,
   "spread": 1.37,
   "color": "#002200",
   "opacity": 1.613,
   "layer": "back"
  },
  {
   "dx": 13.26,
   "dy": 13.3,
   "blur": 4.44,
   "spread": 1.89,
   "color": "#072700",
   "opacity": 1.076,
   "layer": "back"
  },
  {
   "dx": 3.36,
   "dy": 3.59,
   "blur": 7.59,
   "color": "#000000",
   "opacity": 0.63,
   "layer": "under_fill",
   "attenuate_glow": 0.57
  }
 ],
 "glow": [
  {
   "radius": 8,
   "opacity": 0.85,
   "color": "#00ff00",
   "blend": "normal"
  },
  {
   "radius": 22,
   "opacity": 0.6,
   "color": "#00c800",
   "blend": "add"
  }
 ],
 "texture": {},
 "animation": {
  "entry": "typewriter",
  "fade_in_s": 0.05,
  "exit_fade_s": 0.14,
  "scale_start": 0.92,
  "scale_end": 1.06,
  "float_amp_px": 1.2,
  "float_rot_deg": 0.1,
  "char_stagger_s": 0.055
 },
 "finish": {
  "edge_soften_px": 0.24,
  "chroma_bleed": 1.1
 }
}
```

## deagzzz_v_action_red_halo
![deagzzz_v_action_red_halo](deagzzz_variants/cmp_deagzzz_v_action_red_halo.jpg)
- **Based on:** `deagzzz_checking_orange_type`
- **Used for:** *ACTION* on a bright/white frame (*FIRST ATTEMPT*).
- **What changed:** Red fill + a huge dark-red halo behind the text (blur 46, spread 10, #c00000) so it reads on white.

```json
{
 "name": "deagzzz_v_action_red_halo",
 "display_name": "deagzzz_v_action_red_halo",
 "usage": "*ACTION* text on bright or white flash frames (*FIRST ATTEMPT*)",
 "description": "checking_orange_type with a huge soft red halo behind it, so the *ACTION* still reads on a white / overexposed frame.",
 "reference_width": 1440,
 "font": {
  "file": "public/fonts/lemonmilk/LEMONMILK-BoldItalic.otf",
  "family": "LemonMilkBold",
  "weight": 700,
  "italic": true,
  "size": 80.782,
  "tracking_em": 0.1049,
  "word_gap_em": 0.1799,
  "line_height": 1.1777,
  "skew_deg": -0.037,
  "uppercase": true,
  "stretch_x": 1.0011,
  "edge_blur_px": 0.663,
  "alpha_gamma": 0.997
 },
 "layout": {
  "align": "center",
  "auto_split_lines": 1,
  "asterisk_wrap": true,
  "default_y_ratio": 0.44
 },
 "color_mode": "uniform",
 "palette": {
  "fill": {
   "type": "linear_gradient",
   "angle_deg": 180,
   "stops": [
    [
     0.0,
     "#fa7300"
    ],
    [
     0.25,
     "#ff1500"
    ],
    [
     0.5,
     "#ff0e00"
    ],
    [
     0.75,
     "#ff0e00"
    ],
    [
     1.0,
     "#ff0d00"
    ]
   ]
  },
  "glow_color": "#ff0000",
  "glow_scale": 1.0
 },
 "bevel": {
  "enabled": true,
  "radius": 5.18,
  "angle_deg": 95.3,
  "bevel_profile": "round",
  "highlight_color": "#f5a720",
  "highlight_strength": 0.852,
  "highlight_blend": "normal",
  "shadow_color": "#752017",
  "shadow_strength": 0.389,
  "shadow_blend": "normal",
  "specular_power": 1.6,
  "inner_rim_width": 2.2,
  "inner_rim_color": "#f5a720",
  "inner_rim_strength": 0.033
 },
 "stroke": {
  "enabled": false,
  "width": 0.0,
  "color": "#000000",
  "position": "outside",
  "softness": 0.7
 },
 "shadow": [
  {
   "dx": 0,
   "dy": 0,
   "blur": 46,
   "spread": 10,
   "color": "#c00000",
   "opacity": 0.9,
   "layer": "back"
  },
  {
   "dx": -3.4,
   "dy": 1.62,
   "blur": 19.53,
   "spread": 7.24,
   "color": "#000300",
   "opacity": 1.351,
   "layer": "back"
  },
  {
   "dx": 13.07,
   "dy": 14.49,
   "blur": 8.15,
   "spread": 1.89,
   "color": "#2e0000",
   "opacity": 1.31,
   "layer": "back"
  },
  {
   "dx": 13.32,
   "dy": 10.33,
   "blur": 9.22,
   "color": "#000000",
   "opacity": 0.781,
   "layer": "under_fill",
   "attenuate_glow": 0.51
  }
 ],
 "glow": [
  {
   "radius": 2.82,
   "opacity": 0.565,
   "color": "#ff0000",
   "blend": "normal"
  },
  {
   "radius": 17.8,
   "opacity": 1.137,
   "color": "#b62600",
   "blend": "normal"
  },
  {
   "radius": 25.47,
   "opacity": 0.296,
   "color": "#ff0000",
   "blend": "add"
  }
 ],
 "texture": {
  "shine_sweep": {
   "enabled": false
  },
  "flicker": {
   "enabled": false
  },
  "turbulence": {
   "enabled": false
  }
 },
 "animation": {
  "entry": "typewriter",
  "char_stagger_s": 0.055,
  "char_fade_s": 0.065,
  "exit_fade_s": 0.06,
  "scale_start": 1.0,
  "scale_end": 1.0,
  "float_amp_px": 1.0,
  "float_rot_deg": 0.08
 },
 "finish": {
  "edge_soften_px": 0.33,
  "chroma_bleed": 0.97
 }
}
```
