# ============================================================
# SOLUTION: BetService
# ============================================================

print("""
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException
from models import Bet, User, Match


class BetService:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def place_bet(self, user_id, match_id, prediction, stake, odds):
        # Validate user exists and has balance
        user = await self.db.get(User, user_id)
        if not user:
            raise HTTPException(404, "User not found")
        if user.balance < stake:
            raise HTTPException(400, f"Insufficient balance: ${user.balance}")

        # Validate match is upcoming
        match = await self.db.get(Match, match_id)
        if not match:
            raise HTTPException(404, "Match not found")
        if match.status != "upcoming":
            raise HTTPException(400, "Match is not available for betting")

        # Deduct stake and create bet (atomic)
        user.balance -= stake

        bet = Bet(
            user_id=user_id,
            match_id=match_id,
            prediction=prediction,
            stake=stake,
            odds=odds,
            potential_payout=round(stake * odds, 2),
            status="pending",
        )
        self.db.add(bet)
        await self.db.commit()
        await self.db.refresh(bet)
        return bet

    async def get_by_id(self, bet_id):
        bet = await self.db.get(Bet, bet_id)
        if not bet:
            raise HTTPException(404, f"Bet {bet_id} not found")
        return bet

    async def list_user_bets(self, user_id, status_filter=None, offset=0, limit=20):
        query = select(Bet).where(Bet.user_id == user_id)
        if status_filter:
            query = query.where(Bet.status == status_filter)
        query = query.order_by(Bet.placed_at.desc()).offset(offset).limit(limit)
        result = await self.db.execute(query)
        return result.scalars().all()

    async def settle_bet(self, bet_id, won: bool):
        bet = await self.get_by_id(bet_id)
        bet.status = "won" if won else "lost"

        if won:
            user = await self.db.get(User, bet.user_id)
            user.balance += bet.potential_payout

        await self.db.commit()
        return bet

    async def cancel_bet(self, bet_id):
        bet = await self.get_by_id(bet_id)
        if bet.status != "pending":
            raise HTTPException(400, f"Cannot cancel: bet is {bet.status}")

        user = await self.db.get(User, bet.user_id)
        user.balance += bet.stake

        await self.db.delete(bet)
        await self.db.commit()
""")
