# -*- coding: utf-8 -*-
{
    "name": "Agrovector - Despacho de Importación en Factura",
    "version": "18.0.1.1.0",
    "category": "Accounting/Accounting",
    "summary": "Muestra el número de despacho de importación del lote en las líneas de factura.",
    "description": """
Agrega una columna de solo lectura "Despacho de Importación" en las líneas de
factura de venta y de compra, calculada a partir del/los lote(s) vinculados
a cada línea:

- Venta:  account.move.line -> sale_line_ids -> sale.order.line.move_ids
          -> stock.move.lot_ids -> stock.lot.dispatch_number
- Compra: account.move.line -> purchase_line_id -> purchase.order.line.move_ids
          -> stock.move.lot_ids -> stock.lot.dispatch_number

No es un campo exigido por el sistema (no se guarda en base, es calculado al
vuelo): si hay más de un lote con despacho distinto en la misma línea, se
muestran todos separados por coma.

Además agrega la columna "Despacho de Importación" a la tabla de lotes/series
que se imprime en el cuerpo de la factura (PDF, vista previa y portal del
cliente), extendiendo account.move._get_invoiced_lot_values() de sale_stock.

Hecho para DS Partners / Agrovector S.R.L. — módulo específico del cliente.
""",
    "author": "DS Partners",
    "license": "LGPL-3",
    "depends": ["account", "sale", "purchase", "stock", "sale_stock", "stock_account", "l10n_ar_stock"],
    "data": [
        "views/account_move_views.xml",
        "views/report_invoice.xml",
    ],
    "installable": True,
    "application": False,
}
