from odoo import models, fields, api
from odoo.exceptions import ValidationError
import requests

class Property(models.Model):
    _name = 'property'
    _description = 'Property'
    _inherit = ['mail.thread','mail.activity.mixin']
    active = fields.Boolean(default=1)
    
    ref = fields.Char(default="New",readonly=1)
    name = fields.Char(required=1,default="New")
    description = fields.Text()
    postcode = fields.Char(required=1,tracking=1)
    date_availability = fields.Date(tracking=1)
    expected_selling_date = fields.Date()
    isLate = fields.Boolean(default=0)
    bedrooms = fields.Integer()
    e_price = fields.Float()
    s_price = fields.Float()
    diff = fields.Float(compute='_compute_diff')
    garage = fields.Boolean()
    garden = fields.Boolean()
    garden_orientation = fields.Selection([
        ('north','North'),
        ('south','South'),
        ('east','East'),
        ('west','West'),
    ])
    state = fields.Selection([
        ('draft','Draft'),
        ('pending','Pending'),
        ('sold','Sold'),
        ('closed','Closed')
    ])
    owner_id = fields.Many2one('owner')
    owner_phone = fields.Char(related='owner_id.phone')
    property_line_ids = fields.One2many('property.line','property_id')

    _sql_constraints = [
        ('unique_name','unique("name")','This name is exist')
    ]

    @api.constrains('bedrooms')
    def _check_bedrooms_greaterZero(self):
        for rec in self:
            if rec.bedrooms == 0:
                raise ValidationError('Please add Valid Number for beedrooms')
            
    @api.depends('e_price','s_price','owner_id.phone')
    def _compute_diff(self):
        for rec in self:
            rec.diff = rec.e_price - rec.s_price

    @api.onchange('e_price')
    def _onchange_e_price(self):
        for rec in self:
            if rec.e_price <= 0:
                return{
                'warning':{'title':'warning','message':'Negative Value!','type':'notification'}
                }


            
    def action_draft(self):
        for rec in self:
            rec.create_history_record(rec.state,'draft')
            rec.state = 'draft'
    
    def action_pending(self):
        for rec in self:
            rec.create_history_record(rec.state,'pending')
            rec.state = 'pending'

    def action_sold(self):
        for rec in self:
            rec.create_history_record(rec.state,'sold')
            rec.state = 'sold'

    def action_closed(self):
        for rec in self:
            rec.create_history_record(rec.state,'closed')
            rec.state = 'closed'

    def get_properties(self):
        payload = dict()
        try:
            response = requests.get('http://localhost:8069/v1/properties',data=payload)
            if response.status_code == 200:
                print('successful')
            else:
                print('fail')
        except Exception as error:
            return ValidationError(str(error))
        
    def property_xlsx_report(self):
        return {
            'type': 'ir.actions.act_url',
            'url': f'/property/excel/report/{self.env.context.get("active_ids")}',
            'target': 'new'
        }


    def create_history_record(self,old_state,new_state,reason=""):
        for rec in self:
            rec.env['property.history'].create({
                'user_id': rec.env.user.id,
                'property_id': rec.id,
                'old_state' : old_state,
                'new_state' : new_state,
                'reason' : reason or "",
                'line_ids' :[(0,0,{'description':line.description, 'area':line.area}) for line in rec.property_line_ids],
            })

    def action_open_change_state(self):
        action = self.env['ir.actions.actions']._for_xml_id('app_one.change_state_action')
        action['context'] = {
            'default_property_id': self.id
                }
        return action
    
    def action_open_related_owner(self):
        action = self.env['ir.actions.actions']._for_xml_id('app_one.owner_action')
        view_id = self.env.ref('app_one.owner_view_form').id
        action['res_id'] = self.owner_id.id
        action['views'] = [[view_id,'form']]
        return action


    def check_expected_selling_date(self):
        property_ids = self.search([])
        for rec in property_ids:
            if rec.expected_selling_date and rec.expected_selling_date < fields.Date.today():
                rec.isLate = True

            
    @api.model_create_multi
    def create(self, vals):
        res = super(Property, self).create(vals)
        if res.ref == 'New':
            res.ref = self.env['ir.sequence'].next_by_code('property_seq')

        return res
    
    @api.model
    def _search(self, domain, offset=0, limit=None, order=None, access_rights_uid=None):
        res = super(Property, self)._search(domain, offset, limit, order, access_rights_uid)
        print('inside search')
        return res
    def write(self, vals):
        res = super(Property, self).write(vals)
        print('inside wrirte')
        return res
    def unlink(self):
        res = super(Property, self).unlink()
        print('inside unlink')
        return res

class Property_line(models.Model):
    _name = 'property.line'

    property_id = fields.Many2one('property')
    description = fields.Char()
    area = fields.Float()
