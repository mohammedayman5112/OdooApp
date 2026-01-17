from odoo.tests.common import TransactionCase
from odoo import fields


class TestProperty(TransactionCase):

    def setUp(self,*args,**Kwargs):
        super(TestProperty,self).setUp()


        self.property_01_record = self.env['property'].create({
            'ref':'PRT1000',
            'name': 'Property 1000',
            'postcode':'156551',
            'bedrooms': 5
        })


    def test_01_property_values(self):
        property_id = self.property_01_record

        self.assertRecordValues(property_id,[{
            'ref':'PRT10001',
            'name': 'Property 1000',
            'postcode':'156551',
            'bedrooms': 5

        }])