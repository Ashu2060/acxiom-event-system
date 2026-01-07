import logging
from app.models import members_list  # Import the list

logger = logging.getLogger(__name__)

class MembershipService:
    
    @staticmethod
    def get_all_members():
        """Saare members ki list wapas karega"""
        return members_list

    @staticmethod
    def create_membership(data):
        # Data ko list mein append (add) kar rahe hain
        new_member = {
            'id': len(members_list) + 1,  # Simple ID generation
            'name': data['name'],
            'email': data['email'],
            'duration': data['duration'],
            'status': 'Active'
        }
        members_list.append(new_member)
        logger.info(f"SERVICE: Member {data['name']} saved to database.")
        return True

    @staticmethod
    def update_membership(member_id, extend=False, cancel=False):
        # List mein dhoondh kar update karega
        for member in members_list:
            if str(member['id']) == member_id:
                if cancel:
                    member['status'] = 'Cancelled'
                elif extend:
                    member['duration'] = str(int(member['duration']) + 6) # Extend by 6
                return True
        return False