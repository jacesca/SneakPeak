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
from html.parser import HTMLParser


class MyParser(HTMLParser):
    def handle_starttag(self, tag, attrs):
        print(f'Start : {tag}')
        self.print_attrs(attrs)

    def handle_endtag(self, tag):
        print(f'End   : {tag}')

    def handle_startendtag(self, tag, attrs):
        print(f'Empty : {tag}')
        self.print_attrs(attrs)

    def print_attrs(self, attrs):
        for name, value in attrs:
            print(f'-> {name} > {value}')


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

parser = MyParser()
parser.feed(''.join(codes))
