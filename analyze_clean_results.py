"""
Analysis tool for clean Facebook scraping results
"""

import json
from pathlib import Path
from collections import Counter

def analyze_clean_results():
    """Analyze the clean Facebook scraping results"""
    print("="*50)
    print("📊 CLEAN SCRAPING ANALYSIS")
    print("="*50)
    
    results_file = "facebook_clean_results.json"
    
    if not Path(results_file).exists():
        print(f"❌ Results file not found: {results_file}")
        print("Please run facebook_clean_scraper.py first")
        return
    
    # Load results
    with open(results_file, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    # Handle both old and new format
    if "summary" in data and "all_posts" in data:
        # New format with multiple sessions
        summary = data.get('summary', {})
        posts = data.get('all_posts', [])
        sessions = data.get('scraping_sessions', [])
        
        print(f"🎯 Total sessions: {summary.get('total_sessions', len(sessions))}")
        print(f"📊 Total unique posts: {summary.get('total_unique_posts', len(posts))}")
        print(f"⏰ Last updated: {summary.get('last_updated', 'Unknown')}")
        print(f"🆕 New posts in last session: {summary.get('last_session_new_posts', 0)}")
        
        if sessions:
            last_session = sessions[-1]
            info = last_session.get('session_info', {})
        else:
            info = {}
    else:
        # Old format (single session)
        info = data.get('scraping_info', {})
        posts = data.get('posts', [])
        sessions = [{"session_info": info, "posts": posts}]
        
        print(f"🎯 Single session data")
    
    if info:
        print(f"🎯 Last group: {info.get('group_url', 'N/A')}")
        print(f"🚫 Filtered user: {info.get('user_filtered', 'N/A')}")
        print(f"📸 Last screenshots: {info.get('total_screenshots', 0)}")
        print(f"🧠 Method: {info.get('processing_method', 'N/A')}")
    
    print(f"\n📊 CONTENT SUMMARY:")
    print(f"   📄 Total posts: {len(posts)}")
    
    # Count comments and replies
    total_comments = 0
    total_replies = 0
    
    for post in posts:
        comments = post.get('comments', [])
        total_comments += len(comments)
        for comment in comments:
            total_replies += len(comment.get('replies', []))
    
    print(f"   💬 Total comments: {total_comments}")
    print(f"   ↩️ Total replies: {total_replies}")
    
    # Post types
    post_types = Counter(post.get('post_type', 'unknown') for post in posts)
    print(f"\n📋 POST TYPES:")
    for post_type, count in post_types.most_common():
        print(f"   • {post_type}: {count}")
    
    # Authors analysis
    authors = [post.get('post_author', 'Unknown') for post in posts if post.get('post_author')]
    unique_authors = set(authors)
    print(f"\n👥 AUTHORS:")
    print(f"   • Unique authors: {len(unique_authors)}")
    
    author_counts = Counter(authors)
    print(f"   • Most active:")
    for author, count in author_counts.most_common(3):
        print(f"     - {author}: {count} posts")
    
    # Show detailed posts
    print(f"\n📝 DETAILED POSTS:")
    for i, post in enumerate(posts, 1):
        print(f"\nPost {i}:")
        print(f"  👤 Author: {post.get('post_author', 'Unknown')}")
        print(f"  📝 Content: {post.get('post_content', '')[:100]}...")
        print(f"  📊 Type: {post.get('post_type', 'general')}")
        
        comments = post.get('comments', [])
        if comments:
            print(f"  💬 Comments ({len(comments)}):")
            for j, comment in enumerate(comments[:3], 1):  # Show first 3 comments
                print(f"    {j}. {comment.get('comment_author', 'Unknown')}: {comment.get('comment_content', '')[:50]}...")
                
                replies = comment.get('replies', [])
                if replies:
                    print(f"       ↩️ Replies ({len(replies)}):")
                    for k, reply in enumerate(replies[:2], 1):  # Show first 2 replies
                        print(f"         {k}. {reply.get('reply_author', 'Unknown')}: {reply.get('reply_content', '')[:40]}...")
            
            if len(comments) > 3:
                print(f"    ... and {len(comments) - 3} more comments")
        else:
            print(f"  💬 No comments")
    
    # Generate CSV export (append mode)
    print(f"\n📤 GENERATING CSV EXPORT...")
    
    csv_file = "facebook_clean_export.csv"
    file_exists = Path(csv_file).exists()
    
    # CSV header
    csv_header = "Post_ID,Post_Author,Post_Content,Post_Type,Comment_Author,Comment_Content,Reply_Author,Reply_Content\n"
    
    # If file doesn't exist, create with header
    if not file_exists:
        with open(csv_file, 'w', encoding='utf-8') as f:
            f.write(csv_header)
    
    # Read existing post IDs to avoid duplicates
    existing_post_ids = set()
    if file_exists:
        try:
            with open(csv_file, 'r', encoding='utf-8') as f:
                next(f)  # Skip header
                for line in f:
                    if line.strip():
                        post_id = line.split(',')[0].strip('"')
                        existing_post_ids.add(post_id)
        except Exception as e:
            print(f"⚠️ Could not read existing CSV: {e}")
    
    # Generate CSV content for new posts only
    csv_content = ""
    new_rows_added = 0
    
    for post in posts:
        post_id = post.get('post_id', '')
        
        # Skip if post already exists in CSV
        if post_id in existing_post_ids:
            continue
            
        post_author = post.get('post_author', '')
        post_content = post.get('post_content', '').replace('\n', ' ').replace('"', '""')
        post_type = post.get('post_type', '')
        
        comments = post.get('comments', [])
        if comments:
            for comment in comments:
                comment_author = comment.get('comment_author', '')
                comment_content = comment.get('comment_content', '').replace('\n', ' ').replace('"', '""')
                
                replies = comment.get('replies', [])
                if replies:
                    for reply in replies:
                        reply_author = reply.get('reply_author', '')
                        reply_content = reply.get('reply_content', '').replace('\n', ' ').replace('"', '""')
                        
                        csv_line = f'"{post_id}","{post_author}","{post_content}","{post_type}","{comment_author}","{comment_content}","{reply_author}","{reply_content}"\n'
                        csv_content += csv_line
                        new_rows_added += 1
                else:
                    # Comment without replies
                    csv_line = f'"{post_id}","{post_author}","{post_content}","{post_type}","{comment_author}","{comment_content}","",""\n'
                    csv_content += csv_line
                    new_rows_added += 1
        else:
            # Post without comments
            csv_line = f'"{post_id}","{post_author}","{post_content}","{post_type}","","","",""\n'
            csv_content += csv_line
            new_rows_added += 1
    
    # Append new content to CSV
    if csv_content:
        with open(csv_file, 'a', encoding='utf-8') as f:
            f.write(csv_content)
        print(f"✅ CSV updated: {new_rows_added} new rows added to {csv_file}")
    else:
        print(f"ℹ️ No new data to add to CSV (all posts already exist)")
    
    print(f"✅ CSV file: {csv_file}")
    
    print(f"\n🎉 Analysis complete!")
    print(f"📁 Files generated:")
    print(f"   • {results_file} (full JSON data)")
    print(f"   • {csv_file} (spreadsheet format)")

if __name__ == "__main__":
    analyze_clean_results()
