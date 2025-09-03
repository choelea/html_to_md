#!/usr/bin/env python3
"""
HTML to Markdown Converter

基于Docling的HTML转Markdown转换器
- 使用 Docling 的 REFERENCED 模式确保图片保持在原始位置
- 支持从URL直接获取HTML内容
- 自动提取图片并上传到MinIO对象存储
- 生成包含可访问图片链接的Markdown

Author: GitHub Copilot & Joe
Date: 2025-09-03
Version: 1.0.0
"""

import os
import tempfile
import requests
import re
from docling.document_converter import DocumentConverter
from pathlib import Path
from urllib.parse import urljoin, urlparse

# HTML转Markdown配置

def process_html_images(html_content, base_url):
    """处理HTML中的图片链接，转换相对路径为绝对路径"""
    
    # 查找HTML中的图片
    img_pattern = r'<img([^>]*?)src=["\']([^"\']+)["\']([^>]*?)>'
    
    def replace_img_src(match):
        before_src = match.group(1)
        img_url = match.group(2)
        after_src = match.group(3)
        
        # 处理相对URL，转换为绝对URL
        if base_url and not img_url.startswith(('http://', 'https://', 'data:')):
            img_url = urljoin(base_url, img_url)
        
        return f'<img{before_src}src="{img_url}"{after_src}>'
    
    processed_html = re.sub(img_pattern, replace_img_src, html_content, flags=re.IGNORECASE)
    
    # 统计图片数量
    images = re.findall(r'<img[^>]+src=["\']([^"\']+)["\'][^>]*>', processed_html, re.IGNORECASE)
    if images:
        print(f"🖼️ 在HTML中找到 {len(images)} 个图片引用，保留原始链接")
    
    return processed_html

def html_to_markdown_from_url(url, use_referenced_mode=True):
    """从 URL 获取 HTML 内容并转换为 Markdown"""
    
    converter = DocumentConverter()
    
    with tempfile.TemporaryDirectory() as temp_dir:
        temp_path = Path(temp_dir)
        
        print("📥 正在获取HTML内容...")
        response = requests.get(url, timeout=30)
        response.raise_for_status()
        response.encoding = response.apparent_encoding  # 自动检测编码
        html_content = response.text
        
        # 处理HTML中的图片链接，转换相对路径为绝对路径
        html_content = process_html_images(html_content, url)
        
        # 保存HTML内容到临时文件
        temp_file = temp_path / "document.html"
        with open(temp_file, 'w', encoding='utf-8') as f:
            f.write(html_content)
        
        print("🔄 正在转换HTML文档...")
        result = converter.convert(temp_file)
        
        # 直接导出为Markdown，不处理图片上传
        markdown_content = result.document.export_to_markdown()
        print("✅ HTML转换完成，保留原始图片链接")
        
        return markdown_content

def html_to_markdown_from_file(html_file_path):
    """从本地HTML文件转换为 Markdown"""
    
    converter = DocumentConverter()
    
    print(f"📄 正在读取HTML文件: {html_file_path}")
    print("🔄 正在转换HTML文档...")
    result = converter.convert(html_file_path)
    
    # 直接导出为Markdown，不处理图片上传
    markdown_content = result.document.export_to_markdown()
    print("✅ HTML转换完成，保留原始图片链接")
    
    return markdown_content

def main():
    """主测试函数"""
    test_url = "https://www.w3cschool.cn/html/html-tables.html"
    
    print("🚀 HTML转Markdown转换器 - 简化版")
    print("✨ 特性：")
    print("   • 使用Docling转换HTML内容")
    print("   • 保留原始图片链接")
    print("   • 支持从URL直接获取HTML内容")
    print("   • 支持本地HTML文件转换")
    print("-" * 60)
    
    try:
        markdown = html_to_markdown_from_url(test_url)
        
        print("\n✅ 转换成功!")
        print(f"📊 结果长度: {len(markdown)} 字符")
        
        output_file = "html_output.md"
        with open(output_file, "w", encoding="utf-8") as f:
            f.write(markdown)
        
        print(f"💾 完整结果已保存到 {output_file}")
        
        # 统计图片链接数量
        image_count = len(re.findall(r'!\[.*?\]\([^)]+\)', markdown))
        print(f"📸 包含图片链接数量: {image_count}")
        
        print("\n📝 前 500 字符预览:")
        print("-" * 50)
        print(markdown[:500])
        print("-" * 50)
        
        if image_count > 0:
            print(f"\n🔗 图片链接示例:")
            for match in re.finditer(r'!\[.*?\]\(([^)]+)\)', markdown):
                print(f"   {match.group(1)}")
                break
            
    except Exception as e:
        print(f"❌ 转换失败: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
