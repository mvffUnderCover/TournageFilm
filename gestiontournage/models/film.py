from odoo import models, fields

class film(models.Model):
    _name = 'film.modele'
    
    _description = ' Table Film'

    name = fields.Char('Nom du film', required=True)
    date_sortie = fields.Date('Date de sortie')
    duree = fields.Integer('Durée (en minutes)')
    realisateur_id = fields.Many2one('realisateur.modele', string="Réalisateur")
    lieu_id = fields.Many2one('lieu.modele', string="Lieu de tournage")
    maison_production_id = fields.Many2one('maisonproduction.modele', string="Maison de production")
    type_film = fields.Selection([('drame', 'Drame'), ('comedy', 'Comédie'), ('action', 'Action'), ('sci_fi', 'Science-fiction')], string='Type de film')
    taille = fields.Float('Taille (en Go)')
    prix_vendu = fields.Float('Prix vendu')
    
 
