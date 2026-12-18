"""Create an entirely synthetic, redistributable contract fixture (MIT)."""
from pathlib import Path
import hashlib,json,struct
from make_schemas import VERSION

ROOT=Path(__file__).resolve().parents[1]

def put(path,obj):
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

def main():
    p=ROOT/'examples/minimal';(p/'source').mkdir(parents=True,exist_ok=True);(p/'assets').mkdir(exist_ok=True)
    lines=['; Synthetic contract fixture; not a converted commercial game.',
           '*start','欢迎来到双屏移植标准示例。[p]',
           '[link target=*left]左边[endlink]', '[link target=*right]右边[endlink]', '[s]',
           '*left','选择了左边。[p]','[jump target=*done]',
           '*right','选择了右边。[p]', '[jump target=*done]',
           '*done','结束。[p]', '[s]']
    (p/'source/first.ks').write_text('\n'.join(lines)+'\n',encoding='utf-8')
    raw=b''.join(struct.pack('<H',0x8000|((x//16)%2*10+3)|(((y//16)%2*8+5)<<5)|(15<<10)) for y in range(144) for x in range(256))
    (p/'assets/checker.rgb555').write_bytes(raw)
    put(p/'assets.json',{'spec_version':VERSION,'assets':[{'id':'checker','kind':'image','path':'assets/checker.rgb555','sha256':hashlib.sha256(raw).hexdigest(),'bytes':len(raw),'format':'rgb555-le','width':256,'height':144}]})
    def e(id,op,args,line):return {'id':id,'op':op,'args':args,'source':{'file':'first.ks','line':line,'column':1}}
    scenes=[{'id':'start','events':[
        e('start.layer','layer',{'id':'background','page':'back','asset':'checker','transform':[1,0,0,1,0,0],'opacity':255,'visible':True,'blend':'normal'},2),
        e('start.present','present',{'transition_us':0},2),
        e('start.set','set',{'scope':'story','key':'route','value':'none'},2),
        e('start.text','text',{'text':'欢迎来到双屏移植标准示例。','speaker':''},3),
        e('start.choice','choice',{'options':[{'text':'左边','target':'left'},{'text':'右边','target':'right'}]},4)]},
        {'id':'left','events':[e('left.set','set',{'scope':'story','key':'route','value':'left'},7),e('left.text','text',{'text':'选择了左边。'},8),e('left.jump','jump',{'target':'done'},9)]},
        {'id':'right','events':[e('right.set','set',{'scope':'story','key':'route','value':'right'},10),e('right.text','text',{'text':'选择了右边。'},11),e('right.jump','jump',{'target':'done'},12)]},
        {'id':'done','events':[e('done.unlock','unlock',{'item':'demo.completed'},13),e('done.wait','wait',{'duration_us':250000},13),e('done.text','text',{'text':'结束。'},14),e('done.end','end',{},15)]}]
    put(p/'ir.json',{'spec_version':VERSION,'entry':'start','scenes':scenes})
    put(p/'acceptance.json',{'spec_version':VERSION,'tests':[{'id':name,'kind':'hardware' if name=='performance' else 'emulator','status':'not_run','profile':'ntr-baseline','notes':'尚未接入通用 NDS 运行时，不能填写通过。'} for name in ['flow.paths','render.keyframes','ui.transitions','save.resume','audio.sync','performance']],'unresolved':['通用 NDS IR 后端尚未实现；本例只验证主机端契约。']})
    put(p/'project.json',{'spec_version':VERSION,'game':{'id':'demo.synthetic','title':'双屏标准合成示例','content_version':'0.1.0'},'adapter':{'id':'example.synthetic','version':'0.1.0','status':'example'},'source':{'root':'source','encoding':'utf-8'},'profile':{'id':'ntr-baseline','viewport':[0,24,256,144],'fps':12,'heap_budget_bytes':2097152,'reserve_bytes':1048576},'runtime':{'id':'not-integrated','status':'not-integrated','capabilities':[]},'ir':'ir.json','assets':'assets.json','acceptance':'acceptance.json'})

if __name__=='__main__':main()
