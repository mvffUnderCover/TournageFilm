from odoo import models, fields

class Tournage(models.Model):
    _name = 'tournage.modele'
    _description = 'Tournage de Film'

    numero_tournage = fields.Char(string='Numéro de Tournage', required=True)
    date_debut = fields.Date(string='Date de début')
    date_fin = fields.Date(string='Date de fin')
    duree_tournage = fields.Integer(string='Durée du tournage (jours)')
    film_id = fields.Many2one('film.modele', string='Film tourné')