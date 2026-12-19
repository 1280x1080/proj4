// "Stretch pop" word captions: 1:1 copy of the CapCut caption style in the user's reference
// (2026-12-19 screen recording, right-side preview). Measured frame by frame at 60 fps.
//
// LOOK
//   font      : Capcut Montserrat (Whop AI v2 > fonts), lowercase as spoken, proper nouns + "I" capitalised
//   size      : 170 px on a 1080 px wide canvas (= 15.7% of width)
//   fill      : random per word from 4 colours: cyan #00FFFF, yellow #FAFA1E, green #42FA14, white #FFFFFF
//   outline   : black, 10 px outside the letters (round joins)
//   glow      : soft black glow all round the outlined word, nudged 3 px right / 5 px down, ~45% dark at the outline, fades over ~45 px
//   position  : centred, word centre at 46.3% of the canvas height, ONE word on screen at a time
//
// IN ANIMATION (183 ms, no out animation: the next word replaces it on the same frame)
//   scaleX only (height never changes): 0.865 -> 0.93 -> 1.00 -> 1.088 (peak at 83 ms) -> 1.04 -> 1.00
//   horizontal motion blur on the whole word (outline included): 22 -> 16 -> 8 -> 2 -> 0 px over 117 ms
//   opacity: full from the first frame
//
// SYNC (tools/captions/align_words.py)
//   a word shows the moment the previous word's sound stops (start of the gap before it);
//   after a pause >= 0.3 s or for the first word: 40 ms before its first sound.
//   It stays until the next word shows (no blank frames between words).
import React, {useEffect, useState} from 'react';
import {AbsoluteFill, Audio, Img, continueRender, delayRender, interpolate, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {loadFont} from '@remotion/fonts';

export type CapWord = {w: string; s: number; e: number; raw?: string; color?: string};

export const STRETCH_POP = {
  font: 'CapcutMontserrat',
  fontUrl: 'fonts/capcut/CapcutMontserrat.ttf',
  sizeFrac: 170 / 1080,          // font size / canvas width
  strokeFrac: 10 / 1080,       // outline width (outside) / canvas width
  glowFrac: 22 / 1080,           // drop-shadow blur radius / canvas width (two stacked)
  glowAlpha: 0.62,
  yFrac: 0.4535,                 // text box centre / canvas height (glyph centre lands at 46.3%)
  colors: ['#00FFFF', '#FAFA1E', '#42FA14', '#FFFFFF'],
  // in animation, ms -> value
  scaleT: [0, 17, 33, 50, 67, 83, 100, 117, 133, 150, 167, 183],
  scaleV: [0.865, 0.88, 0.93, 1.0, 1.06, 1.088, 1.08, 1.06, 1.04, 1.02, 1.005, 1.0],
  blurT: [0, 33, 67, 100, 117],
  blurV: [22, 16, 8, 2, 0],      // px at 1080 wide (blurs outline + fill together, so early frames look darker)
  fadeT: [0, 50],
  fadeV: [1, 1],                 // no fade: CapCut pops the word in at full opacity
};

// seeded random colour per word index, so every render of the same captions looks the same
const rnd = (i: number, seed: number) => {
  let x = Math.imul(i + 1, 2654435761) ^ seed;
  x = Math.imul(x ^ (x >>> 15), 2246822507);
  x = Math.imul(x ^ (x >>> 13), 3266489909);
  return ((x ^ (x >>> 16)) >>> 0) / 4294967296;
};
export const pickColor = (i: number, seed = 7) => STRETCH_POP.colors[Math.floor(rnd(i, seed) * STRETCH_POP.colors.length)];

// CapCut look: sentence-start capitals dropped, "I" / I'm / proper nouns kept
export const capcutCase = (w: string, i: number, words: CapWord[]) => {
  const clean = w.replace(/[.,?!;:"]/g, '');
  if (/^I('|$)/.test(clean)) return clean;
  const prev = i > 0 ? (words[i - 1].raw ?? words[i - 1].w) : '';
  const sentenceStart = i === 0 || /[.?!]$/.test(prev);
  return sentenceStart ? clean.charAt(0).toLowerCase() + clean.slice(1) : clean;
};

const fontReady = loadFont({family: STRETCH_POP.font, url: staticFile(STRETCH_POP.fontUrl), weight: '400', style: 'normal'});

const lerpMs = (ms: number, T: number[], V: number[]) =>
  interpolate(ms, T, V, {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});

export const StretchPopWord: React.FC<{text: string; color: string; ageMs: number; W: number; H: number; id: string}> = ({text, color, ageMs, W, H, id}) => {
  const P = STRETCH_POP;
  const k = W / 1080;
  const sx = lerpMs(ageMs, P.scaleT, P.scaleV);
  const blur = lerpMs(ageMs, P.blurT, P.blurV) * k;
  const op = lerpMs(ageMs, P.fadeT, P.fadeV);
  const size = P.sizeFrac * W;
  const stroke = P.strokeFrac * W;
  const g = P.glowFrac * W;
  const base: React.CSSProperties = {
    position: 'absolute', left: 0, right: 0, top: 0, textAlign: 'center', whiteSpace: 'nowrap',
    fontFamily: P.font, fontSize: size, lineHeight: 1, letterSpacing: 0,
  };
  return (
    <div style={{position: 'absolute', left: 0, width: W, top: P.yFrac * H - size * 0.5, height: size,
      transform: `scaleX(${sx})`, transformOrigin: '50% 50%', opacity: op,
      filter: `${blur > 0.2 ? `url(#${id}) ` : ''}drop-shadow(${3 * k}px ${5 * k}px ${g}px rgba(0,0,0,${P.glowAlpha})) drop-shadow(0 ${2 * k}px ${g * 0.45}px rgba(0,0,0,${P.glowAlpha}))`}}>
      {blur > 0.2 && (
        <svg width={0} height={0} style={{position: 'absolute'}}>
          <filter id={id} x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation={`${blur} 0`} /></filter>
        </svg>
      )}
      {/* outline layer: stroke is centred on the glyph edge, so 2x width = outline outside the fill */}
      <div style={{...base, color: '#000', WebkitTextStroke: `${stroke * 2}px #000`, strokeLinejoin: 'round'} as React.CSSProperties}>{text}</div>
      <div style={{...base, color}}>{text}</div>
    </div>
  );
};

export const StretchPopCaptions: React.FC<{words: CapWord[]; seed?: number}> = ({words, seed = 7}) => {
  const frame = useCurrentFrame();
  const {fps, width, height} = useVideoConfig();
  const t = frame / fps;
  const i = words.findIndex((w) => t >= w.s && t < w.e);
  if (i < 0) return null;
  const w = words[i];
  return (
    <StretchPopWord key={i} id={`spblur${i}`} text={capcutCase(w.w, i, words)} color={w.color ?? pickColor(i, seed)}
      ageMs={(t - w.s) * 1000} W={width} H={height} />
  );
};

// 5 s sample: the reference's own audio (1.40 s - 6.40 s) on the same paper background
import sampleWords from './sample_words.json';
export const STRETCH_SAMPLE_FRAMES = 150;
export const StretchPopSample: React.FC = () => {
  const [h] = useState(() => delayRender('stretch-pop-font'));
  useEffect(() => { fontReady.then(() => continueRender(h)); }, [h]);
  return (
    <AbsoluteFill style={{backgroundColor: '#fbfbfb'}}>
      <Img src={staticFile('captions/paper_bg.png')} style={{width: '100%', height: '100%'}} />
      <StretchPopCaptions words={sampleWords as CapWord[]} />
      <Audio src={staticFile('captions/sample_audio.m4a')} />
    </AbsoluteFill>
  );
};
