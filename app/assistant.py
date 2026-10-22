"""Grounded Korean operations queries, also exposed for a future SUDA adapter."""
import re
from collections import Counter
from datetime import datetime, timedelta, timezone
from .incidents import LABELS

TOOLS=[{'name':'query_monitoring','description':'현재 관제 상태 또는 저장된 사건 후보 기록을 조회합니다. 기록을 변경하지 않습니다.',
        'parameters':{'type':'object','properties':{'intent':{'type':'string','enum':['scene','people','pending','recent','fall','presence','today','help']},
          'location':{'type':'string','description':'장소 이름 일부. 생략 시 모든 장소.'}},'required':['intent'],'additionalProperties':False}}]


def intent_from_text(text):
    q=re.sub(r'\s+','',text.lower())
    if any(word in q for word in ('넘어','쓰러','낙상','fall')):return 'fall'
    if any(word in q for word in ('오래','체류','배회')):return 'presence'
    if any(word in q for word in ('몇명','몇사람','사람수','인원','얼마나많')):return 'people'
    if any(word in q for word in ('확인할','확인해야','확인필요','미처리','검토전','안한','어디야','처리할')):return 'pending'
    if '오늘' in q:return 'today'
    if any(word in q for word in ('최근','기록','이벤트','사건','알림','감지된')):return 'recent'
    if any(word in q for word in ('지금','상황','화면','장면','보여','무슨','어떤')):return 'scene'
    return 'help'


def compact_record(item):
    analysis=item['analysis'];metadata=analysis.get('live',{})
    return {'id':item['id'],'location':item['location'],'created_at':item['created_at'],'status':item['status'],
            'kind':analysis.get('event_kind','zone_occupancy' if metadata else 'analysis'),
            'label':LABELS.get(analysis.get('event_kind'),'구역 내 사람 감지' if metadata else '자료 분석'),
            'source':metadata.get('config',{}).get('source'),'thumbnail':analysis['source'] if metadata else analysis['frames'][0]['name']}


def answer_query(question,items,snapshot=None,intent=None,location=''):
    intent=intent or intent_from_text(question)
    if intent not in {x for x in TOOLS[0]['parameters']['properties']['intent']['enum']}:
        intent='help'
    response={'question':question,'intent':intent,'records':[],'answer':'','basis':'실제 관제 상태·저장 기록 조회','generated':False}
    if intent=='help':
        response['answer']='현재 화면의 사람 수, 확인할 곳, 최근 감지 기록, 오늘 기록, 낙상 후보와 장기 체류 후보를 물어보세요. 예를 들어, 지금 사람이 몇 명이야, 라고 말씀하시면 됩니다.'
        return response
    if intent in {'scene','people'}:
        if not snapshot:
            response['answer']='현재 분석 중인 최신 영상이 없습니다. 실시간 관제를 시작한 뒤 다시 물어보세요. 저장된 내용은 최근 감지 기록으로 조회할 수 있습니다.'
            return response
        config=snapshot['config'];detections=snapshot['detections'];counts=Counter(d['label'] for d in detections)
        people=sum(d['class_id']==0 for d in detections)
        response.update(captured_at=snapshot['captured_at'],source=config['source'])
        prefix=f"{config['location']}의 {'재생 영상' if config['source']=='file' else '카메라'}에서 "
        response['answer']=prefix+f"사람 {people}명이 탐지됐고, 지정 구역 안에는 {snapshot['rule']['people_in_zone']}명이 있습니다."
        if intent=='scene':
            objects=[f'{label} {count}개' for label,count in counts.items() if label!='사람'][:4]
            if objects:response['answer']+=' 함께 탐지된 물체는 '+', '.join(objects)+'입니다.'
            candidates=sum(p.get('posture')=='fall_candidate' for p in snapshot.get('poses',[]))
            if candidates:response['answer']+=f' 자세 분석에서 낙상 후보 {candidates}건이 표시돼 있습니다. 실제 장면을 확인해 주세요.'
        response['answer']+=' 탐지 결과이므로 화면과 함께 확인해 주세요.'
        return response
    records=[item for item in items if item['analysis'].get('live') and item['analysis'].get('event_kind')!='scene_description']
    if location:records=[item for item in records if location.strip().casefold() in item['location'].casefold()]
    if intent=='pending':records=[item for item in records if item['status']!='resolved']
    if intent=='fall':records=[item for item in records if item['analysis'].get('event_kind')=='fall_candidate']
    if intent=='presence':records=[item for item in records if item['analysis'].get('event_kind')=='long_presence']
    today_only = intent=='today' or '오늘' in question
    if today_only:
        today=datetime.now(timezone(timedelta(hours=9))).date()
        records=[item for item in records if datetime.fromisoformat(item['created_at']).astimezone(timezone(timedelta(hours=9))).date()==today]
    records=sorted(records,key=lambda item:item['created_at'],reverse=True)
    response['total']=len(records);response['records']=[compact_record(item) for item in records[:5]]
    topic={'pending':'아직 검토 또는 조치가 끝나지 않은 감지 기록','fall':'저장된 낙상 후보','presence':'저장된 장기 체류 후보','today':'오늘의 감지 기록','recent':'저장된 감지 기록'}[intent]
    if today_only and intent != 'today':topic='오늘의 '+topic
    if not records:
        response['answer']=topic+'이 없습니다.'
        if intent in {'fall','presence'}:response['answer']+=' 해당 상황이 없었다는 뜻은 아니며, 감지되지 않았거나 분석하지 않은 시간은 포함하지 않습니다.'
        return response
    latest=records[0];local_time=datetime.fromisoformat(latest['created_at']).astimezone(timezone(timedelta(hours=9)))
    label=LABELS.get(latest['analysis'].get('event_kind'),'구역 내 사람 감지')
    response['answer']=f"{topic}은 {len(records)}건입니다. 가장 최근은 {local_time.month}월 {local_time.day}일 {local_time.hour}시 {local_time.minute}분, {latest['location']}의 {label}입니다."
    if latest['analysis']['live']['config']['source']=='file':response['answer']+=' 동영상 재생 중 남긴 기록입니다.'
    response['answer']+=' 관련 장면을 화면에서 확인해 주세요.'
    return response
