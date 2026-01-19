import xml.etree.ElementTree as ET


tree = ET.parse('data.xml')
root = tree.getroot()


parsed_data = []

# Traverse and extract data
expense_data = {
    "p_org_id": root.find("P_ORG_ID").text if root.find("P_ORG_ID") else None,    # noqa
    "p_legal_entity_id": root.find("P_LEGAL_ENTITY_ID").text if root.find("P_LEGAL_ENTITY_ID") else None,    # noqa
    "p_from_invoice_gl_date": root.find("P_FROM_INVOICE_GL_DATE").text if root.find("P_FROM_INVOICE_GL_DATE") else None,    # noqa
    "p_to_invoice_gl_date": root.find("P_TO_INVOICE_GL_DATE").text if root.find("P_TO_INVOICE_GL_DATE") else None,    # noqa
}
for expense in root.findall(".//G_EXPENSE_ANALISYS"):
    expense_data["hoid"] = expense.find("HOID").text if expense.find("HOID") else None    # noqa
    expense_data["glid"] = expense.find("GLID").text if expense.find("GLID") else None    # noqa
    expense_data["inld"] = expense.find("INLD").text if expense.find("INLD") else None    # noqa
    expense_data["glnm"] = expense.find("GLNM").text if expense.find("GLNM") else None    # noqa
    expense_data["honm"] = expense.find("HONM").text if expense.find("HONM") else None    # noqa
    expense_data["inle"] = expense.find("INLE").text if expense.find("INLE") else None    # noqa
    for vendor in expense.findall(".//G_VENDOR"):
        expense_data["vdnm"] = vendor.find("VDNM").text if vendor.find("VDNM") else None    # noqa
        expense_data["vdtp"] = vendor.find("VDTP").text if vendor.find("VDTP") else None    # noqa
        expense_data["vdsc"] = vendor.find("VDSC").text if vendor.find("VDSC") else None    # noqa
        for invoice in vendor.findall(".//G_INVOICES"):
            expense_data["inid"] = invoice.find("INID").text if invoice.find("INID") else None    # noqa
            expense_data["innu"] = invoice.find("INNU").text if invoice.find("INNU") else None    # noqa
            expense_data["incd"] = invoice.find("INCD").text if invoice.find("INCD") else None    # noqa
            expense_data["indt"] = invoice.find("INDT").text if invoice.find("INDT") else None    # noqa
            expense_data["inmt"] = invoice.find("INMT").text if invoice.find("INMT") else None    # noqa
            expense_data["inmp"] = invoice.find("INMP").text if invoice.find("INMP") else None    # noqa
            expense_data["crate"] = invoice.find("CRATE").text if invoice.find("CRATE") else None    # noqa
            expense_data["curc"] = invoice.find("CURC").text if invoice.find("CURC") else None    # noqa
            expense_data["imtu"] = invoice.find("IMTU").text if invoice.find("IMTU") else None    # noqa
            expense_data["impu"] = invoice.find("IMPU").text if invoice.find("IMPU") else None    # noqa
            expense_data["ingt"] = invoice.find("INGT").text if invoice.find("INGT") else None    # noqa
            expense_data["inod"] = invoice.find("INOD").text if invoice.find("INOD") else None    # noqa
            for line in invoice.findall(".//G_INVOICE_LINES"):
                expense_data["ilcf"] = line.find("ILCF").text if line.find("ILCF") else None    # noqa
                expense_data["illn"] = line.find("ILLN").text if line.find("ILLN") else None    # noqa
                expense_data["ildc"] = line.find("ILDC").text if line.find("ILDC") else None    # noqa
                for purchase in line.findall(".//G_PURCHASE"):
                    expense_data["dmnt"] = purchase.find("DMNT").text if purchase.find("DMNT") else None    # noqa
                    expense_data["dlnu"] = purchase.find("DLNU").text if purchase.find("DLNU") else None    # noqa
                    expense_data["dmtu"] = purchase.find("DMTU").text if purchase.find("DMTU") else None    # noqa
                    expense_data["adcc"] = purchase.find("ADCC").text if purchase.find("ADCC") else None    # noqa
                    for distribution in line.findall(".//G_INVOICE_DISTRIBUTIONS"):   # noqa
                        expense_data["pocc"] = distribution.find("POCC").text if distribution.find("POCC") else None   # noqa
                        expense_data["phid"] = distribution.find("PHID").text if distribution.find("PHID") else None   # noqa
                        expense_data["phnm"] = distribution.find("PHNM").text if distribution.find("PHNM") else None   # noqa
                        expense_data["phcd"] = distribution.find("PHCD").text if distribution.find("PHCD") else None   # noqa
                        expense_data["phap"] = distribution.find("PHAP").text if distribution.find("PHAP") else None   # noqa
                        expense_data["phdt"] = distribution.find("PHDT").text if distribution.find("PHDT") else None   # noqa
                        expense_data["phct"] = distribution.find("PHCT").text if distribution.find("PHCT") else None   # noqa
                        expense_data["phds"] = distribution.find("PHDS").text if distribution.find("PHDS") else None   # noqa
                        parsed_data.append(expense_data)
print(parsed_data[0])
