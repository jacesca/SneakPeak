import xml.etree.ElementTree as ET
import json

tree = ET.parse('data3.xml')
root = tree.getroot()


def xml_to_json(xml_string):
    """Parse an XML into JSON. Assumption only nodes and childs are important,
    properties belonging to a node or child are discarted"""
    def parse_element(element):
        # Convert an XML element into a dictionary
        parsed = {}
        for child in element:
            child_parsed = parse_element(child)
            if (child.tag in parsed):
                # If the tag already exists, convert it to a list
                if not isinstance(parsed[child.tag], list):
                    parsed[child.tag] = [parsed[child.tag]]
                parsed[child.tag].append(child_parsed)
            elif (child.tag in ['G_EXPENSE_ANALISYS',    # noqa
                                'G_VENDOR',
                                'G_INVOICES',
                                'G_INVOICE_LINES',    # noqa
                                'G_INVOICE_DISTRIBUTIONS',    # noqa
                                'G_PURCHASE']):
                parsed[child.tag] = [child_parsed]
            else:
                parsed[child.tag] = child_parsed
        if not parsed:  # If the element has no children
            return element.text.strip() if element.text else None
        return parsed

    # root = ET.fromstring(xml_string)
    root = xml_string
    json_data = {root.tag: parse_element(root)}
    return json.dumps(json_data)


json_string = xml_to_json(root)

with open('data3.json', 'w') as f:
    f.write(json_string)
print(json_string)
