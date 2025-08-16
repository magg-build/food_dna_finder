#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
饮食DNA推荐美食家 - 后端API服务
提供AI分析接口和Agent平台集成
"""

from flask import Flask, request, jsonify, render_template, send_from_directory
from flask_cors import CORS
import json
import re
import random
from datetime import datetime
import os

app = Flask(__name__)
CORS(app)  # 允许跨域请求

# 配置
app.config['JSON_AS_ASCII'] = False  # 支持中文JSON响应

class FoodDNAAnalyzer:
    """饮食DNA分析器"""
    
    def __init__(self):
        # DNA分析模板
        self.dna_templates = {
            '川菜': {
                'direction': '川味家常美食探索家',
                'cooking': '以炒、爆、炸、烧为主，善用豆瓣酱、花椒、干辣椒调味，可适当引入蒸煮清淡菜品平衡口感。',
                'ingredients': '推荐四川豆瓣酱、花椒、干辣椒、郫县豆瓣，搭配猪肉、鸡肉、豆腐、茄子等经典食材。',
                'taste': '麻辣鲜香，层次丰富；拓展方式：可尝试不同产地的花椒（如汉源花椒）和辣椒品种，丰富麻辣层次。',
                'recipes': ['水煮鱼片', '麻婆豆腐', '宫保鸡丁', '回锅肉', '蒜泥白肉']
            },
            '轻食': {
                'direction': '现代健康轻食践行者',
                'cooking': '以生食、轻烤、水煮、蒸制为主，注重食材原味，可引入简单调味料和健康油脂。',
                'ingredients': '推荐牛油果、藜麦、坚果、橄榄油、各类新鲜蔬菜、优质蛋白如三文鱼、鸡胸肉。',
                'taste': '清爽自然，营养均衡；拓展方式：尝试不同风味的健康调料（如柠檬汁、香草、海盐），增加口感变化。',
                'recipes': ['藜麦牛油果沙拉', '烤鸡胸配蔬菜', '三文鱼刺身碗', '坚果酸奶杯', '蒸蛋白配时蔬']
            },
            '素食': {
                'direction': '植物系营养美学家',
                'cooking': '以蒸、煮、炒、凉拌为主，善用植物蛋白和时令蔬菜，可引入发酵调料增加鲜味。',
                'ingredients': '推荐各类豆制品、菌菇、根茎类蔬菜、坚果、全谷物，注重蛋白质和维生素搭配。',
                'taste': '清香淡雅，层次丰富；拓展方式：利用天然调料（如生抽、香醋、芝麻油）提升素食的鲜美度。',
                'recipes': ['红烧豆腐', '蒜蓉菠菜', '凉拌三丝', '香菇青菜', '素炒河粉']
            },
            '清淡': {
                'direction': '轻烹饪全球食材赏味家',
                'cooking': '以蒸、煮、快炒、凉拌为主，可以引入烤箱菜（如迷迭香烤鸡翅）、轻食沙拉。',
                'ingredients': '可以推荐海鲜（如三文鱼、扇贝、青口）、优质高蛋白肉类（如鸡胸、鸭胸）和时令蔬菜（如芦笋、秋葵、孢子甘蓝）。',
                'taste': '清淡，鲜香；拓展方式：引入不同风味的蘸料（如泰式甜辣酱、日式芝麻酱、油醋汁），增加口味的层次感。',
                'recipes': ['芦笋炒虾仁', '日式味增鳕鱼', '冬瓜薏米排骨汤', '牛油果鸡肉沙拉', '蒜蓉粉丝蒸扇贝']
            }
        }
        
        # 食材推荐数据库
        self.ingredient_database = {
            '蛋白质': {
                '海鲜': [
                    {'name': '鲈鱼', 'emoji': '🐟', 'match': '95%'},
                    {'name': '鳜鱼', 'emoji': '🐟', 'match': '92%'}
                ],
                '肉类': [
                    {'name': '猪里脊', 'emoji': '🥓', 'match': '94%'},
                    {'name': '肉丸', 'emoji': '🥎', 'match': '90%'},
                    {'name': '肥牛卷', 'emoji': '🥩', 'match': '88%'}
                ]
            },
            '蔬菜': [
                {'name': '秋葵', 'emoji': '🌶️', 'match': '95%'},
                {'name': '白菜', 'emoji': '🥬', 'match': '92%'},
                {'name': '豆腐', 'emoji': '🧀', 'match': '88%'}
            ],
            '主食': [
                {'name': '意大利面', 'emoji': '🍝', 'match': '90%'}
            ],
            '调料': [
                {'name': '蒜蓉', 'emoji': '🧄', 'match': '93%'},
                {'name': '生姜', 'emoji': '🫚', 'match': '90%'},
                {'name': '柠檬', 'emoji': '🍋', 'match': '87%'},
                {'name': '橄榄油', 'emoji': '🫒', 'match': '85%'},
                {'name': '芝麻油', 'emoji': '🥄', 'match': '82%'},
                {'name': '海盐', 'emoji': '🧂', 'match': '80%'}
            ]
        }
    
    def analyze_menu(self, menu_text):
        """分析用户菜单，返回DNA档案"""
        menu_lower = menu_text.lower()
        
        # 关键词检测
        if any(keyword in menu_lower for keyword in ['川菜', '辣', '麻婆', '宫保', '水煮', '回锅']):
            category = '川菜'
        elif any(keyword in menu_lower for keyword in ['沙拉', '轻食', '牛油果', '燕麦', '藜麦']):
            category = '轻食'
        elif any(keyword in menu_lower for keyword in ['素', '豆腐', '蔬菜', '菌菇']):
            category = '素食'
        else:
            category = '清淡'
        
        template = self.dna_templates[category]
        
        # 生成记忆
        ingredients = re.findall(r'[\u4e00-\u9fff]+', menu_text)
        memory = f"偏爱{category}口味，常吃食材包括：{', '.join(ingredients[:5])}；喜好{template['cooking'][:10]}等烹饪方式"
        
        return {
            'direction': template['direction'],
            'cooking': template['cooking'],
            'ingredients': template['ingredients'],
            'taste': template['taste'],
            'recipes': template['recipes'],
            'memory': memory,
            'category': category
        }
    
    def get_ingredient_recommendations(self, current_ingredients, dna_category='清淡', user_profile=None):
        """基于当前食材和DNA获取推荐"""
        
        # 获取用户常吃食材
        frequent_ingredients = []
        if user_profile and 'memory' in user_profile:
            memory = user_profile['memory']
            # 提取常吃食材
            import re
            ingredients_match = re.search(r'常吃食材包括：([^；]+)', memory)
            if ingredients_match:
                frequent_list = ingredients_match.group(1).split('、')
                for ingredient in frequent_list:
                    ingredient = ingredient.strip()
                    if ingredient:
                        frequent_ingredients.append({
                            'name': ingredient,
                            'emoji': self._get_ingredient_emoji(ingredient),
                            'type': '常吃'
                        })
        
        # 获取自动搭配推荐
        auto_recommendations = {
            'protein': [],
            'vegetable': [],
            'carbs': [],
            'seasoning': []
        }
        
        # 根据DNA类型调整推荐
        if dna_category == '川菜':
            auto_recommendations['seasoning'] = [
                {'name': '豆瓣酱', 'emoji': '🥄', 'match': '96%', 'type': '自动搭配'},
                {'name': '花椒', 'emoji': '🌶️', 'match': '94%', 'type': '自动搭配'},
                {'name': '干辣椒', 'emoji': '🌶️', 'match': '92%', 'type': '自动搭配'},
                {'name': '蒜蓉', 'emoji': '🧄', 'match': '90%', 'type': '自动搭配'},
                {'name': '生姜', 'emoji': '🫚', 'match': '88%', 'type': '自动搭配'},
                {'name': '料酒', 'emoji': '🍶', 'match': '85%', 'type': '自动搭配'}
            ]
        else:
            auto_recommendations['seasoning'] = [
                {**item, 'type': '自动搭配'} for item in self.ingredient_database['调料']
            ]
        
        # 蛋白质推荐
        if dna_category == '轻食':
            auto_recommendations['protein'] = [
                {**item, 'type': '自动搭配'} for item in self.ingredient_database['蛋白质']['海鲜']
            ]
        else:
            protein_list = (self.ingredient_database['蛋白质']['海鲜'] + 
                           self.ingredient_database['蛋白质']['肉类'])[:6]
            auto_recommendations['protein'] = [
                {**item, 'type': '自动搭配'} for item in protein_list
            ]
        
        # 蔬菜推荐
        auto_recommendations['vegetable'] = [
            {**item, 'type': '自动搭配'} for item in self.ingredient_database['蔬菜']
        ]
        
        # 主食推荐
        auto_recommendations['carbs'] = [
            {**item, 'type': '自动搭配'} for item in self.ingredient_database['主食']
        ]
        
        return {
            'frequent_ingredients': frequent_ingredients,
            'auto_recommendations': auto_recommendations
        }
    
    def _get_ingredient_emoji(self, ingredient_name):
        """获取食材对应的emoji"""
        emoji_map = {
            # 肉类
            '鸡胸肉': '🐔', '鸡肉': '🐔', '鸡翅': '🍗',
            '牛肉': '🥩', '牛里脊': '🥩', '牛排': '🥩', '肥牛卷': '🥩',
            '猪肉': '🥓', '猪里脊': '🥓', '排骨': '🍖',
            '肉丸': '🥎',
            # 海鲜
            '三文鱼': '🐟', '鱼': '🐟', '鲈鱼': '🐟', '鳜鱼': '🐟',
            '虾': '🦐', '虾仁': '🦐',
            '扇贝': '🐚', '青口': '🦪',
            # 蔬菜
            '豆腐': '🧀', '白菜': '🥬', '包菜': '🥬', '菠菜': '🥬', '青菜': '🥬',
            '西兰花': '🥦', '胡萝卜': '🥕', '土豆': '🥔', '番茄': '🍅',
            '彩椒': '🫑', '秋葵': '🌶️',
            # 蛋类
            '蛋': '🥚', '鸡蛋': '🥚',
            # 主食
            '意大利面': '🍝', '米饭': '🍚', '面条': '🍜',
            # 调料
            '蒜': '🧄', '姜': '🫚', '葱': '🧅', '洋葱': '🧅'
        }
        return emoji_map.get(ingredient_name, '🥘')
    
    def generate_recipes(self, ingredients, dna_profile):
        """生成菜谱推荐"""
        base_recipes = [
            {
                'name': '蒜蓉芦笋炒虾仁',
                'ingredients': '虾仁、芦笋、蒜蓉、橄榄油',
                'method': '清炒',
                'source': 'AI大脑检索 + 豆果菜谱',
                'description': '鲜嫩虾仁配脆嫩芦笋，蒜香四溢'
            },
            {
                'name': '柠檬香草烤三文鱼',
                'ingredients': '三文鱼、柠檬、迷迭香、海盐',
                'method': '烤箱',
                'source': 'bilibili美食 + 小红书',
                'description': '外酥内嫩，柠檬清香与鱼肉完美融合'
            },
            {
                'name': '日式味噌汤配豆腐',
                'ingredients': '味噌、豆腐、海带、葱花',
                'method': '煮汤',
                'source': 'AI大脑检索',
                'description': '清淡鲜美，暖胃养生的经典汤品'
            },
            {
                'name': '彩蔬鸡胸肉沙拉',
                'ingredients': '鸡胸肉、混合蔬菜、牛油果、油醋汁',
                'method': '轻食',
                'source': '小红书 + 豆果菜谱',
                'description': '营养均衡，颜值与美味并存'
            },
            {
                'name': '蒸蛋羹配时蔬',
                'ingredients': '鸡蛋、胡萝卜丁、豌豆、香油',
                'method': '蒸制',
                'source': 'AI大脑检索',
                'description': '嫩滑如丝，营养丰富的家常美味'
            }
        ]
        
        # 根据DNA类型调整菜谱
        if dna_profile.get('category') == '川菜':
            base_recipes[0] = {
                'name': '麻婆豆腐',
                'ingredients': '豆腐、肉末、豆瓣酱、花椒',
                'method': '烧制',
                'source': 'AI大脑检索 + 川菜经典',
                'description': '麻辣鲜香，川菜经典代表'
            }
        
        return base_recipes

# 创建分析器实例
analyzer = FoodDNAAnalyzer()

@app.route('/')
def index():
    """主页"""
    return send_from_directory('.', 'index.html')

@app.route('/<path:filename>')
def static_files(filename):
    """静态文件服务"""
    return send_from_directory('.', filename)

@app.route('/api/analyze-dna', methods=['POST'])
def analyze_dna():
    """分析饮食DNA"""
    try:
        data = request.get_json()
        menu_text = data.get('menu', '')
        
        if not menu_text:
            return jsonify({'error': '请提供菜单内容'}), 400
        
        # 分析DNA
        dna_result = analyzer.analyze_menu(menu_text)
        
        return jsonify({
            'success': True,
            'data': dna_result,
            'timestamp': datetime.now().isoformat()
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/recommend-ingredients', methods=['POST'])
def recommend_ingredients():
    """推荐食材"""
    try:
        data = request.get_json()
        current_ingredients = data.get('ingredients', [])
        dna_category = data.get('dna_category', '清淡')
        user_profile = data.get('user_profile', None)
        
        # 获取推荐
        recommendations = analyzer.get_ingredient_recommendations(current_ingredients, dna_category, user_profile)
        
        return jsonify({
            'success': True,
            'data': recommendations,
            'timestamp': datetime.now().isoformat()
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/generate-recipes', methods=['POST'])
def generate_recipes():
    """生成菜谱"""
    try:
        data = request.get_json()
        ingredients = data.get('ingredients', [])
        dna_profile = data.get('dna_profile', {})
        
        # 生成菜谱
        recipes = analyzer.generate_recipes(ingredients, dna_profile)
        
        return jsonify({
            'success': True,
            'data': recipes,
            'timestamp': datetime.now().isoformat()
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/search-external', methods=['POST'])
def search_external():
    """模拟外部平台搜索"""
    try:
        data = request.get_json()
        platform = data.get('platform', 'bilibili')
        keywords = data.get('keywords', '')
        
        # 模拟搜索结果
        mock_results = {
            'bilibili': [
                {'title': f'{keywords}的创意做法', 'author': '美食博主小王', 'views': '10.2万'},
                {'title': f'零失败{keywords}教程', 'author': '厨房新手', 'views': '8.5万'}
            ],
            'douguomeishi': [
                {'title': f'经典{keywords}制作方法', 'rating': '4.8分', 'reviews': '1205条'},
                {'title': f'家常{keywords}简单版', 'rating': '4.6分', 'reviews': '892条'}
            ],
            'xiaohongshu': [
                {'title': f'{keywords}摆盘技巧', 'likes': '2.3万', 'notes': '颜值超高'},
                {'title': f'网红{keywords}做法', 'likes': '1.8万', 'notes': '简单易学'}
            ]
        }
        
        return jsonify({
            'success': True,
            'data': mock_results.get(platform, []),
            'platform': platform,
            'timestamp': datetime.now().isoformat()
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/health')
def health_check():
    """健康检查"""
    return jsonify({
        'status': 'healthy',
        'service': '饮食DNA推荐美食家',
        'version': '1.0.0',
        'timestamp': datetime.now().isoformat()
    })

if __name__ == '__main__':
    # 获取端口号，优先使用环境变量（用于生产环境）
    port = int(os.environ.get('PORT', 8888))
    
    # 检查是否为生产环境
    is_production = os.environ.get('FLASK_ENV') == 'production'
    
    print("=" * 50)
    print("🍽️ 饮食DNA推荐美食家 - 后端服务启动")
    print(f"⏰ 启动时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"🌍 运行环境: {'生产环境' if is_production else '开发环境'}")
    print(f"🔌 监听端口: {port}")
    
    if not is_production:
        print("🌐 本地访问地址:")
        print(f"   - 主页: http://localhost:{port}")
        print(f"   - 首页: http://localhost:{port}/index.html")
        print(f"   - DNA分析: http://localhost:{port}/dna-analysis.html")
        print(f"   - 食材拓展: http://localhost:{port}/ingredient-expansion.html")
        print(f"   - 菜单思考: http://localhost:{port}/menu-thinking.html")
        print(f"🔗 API文档: http://localhost:{port}/api/health")
    
    print("=" * 50)
    
    app.run(
        host='0.0.0.0',
        port=port,
        debug=not is_production,
        threaded=True
    )
