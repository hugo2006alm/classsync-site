async page => {
 const layout = [];
 for(const width of [320,390,1440]){
   await page.setViewportSize({width,height:844});
   for(const path of ['/','/docs/','/docs/setup/','/docs/self-host/','/changelog/','/404.html']){
     await page.goto('http://127.0.0.1:41837'+path);
     await page.evaluate(async () => {await document.fonts.ready});
     const broken=await page.evaluate(()=>[...document.images].filter(el=>el.currentSrc && (el.getBoundingClientRect().top < innerHeight) && (!el.complete||!el.naturalWidth)).map(el=>el.currentSrc)); if(broken.length)throw Error('Missing image: '+broken.join(','));
     const over=await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth);
     if(over)throw Error('Horizontal scroll: '+width+' '+path);
     layout.push(width+path);
   }
 }
 await page.goto('http://127.0.0.1:41837/');
 await page.getByText('Find a class',{exact:false}).first().focus();
 await page.keyboard.press('Enter');
 if(!await page.locator('details[open] h3').getByText('One index, every semester.').count())throw Error('Guide selection failed');
 for(const item of await page.locator('details[name="field-guide"]').all()){
   const summary=item.locator('summary'); if(!(await item.evaluate(el=>el.open)))await summary.click();
   const pic=item.locator('img');
   if(await pic.count()){await pic.scrollIntoViewIfNeeded(); await pic.evaluate(el=>el.decode());if(await pic.evaluate(el=>el.naturalWidth)!==390)throw Error('Wrong guide capture');}
 }
 await page.emulateMedia({colorScheme:'dark',reducedMotion:'reduce'}); await page.goto('http://127.0.0.1:41837/'); 
 await page.getByRole('link',{name:'iPhone via SideStore'}).click();
 if(new URL(page.url()).hash!=='#ios-preview')throw Error('iPhone path failed');
 return 'Verified '+layout.length+' route/viewport pairs, local captures, keyboard interaction, dark/reduced-motion media and iPhone installation link.';
}
