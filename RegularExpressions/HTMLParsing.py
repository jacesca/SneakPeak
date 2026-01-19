"""
You are given an HTML code snippet of  lines.
Your task is to print start tags, end tags and empty tags separately.
Format your results in the following way:
    Start : Tag1
    End   : Tag1
    Start : Tag2
    -> Attribute2[0] > Attribute_value2[0]
    -> Attribute2[1] > Attribute_value2[1]
    -> Attribute2[2] > Attribute_value2[2]
    Start : Tag3
    -> Attribute3[0] > None
    Empty : Tag4
    -> Attribute4[0] > Attribute_value4[0]
    End   : Tag3
    End   : Tag2
https://www.hackerrank.com/challenges/html-parser-part-1/submissions/code/381867631
"""
import re


pattern = re.compile(r"<(/?.*?)>")
attribs = re.compile(r"""([a-zA-Z\-]+=["'].*?["']|\s)""")
comment = re.compile(r"(<\!--.*?-->)")

# codes = [
#     "<html><head><title>HTML Parser - I</title></head>",
#     "<body data-modal-target class='1'><h1>HackerRank</h1><br /></body></html>",  # noqa
# ]
# codes = [
#     '<article class="hentry">',
#     '<!-- <header>Test</header> -->',
#     '<!-- <header>',
#     '<h1 class="entry-title">But Will It Make You Happy?</h1>',
#     '<time class="updated" datetime="2010-08-07 11:11:03-0400">08-07-2010</time>',  # noqa
#     '<p class="byline author vcard">',
#     'By <span class="fn">Stephanie Rosenbloom</span>',
#     '</p>',
#     '</header> -->',
#     '',
#     '<div class="entry-content">',
#     '<p>...article text...</p>',
#     '<p>...article text...</p>',
#     '',
#     '<figure>',
#     '<img src="tammy-strobel.jpg" alt="Portrait of Tammy Strobel" />',
#     '<figcaption>Tammy Strobel in her pared-down, 400sq-ft apt.</figcaption>',  # noqa
#     '</figure>',
#     '',
#     '<p>...article text...</p>',
#     '<p>...article text...</p>',
#     '',
#     '<aside>',
#     '<h2>Share this Article</h2>',
#     '<ul>',
#     '    <li>Facebook</li>',
#     '    <li>Twitter</li>',
#     '    <li>Etc</li>',
#     '</ul>',
#     '</aside>',
#     '',
#     '<div class="entry-content-asset">',
#     '<a href="photo-full.png">',
#     '    <img src="photo.png" alt="The objects Tammy removed from her life after moving" />',  # noqa
#     '</a>',
#     '</div>',
#     '',
#     '<p>...article text...</p>',
#     '<p>...article text...</p>',
#     '',
#     '<a class="entry-unrelated" href="http://fake.site/">Find Great Vacations</a>',  # noqa
#     '</div>',
#     '',
#     '<footer>',
#     '<p>',
#     'A version of this article appeared in print on August 8,',
#     '2010, on page BU1 of the New York edition.',
#     '</p>',
#     '<div class="source-org vcard copyright">',
#     'Copyright 2010 <span class="org fn">The New York Times Company</span>',
#     '</div>',
#     '</footer>',
#     '</article>',
# ]
# codes = [
#     '<meta http-equiv="refresh" content="5;url=http://example.com/" />'
# ]
codes = [
    '<!-- first try HTML5 playback: if serving as XML, expand `controls` to `controls="controls"` and autoplay likewise -->',  # noqa
    '<!-- warning: playback does not work on iOS3 if you include the poster attribute! fixed in iOS4.0 -->',  # noqa
    '<video width="640" height="360">',
    '<!-- MP4 must be first for iPad! -->',
    '<source src="__VIDEO__.MP4" type="video/mp4" /><!-- Safari / iOS video    -->',  # noqa
    '<source src="__VIDEO__.OGV" type="video/ogg" /><!-- Firefox / Opera / Chrome10 -->',  # noqa
    '<!-- fallback to Flash: -->',
    '<object width="640" height="360" type="application/x-shockwave-flash" data="__FLASH__.SWF">',  # noqa
    '<!-- Firefox uses the `data` attribute above, IE/Safari uses the param below -->',  # noqa
    '<param name="movie" value="__FLASH__.SWF" />',
    '<param name="flashvars" value="controlbar=over&image=__POSTER__.JPG&file=__VIDEO__.MP4" />',  # noqa
    '<!-- fallback image. note the title field below, put the title of the video there -->',  # noqa
    '<img src="__VIDEO__.JPG" width="640" height="360" alt="__TITLE__"',
    'title="No video playback capabilities, please download the video below" />',  # noqa
    '</object>',
    '</video>',
    '<!-- you *must* offer a download link as they may be able to play the file locally. customise this bit all you want -->',  # noqa
    '<p>	<strong>Download Video:</strong>',
    'Closed Format:	<a href="__VIDEO__.MP4">"MP4"</a>',
    'Open Format:	<a href="__VIDEO__.OGV">"Ogg"</a>',
    '</p>',
]
# codes = [
#     '<!--[if !IE 6]><!-->',
#     '<link rel="stylesheet" type="text/css" media="screen, projection" href="REGULAR-STYLESHEET.css" />',  # noqa
#     '<!--<![endif]-->',
#     '<!--[if gte IE 7]>',
#     '<link rel="stylesheet" type="text/css" media="screen, projection" href="REGULAR-STYLESHEET.css" />',  # noqa
#     '<![endif]-->',
#     '<!--[if lte IE 6]>',
#     '<link rel="stylesheet" type="text/css" media="screen, projection" href="http://universal-ie6-css.googlecode.com/files/ie6.0.3.css" />',  # noqa
#     '<![endif]-->',
# ]

comment_flag, opentag_flag = False, False
opentag = ''
for code in codes:
    code = comment.sub('', code)
    code = opentag + code
    if '-->' in code and comment_flag:
        comment_flag = False
        comment_code = code.split('-->')
        if len(comment_code) > 1:
            code = ''.join(comment_code[1:])
        else:
            code = ''
            continue
    elif comment_flag:
        continue
    tags = pattern.findall(code)
    if tags:
        opentag = ''
        for tag in tags:
            items = attribs.split(tag)
            for item in items:
                item = item.strip()
                if '!--' in item:
                    comment_flag = True
                    break
                elif item in ['', '/']:
                    pass
                elif '=' in item:
                    item = item.replace(r"'", '').replace(r'"', '')
                    print(f'-> {" > ".join(item.split("=", 1))}')
                elif item[0] == '/':
                    print(f'End   : {item[1:]}')
                elif items[-1] == '/':
                    print(f'Empty : {item}')
                elif items[0] == item:
                    print(f'Start : {item}')
                else:
                    print(f'-> {item} > None')
    elif '<' in code:
        opentag_flag = True
        opentag += code
