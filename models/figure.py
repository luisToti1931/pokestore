from odoo import fields, models, api  # pyright: ignore[reportMissingImports]
from odoo.exceptions import ValidationError # pyright: ignore[reportMissingImports]

class PokeStoreFigure(models.Model):
    _name = "pokestore.figure"
    _description = "Figura coleccionable"
    _order = "name"

    name = fields.Char(string="Nombre", required=True)
    pokemon = fields.Char(string="Pokémon", required=True)
    collection_id = fields.Many2one(
        "pokestore.collection", string="Colección", ondelete="restrict"
    )
    tag_ids = fields.Many2many(
        "pokestore.tag",
        "figure_tag_rel",
        "figure_id",
        "tag_id",
        string="Etiquetas",
    )
    rarity = fields.Selection(
        [
            ("normal", "Normal"),
            ("rare", "Rara"),
            ("exclusive", "Exclusiva"),
        ],
        string="Rareza",
        default="normal",
        required=True,
    )
    price = fields.Float(string="Precio", required=True)
    stock = fields.Integer(string="Stock", default=0)
    active = fields.Boolean(default=True)
    stock_value = fields.Float(
        string="valor_stock", compute="compute_stock_valor", store=True
    )

    @api.depends("price", "stock")
    def compute_stock_valor(self):
        for figure in self:
            figure.stock_value = figure.price * figure.stock

    @api.constrains("price", "stock")
    def _check_price_stock(self):
        for figure in self:
            if figure.price < 0:
                raise ValidationError("Error, no puede tener un precio negativo la figura")

            if figure.stock < 0:
                raise ValidationError("Error, no puede tener un stock negativo")

    @api.constrains("rarity", "collection_id")
    def _check_exclusive_collection(self):
        for figure in self:
