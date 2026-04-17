from odoo import models, fields,api

class Lieu(models.Model):
    _name = 'lieu.modele'
    _description = 'Lieu de Tournage'

    name = fields.Char(string='Nom', required=True)
    film_ids = fields.One2many('film.modele', 'lieu_id', string='Films tournés')
    nombre_film_tourne = fields.Integer(string='Nombre de films tournés', compute='_compute_nombre_film_tourne', store=True)

    @api.depends('film_ids')
    def _compute_nombre_film_tourne(self):
     for lieu in self:
        lieu.nombre_film_tourne = len(lieu.film_ids) if lieu.film_ids else 0

    
    