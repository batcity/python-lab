from dataclasses import dataclass

@dataclass
class blog_post:
    content: str
    timestamp: str
    
new_blog = blog_post("hello world!", "10-10-2026")
print(new_blog)

new_blog_two = blog_post("hello world!", "10-10-2026")
if new_blog == new_blog_two: print("the two blogs are the same!")

