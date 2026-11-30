# vulnerable_authorization.py

def get_invoice(invoice_id, db):
    query = """
        SELECT * FROM invoices
        WHERE invoice_id = %s
    """

    cursor = db.cursor()
    cursor.execute(query, (invoice_id,))

    return cursor.fetchone()
