from odoo import fields, models


class Saioa(models.Model):
    _name = 'akademia.saioa'
    _description = 'Saioa'
    
    name = fields.Char(string="Izena", required=True)
    hasiera_data = fields.Date(string="Hasiera data")
    iraupena = fields.Float(
        string="Iraupena",
        digits=(6, 2),
        help="Iraupena egunetan"
    )
    ikasleak = fields.Integer(string="Ikasle kopurua")
    irakaslea_id = fields.Many2one('res.partner', string="Irakaslea")
    ikastaroa_id = fields.Many2one(
        'akademia.ikastaroa', string="Ikastaroa", ondelete='cascade', required=True)
    ikasle_idak = fields.Many2many('res.partner', string="Ikasleak")