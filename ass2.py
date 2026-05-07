posts = [
    "Just finished my work out! #fitness #gym #motivation #healthy",
    "Beautiful sunset today #nature #photography #sunset #peaceful",
    "New recipe tried today #cooking #food #healthy #delicious",
    "Weekend vibes #weekend #relaxation #peaceful #family",
    "Morning jog completed #fitness #running #motivation #morning",
    "Family dinner was amazing #family #food #weekend #love"
]

unique_hashtags = set()
hashtag_count = {}
post_tags = []

for post in posts:

    words = post.split()
    current_tags = []

    for word in words:

        if word.startswith("#"):

            tag = word

            unique_hashtags.add(tag)
            current_tags.append(tag)

            if tag in hashtag_count:
                hashtag_count[tag] += 1
            else:
                hashtag_count[tag] = 1

    post_tags.append(current_tags)

print("Social Media Hashtag Analytics:\n")

print("All Unique Hashtags Found:")
print(unique_hashtags)

print("\nTrending Hashtags (appearing in 2+ posts):")

for tag, count in hashtag_count.items():

    if count >= 2:
        print(tag, "-", count, "posts")

print("\nPost-Specific Unique Hashtags:")

for i in range(len(post_tags)):

    unique_tags = []

    for tag in post_tags[i]:

        if hashtag_count[tag] == 1:
            unique_tags.append(tag)

    print("Post", i + 1, ":", unique_tags)

print("\nTop 3 Trending Hashtags:")

sorted_tags = sorted(
    hashtag_count.items(),
    key=lambda x: x[1],
    reverse=True
)

for i in range(3):

    print(
        str(i + 1) + ".",
        sorted_tags[i][0],
        "(" + str(sorted_tags[i][1]) + " occurrences)"
    )