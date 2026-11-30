# -*- coding: utf-8 -*-
from odoo import api, fields, models


class AccountMove(models.Model):
    _inherit = "account.move"

    def _get_invoiced_lot_values(self):
        """Agrega 'dispatch_number' a cada línea de la tabla de lotes/series
        que se imprime en la factura (PDF / vista previa / portal).

        `sale_stock` ya deja el 'lot_id' en cada entrada justamente para que
        las localizaciones/custom agreguen campos propios acá (ver el
        comentario en odoo/addons/sale_stock/models/account_move.py).
        """
        res = super()._get_invoiced_lot_values()
        lot_ids = {line["lot_id"] for line in res if line.get("lot_id")}
        if not lot_ids:
            return res
        lots = self.env["stock.lot"].sudo().browse(lot_ids)
        dispatch_by_lot = {lot.id: lot.dispatch_number for lot in lots}
        for line in res:
            line["dispatch_number"] = dispatch_by_lot.get(line.get("lot_id")) or ""
        return res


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
