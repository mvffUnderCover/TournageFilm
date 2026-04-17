from odoo import models, fields, api 
from datetime import datetime


class Realisateur(models.Model):
    _name = 'realisateur.modele'
    _description = 'Réalisateur'

    name = fields.Char(string='Nom', required=True)
    film_ids = fields.One2many('film.modele', 'realisateur_id', string='Films réalisés')
    nombre_films = fields.Integer(string='Nombre de films', compute='_compute_nombre_films', store=True)
    sexe = fields.Selection([
        ('masculin', 'Masculin'),
        ('feminin', 'Féminin'),

    ], string='Sexe')
    situation_matrimoniale = fields.Selection([
        ('celibataire', 'Célibataire'),
        ('marie', 'Marié'),
        ('divorce', 'Divorcé'),
        ('veuf', 'Veuf')
    ], string='Situation matrimoniale')
    date_naissance = fields.Date(string='Date de naissance')
    age = fields.Integer(string='Âge')

    @api.depends('film_ids')
    def _compute_nombre_films(self):
     for realisateur in self:
        realisateur.nombre_films = len(realisateur.film_ids) if realisateur.film_ids else 0


    