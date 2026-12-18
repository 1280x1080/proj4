import React from 'react';
import {AbsoluteFill} from 'remotion';
import {DeagzzzText, DEAGZZZ_STYLES, DeagzzzStyleName} from './DeagzzzText';

// One row of the preset sheet: <preset> "HELLO! ITS ME," / name style “VERITY” / <preset> "ASK ME ANYTHING"
export const TextSheet: React.FC<{preset: string; nameColor?: string}> = ({preset, nameColor = '#28ebe1'}) => {
  const st = DEAGZZZ_STYLES[preset as DeagzzzStyleName];
  const two = (st.layout?.auto_split_lines ?? 1) >= 2;
  const a = two ? 'HELLO!\nITS ME,' : 'HELLO! ITS ME,\n';
  const b = two ? 'ASK ME\nANYTHING' : 'ASK ME ANYTHING\n';
  const h = two ? 230 : 130;
  const row = (y: number, hh: number, el: React.ReactNode) => (
    <div style={{position: 'absolute', left: 0, right: 0, top: y, height: hh, display: 'flex', alignItems: 'center', justifyContent: 'center'}}>{el}</div>
  );
  return (
    <AbsoluteFill style={{background: '#3a3f47'}}>
      {row(20, h, <DeagzzzText style={preset as DeagzzzStyleName} text={a} durationInSeconds={20} width={1080} maxWidthPx={1000} />)}
      {row(20 + h, 130, <DeagzzzText style="deagzzz_name_light_glow" mainColor={nameColor} text={'\u201cVERITY\u201d\n'} durationInSeconds={20} width={1080} maxWidthPx={1000} />)}
      {row(150 + h, h, <DeagzzzText style={preset as DeagzzzStyleName} text={b} durationInSeconds={20} width={1080} maxWidthPx={1000} />)}
    </AbsoluteFill>
  );
};

// One sample of one preset (for the reference vs. mine comparison sheets)
export const VarOne: React.FC<{preset: string; text: string; color?: string; bg?: string}> = ({preset, text, color, bg = '#3a3f47'}) => (
  <AbsoluteFill style={{background: bg, alignItems: 'center', justifyContent: 'center'}}>
    <DeagzzzText style={preset as DeagzzzStyleName} mainColor={color} text={text} durationInSeconds={20} width={1080} maxWidthPx={1020} />
  </AbsoluteFill>
);
