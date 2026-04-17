from odoo import models, fields

class SocieteProduction(models.Model):
    _name = 'maisonproduction.modele'
    _description = 'Société de Production'

    name = fields.Char(string='Nom', required=True)
    film_ids = fields.One2many('film.modele', 'maison_production_id', string='Films produits')
    nombre_film = fields.Integer(string='Nombre de films', compute='_compute_nombre_film', store=True)
    capital = fields.Float()

    def _compute_nombre_film(self):
        for societe in self:
            societe.nombre_film = len(societe.film_ids)

    def action_view_films(self):
        return {
            'type': 'ir.actions.act_window',
            'name': 'Films de la Maison de Production',
            'res_model': 'film.modele',
            'view_mode': 'tree,form',
            'domain': [('maison_production_id', '=', self.id)],
        }