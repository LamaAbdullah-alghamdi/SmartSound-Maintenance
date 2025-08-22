import torch
import torch.nn as nn
import dgl
import networkx as nx
from dgl.nn import GraphConv
import numpy as np

class FacilityGNN(nn.Module):
    def __init__(self, in_feats, hidden_size, num_classes):
        super(FacilityGNN, self).__init__()
        self.conv1 = GraphConv(in_feats, hidden_size)
        self.conv2 = GraphConv(hidden_size, hidden_size)
        self.classify = nn.Linear(hidden_size, num_classes)
    
    def forward(self, g, features):
        h = self.conv1(g, features)
        h = torch.relu(h)
        h = self.conv2(g, h)
        h = torch.relu(h)
        with g.local_scope():
            g.ndata['h'] = h
            hg = dgl.mean_nodes(g, 'h')
            return self.classify(hg)

class PatternDetector:
    def __init__(self):
        self.graph = None
        self.model = None
        self.facility_features = {}
    
    def build_facility_graph(self, facilities_data):
        """بناء الرسم البياني للمرافق"""
        G = nx.Graph()
        
        for facility in facilities_data:
            facility_id = facility['id']
            G.add_node(facility_id, **facility)
            
            # إضافة حواف بناء على التشابه
            for other_id, other_facility in facilities_data.items():
                if facility_id != other_id:
                    similarity = self.calculate_similarity(
                        facility, other_facility
                    )
                    if similarity > 0.7:  # عتبة التشابه
                        G.add_edge(facility_id, other_id, weight=similarity)
        
        self.graph = dgl.from_networkx(G)
        return self.graph
    
    def calculate_similarity(self, fac1, fac2):
        """حساب درجة التشابه بين منشأتين"""
        similarity_score = 0
        
        # التشابه في نوع المعدات
        equipment_sim = len(
            set(fac1['equipment_types']) & set(fac2['equipment_types'])
        ) / max(len(fac1['equipment_types']), len(fac2['equipment_types']))
        
        # التشابه في العمر
        age_sim = 1 - abs(fac1['age'] - fac2['age']) / max(fac1['age'], fac2['age'])
        
        # التشابه في بيئة التشغيل
        env_sim = 1 if fac1['environment'] == fac2['environment'] else 0
        
        return 0.4 * equipment_sim + 0.3 * age_sim + 0.3 * env_sim
    
    def detect_cross_facility_patterns(self, failure_data):
        """كشف الأنماط عبر المرافق"""
        patterns = []
        
        for facility_id, failures in failure_data.items():
            for failure in failures:
                similar_facilities = self.find_similar_facilities(facility_id)
                
                for sim_facility in similar_facilities:
                    if self.check_matching_failures(failure, failure_data.get(sim_facility, [])):
                        patterns.append({
                            'pattern_type': 'cross_facility',
                            'facilities_involved': [facility_id, sim_facility],
                            'failure_type': failure['type'],
                            'confidence': self.calculate_pattern_confidence(facility_id, sim_facility)
                        })
        
        return patterns
    
    def generate_pattern_alerts(self, patterns):
        """توليد تنبيهات الأنماط المكتشفة"""
        alerts = []
        
        for pattern in patterns:
            alert = {
                'type': 'pattern_alert',
                'title': 'نمط عطل مكتشف عبر multiple facilities',
                'message': f"تم اكتشاف عطل {pattern['failure_type']} في {len(pattern['facilities_involved'])} منشأة",
                'facilities': pattern['facilities_involved'],
                'recommendation': 'قم بفحص المعدات المماثلة في جميع المرافق',
                'urgency': 'high' if pattern['confidence'] > 0.8 else 'medium'
            }
            alerts.append(alert)
        
        return alerts