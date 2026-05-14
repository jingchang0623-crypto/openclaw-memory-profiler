#!/usr/bin/env python3
"""
OpenClaw Memory Profiler - 分析和可视化 Agent 记忆使用情况

这个工具帮助你：
1. 分析记忆文件的存储占用
2. 识别重复或冗余的记忆
3. 生成记忆健康报告
4. 优化记忆存储策略

Usage:
    python memory_profiler.py --path ~/.openclaw/memory-tdai
    python memory_profiler.py --path ~/.openclaw/memory-tdai --report html
"""

import json
import os
import sys
from pathlib import Path
from datetime import datetime
from collections import defaultdict
from typing import Dict, List, Tuple, Optional
import hashlib
import re

class MemoryProfiler:
    """OpenClaw 记忆分析器"""
    
    def __init__(self, memory_path: str):
        self.memory_path = Path(memory_path).expanduser()
        self.stats = {
            'total_files': 0,
            'total_size': 0,
            'by_type': defaultdict(lambda: {'count': 0, 'size': 0}),
            'by_scene': defaultdict(lambda: {'count': 0, 'size': 0}),
            'duplicates': [],
            'large_files': [],
            'empty_files': [],
        }
    
    def analyze(self) -> Dict:
        """分析记忆目录"""
        if not self.memory_path.exists():
            return {'error': f'路径不存在: {self.memory_path}'}
        
        # 扫描所有文件
        for file_path in self.memory_path.rglob('*'):
            if file_path.is_file():
                self._analyze_file(file_path)
        
        # 检测重复内容
        self._detect_duplicates()
        
        return self._generate_report()
    
    def _analyze_file(self, file_path: Path):
        """分析单个文件"""
        self.stats['total_files'] += 1
        file_size = file_path.stat().st_size
        self.stats['total_size'] += file_size
        
        # 按类型分类
        ext = file_path.suffix.lower()
        self.stats['by_type'][ext]['count'] += 1
        self.stats['by_type'][ext]['size'] += file_size
        
        # 按 scene 分类
        if 'scene_blocks' in str(file_path):
            scene_name = file_path.stem
            self.stats['by_scene'][scene_name]['count'] += 1
            self.stats['by_scene'][scene_name]['size'] += file_size
        
        # 大文件检测 (>50KB)
        if file_size > 50 * 1024:
            self.stats['large_files'].append({
                'path': str(file_path.relative_to(self.memory_path)),
                'size': file_size,
                'size_human': self._human_size(file_size)
            })
        
        # 空文件检测
        if file_size == 0:
            self.stats['empty_files'].append(str(file_path.relative_to(self.memory_path)))
    
    def _detect_duplicates(self):
        """检测重复内容"""
        # 简化版：基于文件大小和前100字节的快速检测
        size_hash_map = defaultdict(list)
        
        for file_path in self.memory_path.rglob('*.md'):
            if file_path.is_file():
                size = file_path.stat().st_size
                if size > 0:
                    # 读取前100字节作为指纹
                    try:
                        with open(file_path, 'rb') as f:
                            fingerprint = hashlib.md5(f.read(100)).hexdigest()
                        key = f"{size}_{fingerprint}"
                        size_hash_map[key].append(str(file_path.relative_to(self.memory_path)))
                    except:
                        pass
        
        # 找出可能的重复
        for key, files in size_hash_map.items():
            if len(files) > 1:
                self.stats['duplicates'].append({
                    'files': files,
                    'size': int(key.split('_')[0])
                })
    
    def _generate_report(self) -> Dict:
        """生成分析报告"""
        return {
            'summary': {
                'total_files': self.stats['total_files'],
                'total_size': self.stats['total_size'],
                'total_size_human': self._human_size(self.stats['total_size']),
                'analysis_time': datetime.now().isoformat()
            },
            'by_type': dict(self.stats['by_type']),
            'by_scene': dict(self.stats['by_scene']),
            'issues': {
                'large_files': self.stats['large_files'],
                'empty_files': self.stats['empty_files'],
                'potential_duplicates': self.stats['duplicates']
            },
            'recommendations': self._generate_recommendations()
        }
    
    def _generate_recommendations(self) -> List[str]:
        """生成优化建议"""
        recs = []
        
        if self.stats['large_files']:
            recs.append(f"📦 发现 {len(self.stats['large_files'])} 个大文件 (>50KB)，考虑拆分或压缩")
        
        if self.stats['empty_files']:
            recs.append(f"🧹 发现 {len(self.stats['empty_files'])} 个空文件，可以安全删除")
        
        if self.stats['duplicates']:
            recs.append(f"🔄 发现 {len(self.stats['duplicates'])} 组可能重复的文件，建议检查")
        
        # 记忆类型分布分析
        md_count = self.stats['by_type'].get('.md', {}).get('count', 0)
        json_count = self.stats['by_type'].get('.json', {}).get('count', 0)
        
        if md_count > 100:
            recs.append(f"📊 记忆文件较多 ({md_count} 个 .md 文件)，建议定期归档旧记忆")
        
        return recs
    
    @staticmethod
    def _human_size(size: int) -> str:
        """人类可读的文件大小"""
        for unit in ['B', 'KB', 'MB', 'GB']:
            if size < 1024:
                return f"{size:.1f}{unit}"
            size /= 1024
        return f"{size:.1f}TB"


def print_report(report: Dict, format: str = 'text'):
    """打印报告"""
    if 'error' in report:
        print(f"❌ {report['error']}")
        return
    
    if format == 'json':
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return
    
    # 文本格式
    print("\n" + "="*60)
    print("🔍 OpenClaw Memory Profiler Report")
    print("="*60)
    
    # 摘要
    s = report['summary']
    print(f"\n📊 摘要:")
    print(f"   文件总数: {s['total_files']}")
    print(f"   总大小: {s['total_size_human']}")
    print(f"   分析时间: {s['analysis_time']}")
    
    # 按类型
    if report['by_type']:
        print(f"\n📁 按文件类型:")
        for ext, data in sorted(report['by_type'].items(), key=lambda x: x[1]['size'], reverse=True):
            print(f"   {ext or '(无扩展名)'}: {data['count']} 个文件, {MemoryProfiler._human_size(data['size'])}")
    
    # 按 Scene
    if report['by_scene']:
        print(f"\n🎬 热门场景 (Top 10):")
        sorted_scenes = sorted(report['by_scene'].items(), key=lambda x: x[1]['count'], reverse=True)[:10]
        for scene, data in sorted_scenes:
            print(f"   {scene}: {data['count']} 个文件")
    
    # 问题
    issues = report['issues']
    if any(issues.values()):
        print(f"\n⚠️  发现的问题:")
        if issues['large_files']:
            print(f"   📦 大文件 ({len(issues['large_files'])} 个):")
            for f in issues['large_files'][:5]:
                print(f"      - {f['path']} ({f['size_human']})")
        
        if issues['empty_files']:
            print(f"   🧹 空文件 ({len(issues['empty_files'])} 个)")
        
        if issues['potential_duplicates']:
            print(f"   🔄 可能重复 ({len(issues['potential_duplicates'])} 组)")
    
    # 建议
    if report['recommendations']:
        print(f"\n💡 优化建议:")
        for rec in report['recommendations']:
            print(f"   {rec}")
    
    print("\n" + "="*60)
    print("🌐 更多 OpenClaw 教程: https://miaoquai.com")
    print("="*60 + "\n")


def main():
    import argparse
    
    parser = argparse.ArgumentParser(
        description='OpenClaw Memory Profiler - 分析 Agent 记忆使用情况'
    )
    parser.add_argument(
        '--path', '-p',
        default='~/.openclaw/memory-tdai',
        help='记忆目录路径 (默认: ~/.openclaw/memory-tdai)'
    )
    parser.add_argument(
        '--report', '-r',
        choices=['text', 'json', 'html'],
        default='text',
        help='报告格式 (默认: text)'
    )
    
    args = parser.parse_args()
    
    profiler = MemoryProfiler(args.path)
    report = profiler.analyze()
    print_report(report, args.report)


if __name__ == '__main__':
    main()