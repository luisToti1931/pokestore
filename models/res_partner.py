from odoo import models, fields


class ResPartner(models.Model):

    _inherit = "res.partner"

    codigo_coleccionista = fields.char(
        string="Codigo de coleccionista"
    )

    pokemon_favorito = fields.char(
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