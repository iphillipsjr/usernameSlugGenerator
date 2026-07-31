""" Build the kind of text-cleaning utility that powers sign-up forms and blogs. Given people's full names 
and article titles, your program generates tidy usernames and URL-friendly slugs — lowercased, trimmed, spaces replaced with separators, 
and trimmed to a clean length. String wrangling like this is everywhere in real software.

You'll use everything through Section 7: variables, conditionals, loops, functions, and the full string toolkit — methods, slicing, 
the in operator, split, join, and f-strings. 


use only booleans, conditinals, lists, loop, dictionaries, organizing data, functionsstring methods, slicing, and f-strings 
to generate a username and a slug from a full name and a title.
Generate a username from a full name (e.g. first initial + last name, lowercased)
Generate a URL slug from a title (lowercase, spaces → hyphens)
Use string methods (.lower(), .strip(), .replace(), .split(), .join()), slicing, and f-strings
Doing it inside a function is encouraged but not required 
From a full name like "Ada Lovelace", build a username like alovelace
From a title like "Hello World Wide Web", build a slug like hello-world-wide-web
Use slicing to grab the first initial
Use split/join (or replace) to turn spaces into hyphens
Use f-strings to assemble and print the final results

From a full name like "Ada Lovelace", build a username like alovelace
From a title like "Hello World Wide Web", build a slug like hello-world-wide-web
Use slicing to grab the first initial
Use split/join (or replace) to turn spaces into hyphens
Use f-strings to assemble and print the final results

A username is generated from a full name using slicing and string methods
A URL slug is generated from a title (lowercase, spaces to hyphens)
split/join or replace is used to transform the text
f-strings assemble the final output
Results are printed for several sample inputs

String methods — clean and transform text with .strip(), .lower(), .upper(), .replace()
Slicing and in — pull out parts of a string by position and check whether text contains something
Split, join, and search — break text into pieces, glue pieces back together, and test how text begins or ends
f-strings — drop variables straight into text to build clean, readable output

example
Name:  Ada Lovelace      -> username: alovelace
Name:  Grace Hopper      -> username: ghopper
Title: Hello World Wide Web -> slug: hello-world-wide-web
"""
def username_from_full_name(full_name):
    """Generate a username from a full name."""
    # Strip whitespace and convert to lowercase
    full_name = full_name.strip().lower()
    # Split the name into parts
    name_parts = full_name.split()
    # Get the first initial and last name
    first_initial = name_parts[0][0] if name_parts else ''
    last_name = name_parts[-1] if len(name_parts) > 1 else ''
    # Combine to form the username
    username = f"{first_initial}{last_name}"
    return username

def slug_from_title(title):
    """Generate a URL-friendly slug from a title."""
    # Strip whitespace and convert to lowercase
    title = title.strip().lower()
    # Replace spaces with hyphens
    slug = title.replace(' ', '-')
    return slug

#Sample inputs
full_names = ["Ada Lovelace", "Grace Hopper", "Alan Turing", "Marie Curie", "Nikola Tesla", "Albert Einstein", "Isaac Newton", "Rosalind Franklin", 
              "Charles Darwin", "Galileo Galilei", "Stephen Hawking", "Carl Sagan", "Richard Feynman", "Jane Goodall", "Rachel Carson", 
              "Katherine Johnson", "Mae Jemison", "Sally Ride", "Valentina Tereshkova", "Yuri Gagarin", "Bob "]
              
titles = ["Hello World Wide Web", "Python Programming Basics", "Data Science 101", "Machine Learning in Practice", "Artificial Intelligence: An Overview",
           "Deep Learning for Beginners", "Natural Language Processing with Python", "Computer Vision and Image Processing",   
           "Big Data Analytics and Visualization", "Cloud Computing Essentials", "Cybersecurity Fundamentals", "Blockchain Technology Explained", "Internet of Things (IoT) Applications", "Augmented Reality and Virtual Reality", "Quantum Computing: The Next Frontier",
           "Robotics and Automation", "5G Technology and Its Impact", "Edge Computing: Opportunities and Challenges", 
           "Digital Transformation in Business", "Sustainable Technology Solutions"]

# Generate and print usernames and slugs
print("Usernames from Full Names:")
print("================================")
for name in full_names:
    print(f"Name: {name:<20} -> username: {username_from_full_name(name)}")

print("\nSlugs from Titles:")
print("================================")
for title in titles:
    print(f"Title: {title:<30} -> slug: {slug_from_title(title)}")

