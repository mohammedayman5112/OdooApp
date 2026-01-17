import json
from odoo import http
from odoo.http import request
from urllib.parse import parse_qs
import math


def valid_response(data, status, pagination_info):
    response_body = {
        'message': 'Successful',
        'data': data,
    }
    if pagination_info:
        response_body['pagination_info'] = pagination_info
    return request.make_json_response(response_body, status=status)

class PropertyApi(http.Controller):

    @http.route("/v1/property", methods=["POST"], type="http", auth="none", csrf=False)
    def post_property(self):
        args = request.httprequest.data.decode()
        vals = json.loads(args)
        try:
            res = request.env['property'].sudo().create(vals)
            if res:
                return request.make_json_response({
                    "message": "Property has been Created",
                    "id": res.id,
                    "name": res.name,
                }, status=201)
        except Exception as error:
            return request.make_json_response({
                    "message": error,
                }, status=400)
        
    @http.route("/v1/property/<int:property_id>", methods=["PUT"], type="http", auth="none", csrf=False)
    def update_property(self,property_id):
        property_id = request.env['property'].sudo().search([('id','=',property_id)])
        if not property_id:
                return request.make_json_response({
                    "error": 'ID does not Exsist',
                }, status=400)
        args = request.httprequest.data.decode()
        vals = json.loads(args)
        property_id.write(vals)
        return valid_response({
            "message": "Property has been Updated",
            "id": property_id.id,
            "name": property_id.name,

        }, status=201)
    
    
    @http.route("/v1/property/<int:property_id>", methods=["DELETE"], type="http", auth="none", csrf=False)
    def delete_property(self, property_id):
        property_id = request.env['property'].sudo().search([('id','=',property_id)])
        args = request.httprequest.data.decode()
        vals = json.loads(args)
        try:
            property_id.unlink()
            return request.make_json_response({
            "message": "Property has been Deleted",

        }, status=200)
        except Exception as error:
            return request.make_json_response({
                    "error": error,
                }, status=400)


    @http.route("/v1/properties", methods=["GET"], type="http", auth="none", csrf=False)
    def get_property(self):
        try:
            params = parse_qs(request.httprequest.query_string.decode('utf-8'))
            property_domain = []
            page = offset = None
            limit = 5
            if params:
                if params.get('page'):
                    page = int(params.get('page')[0])
                if params.get('limit'):
                    limit = int(params.get('limit')[0])
            if page:
                offset = (page * limit) - limit
            if params.get('state'):
                property_domain += [('state','=',params.get('state')[0])]
            property_ids = request.env['property'].sudo().search(property_domain, offset=offset, limit=limit, order='id desc')
            property_count =request.env['property'].sudo().search_count(property_domain) 
            return valid_response([{
                    "id": property_id.id,
                    "name": property_id.name,
                }for property_id in property_ids ],pagination_info={
                    'page':page if page else 1,
                    'limit':limit,
                    'pages':math.ceil(property_count / limit) if limit else 1
                }, status=200)
        except Exception as error:
            return request.make_json_response({
                    "error": error,
                }, status=400)




