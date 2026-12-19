// Bad Taste (Sorted Food x ClipFarm) edit, built from the 5 campaign references:
//   9:16 canvas: title bar on top (2 bold lines, one highlight word, emojis), 1:1 main video, @SortedFood watermark under it.
//   Captions: CapCut Color Bounce (StretchPopWord), one word at a time on the video, yellow / cyan / white.
//   Flashes: full-video colour hits (red / green / white / yellow) that peak ON the sfx peak and fade.
//   Pop-ups: "Sudden BOOM / SHOCK" (Whop AI v2 > MEME POPOUTS > POP-OUT ANIMATIONS, animation 2):
//     the image covers the whole 1:1 video with a hard slap-in (3 frames), holds until 0.5 s, then fades for 0.5 s,
//     and its first full frame lands on the sfx peak.
//   Optional "swoosh" pop-up (animation 1) for casual pop-ups: eases up from below, eases back down.
import React, {useEffect, useState} from 'react';
import {AbsoluteFill, Audio, Img, OffthreadVideo, Sequence, continueRender, delayRender, interpolate, staticFile, useCurrentFrame, useVideoConfig, Easing} from 'remotion';
import {loadFont} from '@remotion/fonts';
import {StretchPopWord, pickColor, capcutCase, CapWord} from '../captions/StretchPopCaption';

export type TitlePart = {t?: string; c?: string; e?: string};   // text (+colour) or emoji code (public/xs/ios/<e>.png)
export type BTData = {
  dur: number;
  title: TitlePart[][];               // lines
  titleBg?: string; titleColor?: string;
  sub?: string; subUntil?: number;    // small line at the top of the video (r2 / r5 style)
  clip: string;                       // 1080x1080 main video (public path), audio = original show audio
  clipVol?: number;
  words: CapWord[];
  capSize?: number; capY?: number;    // caption size px / centre y inside the 1:1 video (0..1)
  flashes?: {at: number; color: string; dur?: number; peak?: number}[];
  pops?: {at: number; img: string; kind?: 'boom' | 'swoosh'; dur?: number; fit?: 'cover' | 'contain'; bg?: string}[];
  stickers?: {at: number; dur: number; e: string; x: number; y: number; size: number}[];   // emoji on the video (px in the 1:1 box)
  actions?: {at: number; dur: number; text: string; y?: number}[];                          // "*eats*" style
  zooms?: {at: number; dur: number; from: number; to: number; x?: number; y?: number}[];    // punch-ins on the 1:1 video
  sfx?: {at: number; src: string; peak?: number; vol?: number; len?: number}[];             // at = time of the sfx PEAK
  music?: {src: string; start?: number; vol?: number};
};

const VT = 412;          // video top (px) - measured on the refs
const VS = 1080;         // video size (1:1)
const fontsReady = Promise.all([
  loadFont({family: 'CapcutMontserrat', url: staticFile('fonts/capcut/CapcutMontserrat.ttf'), weight: '400', style: 'normal'}),
]);

const Title: React.FC<{d: BTData}> = ({d}) => {
  const fg = d.titleColor ?? '#fff';
  return (
    <div style={{position: 'absolute', left: 40, right: 40, top: 0, height: VT - 14, display: 'flex', flexDirection: 'column',
      justifyContent: 'flex-end', alignItems: 'center', fontFamily: 'CapcutMontserrat', fontSize: 66, lineHeight: 1.18, color: fg,
      textAlign: 'center', letterSpacing: -0.5}}>
      {d.title.map((line, i) => (
        <div key={i} style={{whiteSpace: 'nowrap', fontSize: Math.min(66, Math.floor(66 * 31 / Math.max(31, line.reduce((n, p) => n + (p.t ? p.t.length : 2), 0))))}}>
          {line.map((p, j) => p.e
            ? <Img key={j} src={staticFile(`xs/ios/${p.e}.png`)} style={{height: 70, width: 70, verticalAlign: '-12px', marginLeft: 6}} />
            : <span key={j} style={{color: p.c ?? fg}}>{p.t}</span>)}
        </div>
      ))}
    </div>
  );
};

const Flash: React.FC<{color: string; age: number; dur: number; peak: number}> = ({color, age, dur, peak}) => {
  // hits full strength on the first frame (= sfx peak), then eases out like the refs
  const o = interpolate(age, [0, dur], [peak, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.out(Easing.quad)});
  return <AbsoluteFill style={{backgroundColor: color, opacity: o, mixBlendMode: color === '#ffffff' ? 'screen' : 'normal'}} />;
};

const Pop: React.FC<{img: string; age: number; kind: string; dur: number; fit: string; bg?: string}> = ({img, age, kind, dur, fit, bg}) => {
  let s = 1, o = 1, ty = 0, rot = 0;
  if (kind === 'boom') {
    // slap: 1.35 -> 0.97 -> 1.0 in 3 frames, small kick in rotation, hold to 0.5 s, fade 0.5 s
    s = interpolate(age, [0, 1 / 30, 2 / 30, 3 / 30], [1.35, 1.0, 0.97, 1.0], {extrapolateRight: 'clamp'});
    rot = interpolate(age, [0, 2 / 30, 4 / 30], [-4, 1.5, 0], {extrapolateRight: 'clamp'});
    o = interpolate(age, [0, 0.5, 1.0], [1, 1, 0], {extrapolateRight: 'clamp'});
  } else {
    // swoosh (animation 1): eases out up from below, holds, eases back down. Used for images whose background is removed.
    ty = age < dur / 2
      ? interpolate(age, [0, 0.22], [VS, 0], {extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic)})
      : interpolate(age, [dur - 0.22, dur], [0, VS], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.in(Easing.cubic)});
  }
  return (
    <AbsoluteFill style={{backgroundColor: bg ?? (kind === 'boom' ? '#000' : 'transparent'), opacity: o, transform: `translateY(${ty}px) scale(${s}) rotate(${rot}deg)`}}>
      <Img src={staticFile(img)} style={kind === 'boom' ? {width: '100%', height: '100%', objectFit: fit as 'cover' | 'contain'}
        : {position: 'absolute', left: '10%', top: '12%', width: '80%', height: '80%', objectFit: 'contain', filter: 'drop-shadow(0 10px 24px rgba(0,0,0,0.6))'}} />
    </AbsoluteFill>
  );
};

export const BadTaste: React.FC<{d: BTData}> = ({d}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const t = frame / fps;
  const [h] = useState(() => delayRender('bt-fonts'));
  useEffect(() => { fontsReady.then(() => continueRender(h)); }, [h]);

  const wi = d.words.findIndex((w) => t >= w.s && t < w.e);
  const zoom = (d.zooms ?? []).find((z) => t >= z.at && t < z.at + z.dur);
  const zs = zoom ? interpolate(t, [zoom.at, zoom.at + zoom.dur], [zoom.from, zoom.to], {easing: Easing.out(Easing.cubic)}) : 1;

  return (
    <AbsoluteFill style={{backgroundColor: '#000'}}>
      <AbsoluteFill style={{backgroundColor: d.titleBg ?? '#000', height: VT}} />
      <Title d={d} />
      {/* 1:1 video box */}
      <div style={{position: 'absolute', left: 0, top: VT, width: VS, height: VS, overflow: 'hidden'}}>
        <div style={{position: 'absolute', inset: 0, transform: `scale(${zs})`, transformOrigin: `${(zoom?.x ?? 0.5) * 100}% ${(zoom?.y ?? 0.45) * 100}%`}}>
          <OffthreadVideo src={staticFile(d.clip)} volume={d.clipVol ?? 1} style={{width: VS, height: VS}} />
        </div>
        {(d.stickers ?? []).filter((k) => t >= k.at && t < k.at + k.dur).map((k, i) => {
          const a = t - k.at; const s = interpolate(a, [0, 0.08, 0.16], [0.3, 1.15, 1], {extrapolateRight: 'clamp'});
          return <Img key={i} src={staticFile(`xs/ios/${k.e}.png`)} style={{position: 'absolute', left: k.x - k.size / 2, top: k.y - k.size / 2, width: k.size, height: k.size, transform: `scale(${s})`}} />;
        })}
        {d.sub && t < (d.subUntil ?? 999) && (
          <div style={{position: 'absolute', left: 30, right: 30, top: 26, textAlign: 'center', fontFamily: 'CapcutMontserrat', fontSize: 44,
            color: '#fff', textShadow: '0 0 10px rgba(0,0,0,0.9), 0 2px 3px #000'}}>{d.sub}</div>
        )}
        {(d.actions ?? []).filter((x) => t >= x.at && t < x.at + x.dur).map((x, i) => (
          <div key={i} style={{position: 'absolute', left: 0, right: 0, top: (x.y ?? 0.2) * VS, textAlign: 'center', fontFamily: 'CapcutMontserrat',
            fontSize: 50, color: '#fff', textShadow: '0 0 10px rgba(0,0,0,0.9), 0 2px 3px #000'}}>{x.text}</div>
        ))}
        {(d.flashes ?? []).filter((f) => t >= f.at && t < f.at + (f.dur ?? 0.4)).map((f, i) => (
          <Flash key={i} color={f.color} age={t - f.at} dur={f.dur ?? 0.4} peak={f.peak ?? 0.92} />
        ))}
        {wi >= 0 && (
          <StretchPopWord key={wi} id={`btw${wi}`} text={capcutCase(d.words[wi].w, wi, d.words)} color={d.words[wi].color ?? pickColor(wi, 11)}
            ageMs={(t - d.words[wi].s) * 1000} W={VS} H={VS} sizePx={d.capSize ?? 92} yFrac={d.capY ?? 0.58} />
        )}
        {(d.pops ?? []).filter((p) => t >= p.at && t < p.at + (p.kind === 'swoosh' ? (p.dur ?? 1.2) : 1.0)).map((p, i) => (
          <Pop key={i} img={p.img} age={t - p.at} kind={p.kind ?? 'boom'} dur={p.dur ?? 1.2} fit={p.fit ?? 'cover'} bg={p.bg} />
        ))}
      </div>
      <Img src={staticFile('bt/watermark.png')} style={{position: 'absolute', left: (1080 - 560) / 2, top: VT + VS + 22, width: 560}} />
      {/* audio: sfx placed so their loudest point lands on `at` */}
      {(d.sfx ?? []).map((x, i) => {
        const from = Math.round((x.at - (x.peak ?? 0)) * fps);
        const skip = from < 0 ? -from : 0;
        return (
          <Sequence key={i} from={Math.max(0, from)} durationInFrames={Math.round((x.len ?? 3) * fps)}>
            <Audio src={staticFile(x.src)} volume={x.vol ?? 0.8} startFrom={skip} />
          </Sequence>
        );
      })}
      {d.music && <Audio src={staticFile(d.music.src)} volume={d.music.vol ?? 0.12} startFrom={Math.round((d.music.start ?? 0) * fps)} />}
    </AbsoluteFill>
  );
};
