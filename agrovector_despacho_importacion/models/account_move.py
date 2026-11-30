# -*- coding: utf-8 -*-
from odoo import api, fields, models


class AccountMoveLine(models.Model):
    _inherit = "account.move.line"

    despacho_importacion = fields.Char(
        string="Despacho de Importación",
        compute="_compute_despacho_importacion",
        store=False,
        readonly=True,
        help=(
            "Número(s) de despacho de importación del/de los lote(s) "
            "vinculados a esta línea, obtenido por el movimiento de "
            "stock de la orden de venta (sale_line_ids) o de la orden "
            "de compra (purchase_line_id). Si hay más de un despacho, "
            "se muestran separados por coma. No se guarda en base: se "
            "calcula cada vez que se abre/recalcula la factura."
        ),
    )

    @api.depends(
        "sale_line_ids.move_ids.lot_ids.dispatch_number",
        "purchase_line_id.move_ids.lot_ids.dispatch_number",
    )
    def _compute_despacho_importacion(self):
        for line in self:
            dispatch_numbers = set()

            for sale_line in line.sale_line_ids:
                for move in sale_line.move_ids:
                    for lot in move.lot_ids:
                        if lot.dispatch_number:
                            dispatch_numbers.add(lot.dispatch_number)

            if line.purchase_line_id:
                for move in line.purchase_line_id.move_ids:
                    for lot in move.lot_ids:
                        if lot.dispatch_number:
                            dispatch_numbers.add(lot.dispatch_number)

            line.despacho_importacion = (
                ", ".join(sorted(dispatch_numbers)) if dispatch_numbers else False
            )
