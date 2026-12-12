#!/usr/bin/env node
// Сборка ролика: кадры из дека + озвучка macOS say + ffmpeg.
// Воспроизводимо: меняешь media/scenes.json — пересобираешь.
import { execFileSync } from 'node:child_process'
import { readFileSync, writeFileSync, mkdirSync, existsSync } from 'node:fs'
import { createRequire } from 'node:module'
import { resolve as pathResolve } from 'node:path'

const require = createRequire(import.meta.url)
const ffmpeg = require(pathResolve('tools/media/node_modules/ffmpeg-static'))

const scenes = JSON.parse(readFileSync('media/scenes.json', 'utf8'))
const VOICE = process.env.VOICE ?? 'Milena'
const RATE = process.env.RATE ?? '178'
const TAIL = 0.7
const FPS = 30

mkdirSync('media/audio', { recursive: true })
mkdirSync('media/scenes', { recursive: true })

function run(cmd, args) {
  execFileSync(cmd, args, { stdio: ['ignore', 'pipe', 'pipe'] })
}

function audioDuration(file) {
  const info = execFileSync('afinfo', [file]).toString()
  const m = info.match(/estimated duration:\s*([\d.]+)/)
  if (!m) throw new Error(`no duration for ${file}`)
  return Number(m[1])
}

const srt = []
let t = 0
const list = []

for (const [i, scene] of scenes.entries()) {
  const wav = `media/audio/${scene.id}.aiff`
  if (!existsSync(wav) || process.env.FORCE) {
    run('say', ['-v', VOICE, '-r', RATE, '-o', wav, scene.text])
  }
  const ad = audioDuration(wav)
  const dur = ad + TAIL
  const out = `media/scenes/${scene.id}.mp4`

  const vf = [
    'scale=1920:1080:force_original_aspect_ratio=decrease',
    'pad=1920:1080:(ow-iw)/2:(oh-ih)/2',
    `zoompan=z='min(zoom+0.00030,1.05)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1920x1080:fps=${FPS}`,
    'fade=t=in:st=0:d=0.35',
    `fade=t=out:st=${(dur - 0.45).toFixed(3)}:d=0.45`,
    'format=yuv420p',
  ].join(',')

  if (!existsSync(out) || process.env.FORCE) {
    run(ffmpeg, [
      '-y', '-loop', '1', '-framerate', String(FPS), '-i', scene.frame,
      '-i', wav,
      '-vf', vf,
      '-af', `apad=pad_dur=${TAIL},aresample=48000`,
      '-t', dur.toFixed(3),
      '-c:v', 'libx264', '-preset', 'medium', '-crf', '20',
      '-c:a', 'aac', '-b:a', '160k', '-ac', '2', '-ar', '48000',
      '-shortest', out,
    ])
  }

  // SRT: фразы внутри сцены, время пропорционально длине
  const parts = scene.text.match(/[^.!?…]+[.!?…]?/g).map((s) => s.trim()).filter(Boolean)
  const totalChars = parts.reduce((a, s) => a + s.length, 0)
  let cue = t + 0.15
  const speakEnd = t + ad
  for (const p of parts) {
    const d = Math.max(1.2, ((speakEnd - t) * p.length) / totalChars)
    srt.push(
      `${srt.length + 1}\n${stamp(cue)} --> ${stamp(Math.min(cue + d, speakEnd))}\n${p}\n`,
    )
    cue += d
  }

  list.push(`file '${pathResolve(out)}'`)
  t += dur
}

function stamp(sec) {
  const ms = Math.round((sec % 1) * 1000)
  const s = Math.floor(sec) % 60
  const m = Math.floor(sec / 60) % 60
  const h = Math.floor(sec / 3600)
  return `${String(h).padStart(2, '0')}:${String(m).padStart(2, '0')}:${String(s).padStart(2, '0')},${String(ms).padStart(3, '0')}`
}

writeFileSync('media/scenes/list.txt', list.join('\n') + '\n')
writeFileSync('artifacts/orbit-pitch.srt', srt.join('\n'))

run(ffmpeg, [
  '-y', '-f', 'concat', '-safe', '0', '-i', 'media/scenes/list.txt',
  '-c', 'copy', '-movflags', '+faststart', 'artifacts/orbit-pitch.mp4',
])

console.log(`video: ${t.toFixed(1)} s, scenes: ${scenes.length}`)
