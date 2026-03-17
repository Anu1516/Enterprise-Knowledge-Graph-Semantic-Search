"""Proposal Document Generator"""
class ProposalGenerator:
    def generate_proposal(self, client_name, items, prices):
        """Generate proposal document"""
        total = sum(prices.values())

        proposal = f"""
FINANCIAL PROPOSAL
==================

Client: {client_name}
Date: 2024-01-01

Items:
"""
        for item, price in prices.items():
            proposal += f"  {item}: ${price:,.2f}\n"

        proposal += f"\nTotal: ${total:,.2f}\n"

        return proposal

if __name__ == "__main__":
    print("Proposal Generator Module")
