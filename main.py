"""Main script for Financial Proposal Generator"""
import sys, os
sys.path.append(os.path.dirname(__file__))
from src.pricing_model import PricingModel
from src.proposal_generator import ProposalGenerator

def main():
    print("=" * 80)
    print("AUTOMATED FINANCIAL PROPOSAL GENERATOR")
    print("=" * 80)

    base_prices = {'Consulting': 150, 'Development': 200, 'Support': 100}

    print("\n[1/2] Calculating prices...")
    pricer = PricingModel(base_prices)
    prices = {
        'Consulting': pricer.calculate_final_price('Consulting', 100),
        'Development': pricer.calculate_final_price('Development', 500)
    }

    print("\n[2/2] Generating proposal...")
    generator = ProposalGenerator()
    proposal = generator.generate_proposal("Acme Corp", list(prices.keys()), prices)
    print(proposal)

    print("=" * 80)

if __name__ == "__main__":
    main()
