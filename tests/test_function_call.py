import unittest
from datetime import datetime, timedelta, timezone
from unittest import mock

from app import function_call as fc

KST = timezone(timedelta(hours=9))


def record(rid, kind, hours_ago=0, status='unreviewed', location='일층 복도'):
    created = (datetime.now(KST) - timedelta(hours=hours_ago)).isoformat()
    incident = {'kind': kind, 'evidence': {'hip_drop_body_heights': .3, 'shoulder_drop_body_heights': .28, 'horizontal_seconds': 1.2}} if kind == 'fall_candidate' else None
    return {'id': rid, 'location': location, 'created_at': created, 'status': status,
            'analysis': {'event_kind': kind, 'text': '서 있던 자세에서 어깨와 골반이 빠르게 내려갔습니다.', 'source': 'original.jpg',
                         'frames': [{'name': 'frame-0.jpg'}], 'live': {'config': {'source': 'camera'}, 'incident': incident}}}


ITEMS = [record('a', 'fall_candidate', 1), record('b', 'long_presence', 2, location='로비'),
         record('c', 'fall_candidate', 30, 'resolved'), record('d', 'zone_occupancy', 0.2)]


def ask(raw, question='질문', selected=None):
    with mock.patch.object(fc.router, 'available', return_value=True), mock.patch.object(fc.router, 'generate', return_value=raw):
        return fc.answer_with_llm(question, ITEMS, None, selected)


class FunctionCallTests(unittest.TestCase):
    def setUp(self):
        fc.router.last_list = []

    def test_record_filters_follow_call_arguments(self):
        r = ask('<maum_1>(event_type=1, time_range=2, review_status=1, location=-1)<maum_end>')
        self.assertEqual([x['id'] for x in r['records']], ['a'])
        self.assertEqual(r['engine'], 'llm')
        self.assertIn('1건', r['answer'])
        r = ask('<maum_1>(event_type=-1, time_range=-1, review_status=-1, location=로비)<maum_end>')
        self.assertEqual([x['id'] for x in r['records']], ['b'])

    def test_list_position_refers_to_last_query(self):
        ask('<maum_1>(event_type=1, time_range=-1, review_status=-1, location=-1)<maum_end>')
        r = ask('<maum_2>(event_ref=4)<maum_end>')
        self.assertEqual(r['actions'], [{'type': 'open_record', 'record_id': 'c'}])

    def test_selected_reference_without_selection_asks_back(self):
        r = ask('<maum_3>(event_ref=1)<maum_end>')
        self.assertEqual(r['intent'], 'clarify')
        r = ask('<maum_3>(event_ref=1)<maum_end>', selected='a')
        self.assertIn('30%', r['answer'])

    def test_status_change_needs_confirmation_and_never_saves(self):
        r = ask('<maum_6>(event_ref=2, status=3)<maum_end>')
        self.assertEqual(r['actions'], [{'type': 'confirm_status', 'record_id': 'd', 'status': 'resolved'}])
        self.assertEqual(ITEMS[3]['status'], 'unreviewed')
        self.assertEqual(ask('<maum_6>(event_ref=2, status=-1)<maum_end>')['intent'], 'clarify')

    def test_parallel_and_reject(self):
        r = ask('<maum_2>(event_ref=2)<maum_end><maum_3>(event_ref=2)<maum_end>')
        self.assertEqual(r['intent'], 'evidence+reason')
        self.assertIn('신원', ask('<maum_5>(reason=2)<maum_end>')['answer'])

    def test_invalid_output_falls_back_to_rules(self):
        self.assertIsNone(ask('모르겠어요'))
        self.assertIsNone(ask('<maum_1>(event_type=9, time_range=2, review_status=1, location=-1)<maum_end>'))
        with mock.patch.object(fc.router, 'available', return_value=False):
            self.assertIsNone(fc.answer_with_llm('오늘 낙상', ITEMS))

    def test_live_status_without_camera_is_not_zero_people(self):
        r = ask('<maum_0>(location=-1, info=1)<maum_end>')
        self.assertIn('최신 영상이 없습니다', r['answer'])


if __name__ == '__main__':
    unittest.main()
