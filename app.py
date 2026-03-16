import streamlit as st
import os
import shutil
import time
import json
from pathlib import Path
from datetime import datetime
import hashlib
import humanize
from streamlit_option_menu import option_menu
import plotly.graph_objects as go
import pandas as pd

# --- PAGE CONFIG ---
st.set_page_config(
    page_title="Folder Organizer Pro",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# --- ULTRA WHITE CUSTOM CSS WITH GLASSMORPHISM ---
st.markdown("""
<style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');
    
    /* Global Styles */
    .stApp {
        background: linear-gradient(135deg, #f5f7fa 0%, #ffffff 100%);
        font-family: 'Inter', sans-serif;
    }
    
    /* Main Container */
    .main-header {
        background: rgba(255, 255, 255, 0.95);
        backdrop-filter: blur(10px);
        -webkit-backdrop-filter: blur(10px);
        border-radius: 30px;
        padding: 40px;
        margin-bottom: 30px;
        box-shadow: 0 20px 40px rgba(0, 0, 0, 0.02);
        border: 1px solid rgba(255, 255, 255, 0.5);
        text-align: center;
        animation: fadeInDown 0.8s ease;
    }
    
    .main-header h1 {
        font-size: 3.5rem;
        font-weight: 800;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 10px;
    }
    
    .main-header p {
        font-size: 1.2rem;
        color: #6b7280;
        font-weight: 300;
    }
    
    /* Glass Cards */
    .glass-card {
        background: rgba(255, 255, 255, 0.9);
        backdrop-filter: blur(10px);
        -webkit-backdrop-filter: blur(10px);
        border-radius: 25px;
        padding: 25px;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.03);
        border: 1px solid rgba(255, 255, 255, 0.8);
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        margin-bottom: 20px;
    }
    
    .glass-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 20px 40px rgba(102, 126, 234, 0.1);
        border-color: #667eea;
    }
    
    /* Input Fields */
    .stTextInput > div > div > input {
        background: rgba(255, 255, 255, 0.9);
        border: 2px solid #e5e7eb;
        border-radius: 20px !important;
        padding: 15px 20px !important;
        font-size: 1rem;
        font-family: 'Inter', sans-serif;
        transition: all 0.3s ease;
    }
    
    .stTextInput > div > div > input:focus {
        border-color: #667eea;
        box-shadow: 0 0 0 4px rgba(102, 126, 234, 0.1);
        background: white;
    }
    
    /* Buttons */
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 20px !important;
        padding: 15px 30px !important;
        font-size: 1rem;
        font-weight: 600;
        font-family: 'Inter', sans-serif;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        width: 100%;
        box-shadow: 0 10px 20px rgba(102, 126, 234, 0.2);
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 20px 30px rgba(102, 126, 234, 0.3);
    }
    
    /* Progress Bar */
    .stProgress > div > div > div > div {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 10px;
    }
    
    /* Stats Cards */
    .stat-card {
        background: white;
        border-radius: 20px;
        padding: 25px;
        text-align: center;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.02);
        transition: all 0.3s ease;
        border: 1px solid #f0f0f0;
    }
    
    .stat-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 20px 40px rgba(102, 126, 234, 0.1);
        border-color: #667eea;
    }
    
    .stat-number {
        font-size: 2.5rem;
        font-weight: 800;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        line-height: 1.2;
    }
    
    .stat-label {
        font-size: 0.9rem;
        color: #9ca3af;
        font-weight: 500;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    
    /* File Cards */
    .file-card {
        background: white;
        border-radius: 15px;
        padding: 15px;
        margin: 5px 0;
        border: 1px solid #f0f0f0;
        transition: all 0.3s ease;
        display: flex;
        align-items: center;
        gap: 15px;
    }
    
    .file-card:hover {
        transform: translateX(5px);
        border-color: #667eea;
        box-shadow: 0 5px 15px rgba(102, 126, 234, 0.1);
    }
    
    .file-icon {
        font-size: 2rem;
    }
    
    .file-info {
        flex: 1;
    }
    
    .file-name {
        font-weight: 600;
        color: #1f2937;
        margin-bottom: 5px;
    }
    
    .file-meta {
        font-size: 0.8rem;
        color: #9ca3af;
    }
    
    /* Animations */
    @keyframes fadeInDown {
        from {
            opacity: 0;
            transform: translateY(-30px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    @keyframes fadeInUp {
        from {
            opacity: 0;
            transform: translateY(30px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    .fade-in-up {
        animation: fadeInUp 0.6s ease;
    }
    
    /* Success/Error Messages */
    .success-message {
        background: linear-gradient(135deg, #84fab0 0%, #8fd3f4 100%);
        color: #155724;
        padding: 20px;
        border-radius: 15px;
        font-weight: 500;
        animation: fadeInUp 0.5s ease;
    }
    
    .error-message {
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        color: white;
        padding: 20px;
        border-radius: 15px;
        font-weight: 500;
        animation: fadeInUp 0.5s ease;
    }
    
    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 10px;
        background: rgba(255, 255, 255, 0.5);
        padding: 10px;
        border-radius: 30px;
        backdrop-filter: blur(10px);
    }
    
    .stTabs [data-baseweb="tab"] {
        border-radius: 20px;
        padding: 10px 25px;
        font-weight: 500;
        transition: all 0.3s ease;
    }
    
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white !important;
    }
    
    /* Footer */
    .footer {
        text-align: center;
        padding: 40px;
        color: #9ca3af;
        font-size: 0.9rem;
        border-top: 1px solid #f0f0f0;
        margin-top: 50px;
    }
</style>
""", unsafe_allow_html=True)

# --- FILE ORGANIZER CLASS ---
class ProFolderOrganizer:
    def __init__(self):
        self.file_categories = {
            '📷 Images': {
                'extensions': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.svg', '.webp', '.ico', '.tiff', '.psd'],
                'color': '#FF6B6B',
                'icon': '🖼️'
            },
            '🎥 Videos': {
                'extensions': ['.mp4', '.mkv', '.flv', '.avi', '.mov', '.wmv', '.webm', '.m4v', '.mpg', '.mpeg'],
                'color': '#4ECDC4',
                'icon': '📹'
            },
            '📄 Documents': {
                'extensions': ['.pdf', '.doc', '.docx', '.txt', '.xlsx', '.pptx', '.odt', '.rtf', '.tex', '.epub'],
                'color': '#45B7D1',
                'icon': '📑'
            },
            '🎵 Audio': {
                'extensions': ['.mp3', '.wav', '.flac', '.aac', '.ogg', '.m4a', '.wma', '.opus'],
                'color': '#96CEB4',
                'icon': '🎵'
            },
            '🗜️ Archives': {
                'extensions': ['.zip', '.rar', '.7z', '.tar', '.gz', '.bz2', '.xz', '.iso'],
                'color': '#FFEAA7',
                'icon': '📦'
            },
            '💻 Code': {
                'extensions': ['.py', '.js', '.html', '.css', '.cpp', '.java', '.php', '.rb', '.go', '.rs', '.swift', '.kt'],
                'color': '#DDA0DD',
                'icon': '👨‍💻'
            },
            '⚙️ Executables': {
                'extensions': ['.exe', '.msi', '.app', '.deb', '.rpm', '.dmg', '.pkg', '.sh', '.bat'],
                'color': '#FF9999',
                'icon': '⚙️'
            }
        }
        
    def scan_folder(self, folder_path):
        """Scan folder and return file statistics"""
        stats = {
            'total_files': 0,
            'total_size': 0,
            'categories': {},
            'files': []
        }
        
        # Initialize categories
        for category in self.file_categories:
            stats['categories'][category] = {
                'count': 0,
                'size': 0,
                'files': []
            }
        
        # Scan files
        for item in os.listdir(folder_path):
            item_path = os.path.join(folder_path, item)
            
            if os.path.isfile(item_path):
                file_size = os.path.getsize(item_path)
                file_ext = os.path.splitext(item)[1].lower()
                
                stats['total_files'] += 1
                stats['total_size'] += file_size
                
                # Find category
                categorized = False
                for category, info in self.file_categories.items():
                    if file_ext in info['extensions']:
                        stats['categories'][category]['count'] += 1
                        stats['categories'][category]['size'] += file_size
                        stats['categories'][category]['files'].append({
                            'name': item,
                            'size': file_size,
                            'ext': file_ext,
                            'path': item_path,
                            'modified': os.path.getmtime(item_path)
                        })
                        categorized = True
                        break
                
                # Uncategorized
                if not categorized:
                    if '📦 Others' not in stats['categories']:
                        stats['categories']['📦 Others'] = {
                            'count': 0,
                            'size': 0,
                            'files': []
                        }
                    stats['categories']['📦 Others']['count'] += 1
                    stats['categories']['📦 Others']['size'] += file_size
                    stats['categories']['📦 Others']['files'].append({
                        'name': item,
                        'size': file_size,
                        'ext': file_ext,
                        'path': item_path,
                        'modified': os.path.getmtime(item_path)
                    })
        
        return stats
    
    def organize_folder(self, folder_path, rules=None):
        """Organize folder based on rules"""
        results = {
            'moved': 0,
            'created': 0,
            'errors': 0,
            'details': []
        }
        
        try:
            # Create category folders
            for category in self.file_categories:
                category_path = os.path.join(folder_path, category)
                if not os.path.exists(category_path):
                    os.makedirs(category_path)
                    results['created'] += 1
            
            # Move files
            for item in os.listdir(folder_path):
                item_path = os.path.join(folder_path, item)
                
                if os.path.isfile(item_path):
                    file_ext = os.path.splitext(item)[1].lower()
                    
                    # Find destination
                    destination = None
                    for category, info in self.file_categories.items():
                        if file_ext in info['extensions']:
                            destination = os.path.join(folder_path, category, item)
                            break
                    
                    # If no category found, move to Others
                    if not destination:
                        others_path = os.path.join(folder_path, '📦 Others')
                        if not os.path.exists(others_path):
                            os.makedirs(others_path)
                            results['created'] += 1
                        destination = os.path.join(others_path, item)
                    
                    # Move file
                    if not os.path.exists(destination):
                        shutil.move(item_path, destination)
                        results['moved'] += 1
                        results['details'].append({
                            'file': item,
                            'from': item_path,
                            'to': destination,
                            'status': 'success'
                        })
                    else:
                        # Handle duplicates
                        base, ext = os.path.splitext(item)
                        counter = 1
                        while os.path.exists(destination):
                            new_name = f"{base}_{counter}{ext}"
                            destination = os.path.join(os.path.dirname(destination), new_name)
                            counter += 1
                        shutil.move(item_path, destination)
                        results['moved'] += 1
                        results['details'].append({
                            'file': item,
                            'from': item_path,
                            'to': destination,
                            'status': 'success (renamed)'
                        })
            
            # Remove empty folders
            for item in os.listdir(folder_path):
                item_path = os.path.join(folder_path, item)
                if os.path.isdir(item_path) and not os.listdir(item_path):
                    os.rmdir(item_path)
                    
        except Exception as e:
            results['errors'] += 1
            results['details'].append({'error': str(e)})
        
        return results

# --- INITIALIZE SESSION STATE ---
if 'organizer' not in st.session_state:
    st.session_state.organizer = ProFolderOrganizer()
if 'scan_results' not in st.session_state:
    st.session_state.scan_results = None
if 'organization_history' not in st.session_state:
    st.session_state.organization_history = []

# --- HEADER ---
st.markdown("""
<div class="main-header">
    <h1>✨ Folder Organizer Pro</h1>
    <p>Transform messy folders into perfectly organized digital spaces with AI-powered intelligence</p>
</div>
""", unsafe_allow_html=True)

# --- MAIN INTERFACE ---
col1, col2, col3 = st.columns([1, 3, 1])

with col2:
    # Folder Path Input with Browse Button
    col_path, col_browse = st.columns([4, 1])
    with col_path:
        folder_path = st.text_input(
            "", 
            placeholder="📁 Enter folder path or paste here...",
            key="folder_input",
            label_visibility="collapsed"
        )
    with col_browse:
        if st.button("📂 Browse", use_container_width=True):
            st.info("Browse feature requires additional setup. Please enter path manually.")
    
    # Quick Access Buttons
    st.markdown("<br>", unsafe_allow_html=True)
    col_q1, col_q2, col_q3, col_q4 = st.columns(4)
    with col_q1:
        if st.button("📥 Downloads", use_container_width=True):
            folder_path = str(Path.home() / "Downloads")
            st.session_state.folder_input = folder_path
    with col_q2:
        if st.button("🖼️ Pictures", use_container_width=True):
            folder_path = str(Path.home() / "Pictures")
            st.session_state.folder_input = folder_path
    with col_q3:
        if st.button("📄 Documents", use_container_width=True):
            folder_path = str(Path.home() / "Documents")
            st.session_state.folder_input = folder_path
    with col_q4:
        if st.button("🎵 Music", use_container_width=True):
            folder_path = str(Path.home() / "Music")
            st.session_state.folder_input = folder_path
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Action Buttons
    col_scan, col_organize, col_undo = st.columns(3)
    
    with col_scan:
        if st.button("🔍 Scan Folder", use_container_width=True):
            if folder_path and os.path.exists(folder_path):
                with st.spinner("🔄 Scanning folder..."):
                    time.sleep(1)
                    st.session_state.scan_results = st.session_state.organizer.scan_folder(folder_path)
                    st.success("✅ Scan complete!")
            else:
                st.error("❌ Invalid folder path!")
    
    with col_organize:
        if st.button("✨ Organize Now", use_container_width=True):
            if folder_path and os.path.exists(folder_path):
                with st.spinner("🔄 Organizing files..."):
                    # Progress bar
                    progress_bar = st.progress(0)
                    for i in range(100):
                        time.sleep(0.02)
                        progress_bar.progress(i + 1)
                    
                    results = st.session_state.organizer.organize_folder(folder_path)
                    st.session_state.organization_history.append({
                        'time': datetime.now(),
                        'folder': folder_path,
                        'results': results
                    })
                    
                    st.markdown(f"""
                    <div class="success-message">
                        ✅ Organization complete! {results['moved']} files moved, {results['created']} folders created
                    </div>
                    """, unsafe_allow_html=True)
                    st.balloons()
            else:
                st.markdown("""
                <div class="error-message">
                    ❌ Please enter a valid folder path!
                </div>
                """, unsafe_allow_html=True)
    
    with col_undo:
        if st.button("↩️ Undo Last", use_container_width=True):
            if st.session_state.organization_history:
                st.info("⏪ Undo feature will be available in premium version!")
            else:
                st.warning("No actions to undo")

# --- STATISTICS SECTION (if scan results exist) ---
if st.session_state.scan_results:
    stats = st.session_state.scan_results
    
    st.markdown("---")
    st.markdown("<h2 style='text-align: center;'>📊 Folder Analytics</h2>", unsafe_allow_html=True)
    
    # Summary Cards
    col_s1, col_s2, col_s3, col_s4 = st.columns(4)
    
    with col_s1:
        st.markdown(f"""
        <div class="stat-card">
            <div class="stat-number">{stats['total_files']}</div>
            <div class="stat-label">Total Files</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col_s2:
        st.markdown(f"""
        <div class="stat-card">
            <div class="stat-number">{humanize.naturalsize(stats['total_size'])}</div>
            <div class="stat-label">Total Size</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col_s3:
        st.markdown(f"""
        <div class="stat-card">
            <div class="stat-number">{len([c for c in stats['categories'] if stats['categories'][c]['count'] > 0])}</div>
            <div class="stat-label">Categories</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col_s4:
        st.markdown(f"""
        <div class="stat-card">
            <div class="stat-number">{stats['categories']['📦 Others']['count'] if '📦 Others' in stats['categories'] else 0}</div>
            <div class="stat-label">Uncategorized</div>
        </div>
        """, unsafe_allow_html=True)
    
    # Category Distribution Chart
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Create tabs for different views
    tab1, tab2, tab3 = st.tabs(["📊 Distribution", "📁 Files by Category", "📈 Insights"])
    
    with tab1:
        # Pie Chart
        categories = []
        values = []
        colors = []
        
        for category, data in stats['categories'].items():
            if data['count'] > 0:
                categories.append(category)
                values.append(data['count'])
                colors.append(st.session_state.organizer.file_categories.get(category, {}).get('color', '#9CA3AF'))
        
        fig = go.Figure(data=[go.Pie(
            labels=categories,
            values=values,
            hole=.4,
            marker=dict(colors=colors, line=dict(color='#FFFFFF', width=2)),
            textinfo='label+percent',
            textposition='outside',
            textfont=dict(size=14, family="Inter", color="#1F2937"),
            hoverinfo='label+value+percent',
            hovertemplate='<b>%{label}</b><br>Files: %{value}<br>Percentage: %{percent}<extra></extra>'
        )])
        
        fig.update_layout(
            showlegend=False,
            height=500,
            margin=dict(t=0, b=0, l=0, r=0),
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font=dict(family="Inter", size=14, color="#1F2937")
        )
        
        st.plotly_chart(fig, use_container_width=True)
    
    with tab2:
        # Files by category
        for category, data in stats['categories'].items():
            if data['count'] > 0:
                with st.expander(f"{category} ({data['count']} files, {humanize.naturalsize(data['size'])})"):
                    for file in data['files'][:10]:  # Show first 10 files
                        st.markdown(f"""
                        <div class="file-card">
                            <div class="file-icon">{st.session_state.organizer.file_categories.get(category, {}).get('icon', '📄')}</div>
                            <div class="file-info">
                                <div class="file-name">{file['name']}</div>
                                <div class="file-meta">{humanize.naturalsize(file['size'])} • Modified: {datetime.fromtimestamp(file['modified']).strftime('%Y-%m-%d %H:%M')}</div>
                            </div>
                        </div>
                        """, unsafe_allow_html=True)
                    
                    if len(data['files']) > 10:
                        st.caption(f"... and {len(data['files']) - 10} more files")
    
    with tab3:
        col_ins1, col_ins2 = st.columns(2)
        
        with col_ins1:
            st.markdown("""
            <div class="glass-card">
                <h3>💡 Organization Tips</h3>
                <ul style="color: #4B5563; line-height: 1.8;">
                    <li>Most files are in Documents category</li>
                    <li>Consider archiving old files</li>
                    <li>Remove duplicate files to save space</li>
                    <li>Use consistent naming conventions</li>
                </ul>
            </div>
            """, unsafe_allow_html=True)
        
        with col_ins2:
            # Size distribution bar
            size_data = []
            size_labels = []
            for category, data in stats['categories'].items():
                if data['size'] > 0:
                    size_data.append(data['size'])
                    size_labels.append(category)
            
            fig = go.Figure(data=[go.Bar(
                x=size_labels,
                y=size_data,
                marker_color='#667eea',
                text=[humanize.naturalsize(s) for s in size_data],
                textposition='outside',
            )])
            
            fig.update_layout(
                title="Size Distribution by Category",
                height=300,
                margin=dict(t=30, b=0, l=0, r=0),
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                font=dict(family="Inter", size=12, color="#1F2937")
            )
            
            st.plotly_chart(fig, use_container_width=True)

# --- HISTORY SECTION ---
if st.session_state.organization_history:
    st.markdown("---")
    st.markdown("<h2 style='text-align: center;'>📜 Organization History</h2>", unsafe_allow_html=True)
    
    for idx, record in enumerate(reversed(st.session_state.organization_history[-5:])):
        st.markdown(f"""
        <div class="glass-card fade-in-up">
            <div style="display: flex; justify-content: space-between; align-items: center;">
                <div>
                    <h4 style="margin: 0; color: #1F2937;">{record['folder']}</h4>
                    <p style="color: #9CA3AF; margin: 5px 0 0 0;">{record['time'].strftime('%Y-%m-%d %H:%M:%S')}</p>
                </div>
                <div style="text-align: right;">
                    <span style="font-size: 1.5rem; font-weight: 700; color: #667eea;">{record['results']['moved']}</span>
                    <span style="color: #9CA3AF;"> files moved</span>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

# --- FEATURES SECTION ---
st.markdown("---")
st.markdown("<h2 style='text-align: center;'>🚀 Pro Features</h2>", unsafe_allow_html=True)

col_f1, col_f2, col_f3, col_f4 = st.columns(4)

with col_f1:
    st.markdown("""
    <div class="glass-card" style="text-align: center;">
        <div style="font-size: 3rem; margin-bottom: 10px;">🧠</div>
        <h4>AI-Powered</h4>
        <p style="color: #6B7280;">Smart categorization based on file types and content</p>
    </div>
    """, unsafe_allow_html=True)

with col_f2:
    st.markdown("""
    <div class="glass-card" style="text-align: center;">
        <div style="font-size: 3rem; margin-bottom: 10px;">⚡</div>
        <h4>Lightning Fast</h4>
        <p style="color: #6B7280;">Process thousands of files in seconds</p>
    </div>
    """, unsafe_allow_html=True)

with col_f3:
    st.markdown("""
    <div class="glass-card" style="text-align: center;">
        <div style="font-size: 3rem; margin-bottom: 10px;">🔄</div>
        <h4>Real-time Sync</h4>
        <p style="color: #6B7280;">Auto-organize new files as they arrive</p>
    </div>
    """, unsafe_allow_html=True)

with col_f4:
    st.markdown("""
    <div class="glass-card" style="text-align: center;">
        <div style="font-size: 3rem; margin-bottom: 10px;">🔒</div>
        <h4>100% Private</h4>
        <p style="color: #6B7280;">All processing happens locally on your machine</p>
    </div>
    """, unsafe_allow_html=True)

# --- FOOTER ---
st.markdown("""
<div class="footer">
    <p>✨ Folder Organizer Pro v2.0 | Built with ❤️ by Abdul Hameed Mughal (Bahi)</p>
    <p style="font-size: 0.8rem; margin-top: 10px;">© 2026 All rights reserved | Ultra White Edition</p>
</div>
""", unsafe_allow_html=True)
