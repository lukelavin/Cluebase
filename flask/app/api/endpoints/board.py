from flask import Blueprint, request

from flask_restful import Resource, Api
from sqlalchemy import asc, desc, func, select, text
from sqlalchemy.orm import aliased
from app import db, cache
from app.api.models import Clues


board_blueprint = Blueprint('board', __name__)
api = Api(board_blueprint)


def get_board(cat_limit):

    valid_categories = (
        db.session.query(Clues.category)
        .group_by(Clues.category)
        .having(func.count(Clues.id) == 5)
        .order_by(func.random())
        .limit(cat_limit)
        .all()
    )

    category_names = [cat.category for cat in valid_categories]
    
    # Query all clues from these categories at once
    board = (
        Clues.query
        .filter(Clues.category.in_(category_names))
        .order_by(asc(Clues.value))  # Sort by value first
        .all()
    )
    
    return [clue.to_json() for clue in board]

class BoardRandom(Resource):
    def get(self):
        # handle the int queries
        try:
            cat_limit = min(int(request.args.get('cat_limit', 6)), 8)
        except ValueError:
            return {
                'status' : 'failure',
                'error': repr('cat_limit and/or clue_limit query parameter is not a valid number')
            }, 400
    
        
        result = get_board(cat_limit)
        
        return {
            'status' : 'success',
            'data': result
        }, 200

api.add_resource(BoardRandom, "/random_board")
