// Task-owned probes of the actual extension scripts. No browser, model or network.
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import vm from 'node:vm';
import test from 'node:test';

const youtube = new URL('../content.js', import.meta.url);
const original = readFileSync(youtube, 'utf8');
const entry = original.lastIndexOf('})();');
assert.ok(entry > 0, 'Expected the observed IIFE boundary');
const exposed = original.slice(0, entry) + `globalThis.probe = {
  normalizeUrl, isProcessableSource, getThumbnailSource, syncThumbnailState,
  clampBlurBox, getIntersectionOverUnion, mergeDetections
};` + original.slice(entry);
const context = vm.createContext({
  document: { readyState: 'loading', addEventListener() {} },
  window: { setTimeout() { throw new Error('Unexpected timer'); } },
  clearTimeout() {}, console, URL,
});
vm.runInContext(exposed, context, { filename: String(youtube) });
const p = context.probe;
const plain = value => JSON.parse(JSON.stringify(value));

test('face blur accepts only static HTTPS YouTube CDN sources', () => {
  for (const source of ['', 'data:image/jpeg;base64,fixture', 'blob:fixture',
    'https://i.ytimg.com/an_webp/fixture.webp', 'https://example.test/fixture.mp4',
    'https://example.test/fixture.webm']) assert.equal(p.isProcessableSource(source), false);
  assert.equal(p.isProcessableSource('https://i.ytimg.com/vi/fixture/hqdefault.jpg'), true);
  assert.equal(p.isProcessableSource('https://i1.ytimg.com/vi/fixture/hqdefault.jpg'), true);
});
test('face blur chooses a real source and preserves original identity after canvas replacement', () => {
  const thumbnail = { currentSrc: '', src: '', dataset: {},
    getAttribute(name) { return name === 'srcset' ? 'https://i.ytimg.com/a.jpg 320w, https://i.ytimg.com/b.jpg 640w' : ''; } };
  assert.equal(p.getThumbnailSource(thumbnail), 'https://i.ytimg.com/a.jpg');
  thumbnail.currentSrc = 'data:image/jpeg;base64,fixture';
  thumbnail.dataset.faceBlurProcessedSource = 'https://i.ytimg.com/original.jpg';
  thumbnail.getAttribute = () => '';
  assert.equal(p.getThumbnailSource(thumbnail), 'https://i.ytimg.com/original.jpg');
});
test('face blur clears stale state when YouTube recycles the image element', () => {
  const thumbnail = { currentSrc: 'https://i.ytimg.com/new.jpg', src: '',
    getAttribute() { return ''; }, dataset: {
      faceBlurProcessedSource: 'https://i.ytimg.com/old.jpg', faceBlurStatus: 'blurred',
      faceBlurObservedSource: 'https://i.ytimg.com/old.jpg',
      faceBlurProcessingSource: 'https://i.ytimg.com/old.jpg',
      faceBlurRetrySource: 'https://i.ytimg.com/old.jpg', faceBlurRetries: '2',
    } };
  assert.equal(p.syncThumbnailState(thumbnail), thumbnail.currentSrc);
  assert.deepEqual(thumbnail.dataset, {});
});
test('face blur clamps synthetic edge boxes and deduplicates overlapping detections', () => {
  assert.deepEqual(plain(p.clampBlurBox({ x: -5, y: -8, width: 30, height: 30 }, 40, 40)),
    { x: 0, y: 0, width: 37, height: 34 });
  const face = { box: { x: 10, y: 10, width: 20, height: 20 } };
  const distant = { box: { x: 100, y: 100, width: 10, height: 10 } };
  assert.equal(p.getIntersectionOverUnion(face.box, face.box), 1);
  assert.equal(p.getIntersectionOverUnion(face.box, distant.box), 0);
  assert.equal(p.mergeDetections([face], [face, distant]).length, 2);
});


function runtimeProbe() {
  const timers=[], revoked=[];
  const doc={readyState:'loading',addEventListener(){},createElement(){return {width:0,height:0,getContext(){return {drawImage(){},filter:'none'};},toDataURL(){return 'data:image/jpeg;base64,fixture';}};}};
  const injected=original.slice(0,entry)+`globalThis.runtime={
    processSingleThumbnail,enqueueThumbnail,
    snapshot:()=>({active:activeProcesses,queued:processingQueue.length}),
    setProcess:fn=>{processSingleThumbnail=fn;},
    setImageFactory:fn=>{createUntaintedImage=fn;},
    setDetector:fn=>{detectFaces=fn;}
  };`+original.slice(entry);
  class TestURL extends URL { static revokeObjectURL(url) { revoked.push(url); } }
  const ctx=vm.createContext({document:doc,window:{setTimeout(fn){timers.push(fn);return timers.length;}},clearTimeout(){},console,URL:TestURL});
  vm.runInContext(injected,ctx,{filename:'content.js'});
  return {runtime:ctx.runtime,timers,revoked};
}
function thumbnail(source) {
  return {currentSrc:source,src:source,isConnected:true,dataset:{},getAttribute(name){return name==='src'?this.currentSrc:'';},removeAttribute(){}};
}
const settle=async()=>{for(let i=0;i<12;i++)await Promise.resolve();};
test('face blur queue stays within three processes and drains after completions',async()=>{
  const {runtime}=runtimeProbe(),pending=[];
  runtime.setProcess(()=>new Promise(resolve=>pending.push(resolve)));
  for(let i=0;i<5;i++)runtime.enqueueThumbnail(thumbnail('https://i.ytimg.com/'+i+'.jpg'));
  assert.deepEqual(plain(runtime.snapshot()),{active:3,queued:2});
  pending.shift()();await settle();assert.deepEqual(plain(runtime.snapshot()),{active:3,queued:1});
  pending.shift()();await settle();assert.deepEqual(plain(runtime.snapshot()),{active:3,queued:0});
  while(pending.length)pending.shift()();await settle();assert.deepEqual(plain(runtime.snapshot()),{active:0,queued:0});
});
test('an old no-face completion cannot clear work started for a recycled thumbnail source',async()=>{
  const {runtime,revoked}=runtimeProbe();let release;
  runtime.setImageFactory(async()=>({image:{naturalWidth:32,naturalHeight:32},objectUrl:'blob:fixture'}));
  runtime.setDetector(()=>new Promise(resolve=>{release=resolve;}));
  const image=thumbnail('https://i.ytimg.com/old.jpg');image.dataset.faceBlurProcessingSource=image.currentSrc;
  const pending=runtime.processSingleThumbnail(image);await settle();assert.equal(typeof release,'function');
  image.currentSrc='https://i.ytimg.com/new.jpg';image.dataset.faceBlurProcessingSource=image.currentSrc;
  release([]);await pending;
  assert.equal(image.dataset.faceBlurProcessingSource,'https://i.ytimg.com/new.jpg');
  assert.notEqual(image.dataset.faceBlurProcessedSource,'https://i.ytimg.com/old.jpg');
  assert.deepEqual(revoked,['blob:fixture']);
});

test('an old failed fetch cannot retry or clear work for a recycled thumbnail source',async()=>{
  const {runtime,timers}=runtimeProbe();let reject;
  runtime.setImageFactory(()=>new Promise((_,fail)=>{reject=fail;}));
  const image=thumbnail('https://i.ytimg.com/old.jpg');image.dataset.faceBlurProcessingSource=image.currentSrc;
  const pending=runtime.processSingleThumbnail(image);await settle();assert.equal(typeof reject,'function');
  image.currentSrc='https://i.ytimg.com/new.jpg';image.dataset.faceBlurProcessingSource=image.currentSrc;
  image.dataset.faceBlurRetrySource=image.currentSrc;image.dataset.faceBlurRetries='2';
  reject(new Error('Synthetic old fetch failure'));await pending;
  assert.equal(image.dataset.faceBlurProcessingSource,'https://i.ytimg.com/new.jpg');
  assert.equal(image.dataset.faceBlurRetrySource,'https://i.ytimg.com/new.jpg');
  assert.equal(image.dataset.faceBlurRetries,'2');assert.equal(timers.length,0);
});
