from odoo import models, fields


class ResPartner(models.Model):

    _inherit = "res.partner"

    codigo_coleccionista = fields.Char(
        string="Codigo de coleccionista"
    )

    pokemon_favorito = fields.Char(
        string="Pokemon favorito"
    )

    nivel_coleccionista = fields.Selection(
        [
            ('principiante', 'Principiante'),
            ('intermedio', 'Intermedio'),
            ('experto', 'Experto'),
        ],
        string="Nivel de Coleccionista"
    )