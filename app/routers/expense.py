from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.database import get_db
from app.models.expense import Expense
from app.schemas.expense import (
    ExpenseCreate,
    ExpenseUpdate,
    ExpenseResponse
)

router = APIRouter(
    prefix="/expenses",
    tags=["Expenses"]
)

# CREATE

@router.post(
    "/",
    response_model=ExpenseResponse,
    status_code=201
)
def create_expense(
    expense: ExpenseCreate,
    db: Session = Depends(get_db)
):
    if expense.amount <= 0:
        raise HTTPException(
            status_code=400,
            detail="Amount must be greater than 0"
        )

    new_expense = Expense(
        title=expense.title,
        category=expense.category,
        amount=expense.amount,
        description=expense.description
    )

    db.add(new_expense)
    db.commit()
    db.refresh(new_expense)

    return new_expense


# GET ALL

@router.get(
    "/",
    response_model=list[ExpenseResponse]
)
def get_expenses(
    db: Session = Depends(get_db)
):
    return db.query(Expense).all()


# HIGHEST EXPENSE

@router.get("/highest")
def get_highest_expense(
    db: Session = Depends(get_db)
):
    expense = (
        db.query(Expense)
        .order_by(Expense.amount.desc())
        .first()
    )

    if not expense:
        raise HTTPException(
            status_code=404,
            detail="No expenses found"
        )

    return expense


# CATEGORY FILTER

@router.get("/category/{category}")
def get_by_category(
    category: str,
    db: Session = Depends(get_db)
):
    expenses = (
        db.query(Expense)
        .filter(Expense.category == category)
        .all()
    )

    return expenses


# SUMMARY

@router.get("/summary")
def expense_summary(
    db: Session = Depends(get_db)
):
    total = (
        db.query(
            func.sum(Expense.amount)
        )
        .scalar()
    )

    count = (
        db.query(
            func.count(Expense.id)
        )
        .scalar()
    )

    average = (
        total / count
        if count
        else 0
    )

    return {
        "total_expense": total or 0,
        "expense_count": count,
        "average_expense": round(
            average,
            2
        )
    }


# GET BY ID

@router.get(
    "/{expense_id}",
    response_model=ExpenseResponse
)
def get_expense(
    expense_id: int,
    db: Session = Depends(get_db)
):
    expense = (
        db.query(Expense)
        .filter(Expense.id == expense_id)
        .first()
    )

    if not expense:
        raise HTTPException(
            status_code=404,
            detail="Expense not found"
        )

    return expense


# UPDATE

@router.put(
    "/{expense_id}",
    response_model=ExpenseResponse
)
def update_expense(
    expense_id: int,
    updated_data: ExpenseUpdate,
    db: Session = Depends(get_db)
):
    expense = (
        db.query(Expense)
        .filter(Expense.id == expense_id)
        .first()
    )

    if not expense:
        raise HTTPException(
            status_code=404,
            detail="Expense not found"
        )

    updates = updated_data.model_dump(
        exclude_unset=True
    )

    if (
        "amount" in updates and
        updates["amount"] <= 0
    ):
        raise HTTPException(
            status_code=400,
            detail="Amount must be greater than 0"
        )

    for key, value in updates.items():
        setattr(expense, key, value)

    db.commit()
    db.refresh(expense)

    return expense


# DELETE

@router.delete("/{expense_id}")
def delete_expense(
    expense_id: int,
    db: Session = Depends(get_db)
):
    expense = (
        db.query(Expense)
        .filter(Expense.id == expense_id)
        .first()
    )

    if not expense:
        raise HTTPException(
            status_code=404,
            detail="Expense not found"
        )

    db.delete(expense)
    db.commit()

    return {
        "message": "Expense deleted successfully"
    }